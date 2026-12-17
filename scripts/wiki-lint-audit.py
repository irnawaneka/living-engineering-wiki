#!/usr/bin/env python3
"""Deterministic Stage 1 & Stage 2 pre-scanner for Living Engineering Wiki.

Runs fast, zero-dependency structural, link, timestamp-prefix, traceability,
and package-version drift checks before scoped LLM Stage 3 parity audits.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TIMESTAMP_PREFIX_RE = re.compile(r"^\d{8}_\d{6}_")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+\.md)(#[^)]*)?\)")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
SKIP_URI_PREFIXES = ("http://", "https://", "file://", "conversation://", "mailto:")
SKIP_DIRS = {".git", "node_modules", "target", "dist", "build", ".next", ".venv", "venv"}


def collect_md_files(base: Path) -> list[Path]:
    """Return sorted markdown files under base, skipping build/VCS dirs."""
    results: list[Path] = []
    if not base.exists():
        return results
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if fn.endswith(".md"):
                results.append(Path(root) / fn)
    return results


def strip_fenced_code(text: str) -> list[tuple[int, str]]:
    """Return (lineno, line) pairs outside fenced ``` code blocks."""
    out: list[tuple[int, str]] = []
    in_code = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            out.append((lineno, re.sub(r"`[^`]*`", "", line)))
    return out


def check_stage_1(docs_dir: Path, exempt_prefixes: list[str] | None = None) -> list[str]:
    """Validate index/log existence, orphan docs, links, timestamps, and traceability."""
    exempt_prefixes = exempt_prefixes or []
    issues: list[str] = []
    wiki_dir = docs_dir / "wiki"
    index_path = wiki_dir / "index.md"
    log_path = wiki_dir / "log.md"

    if not index_path.exists():
        issues.append(f"[Missing Core] {index_path} does not exist")
        index_text = ""
    else:
        index_text = index_path.read_text(encoding="utf-8")

    if not log_path.exists():
        issues.append(f"[Missing Core] {log_path} does not exist")

    all_wiki_and_plans = collect_md_files(wiki_dir) + collect_md_files(docs_dir / "plans")
    all_stems = {p.stem for p in all_wiki_and_plans}

    # 1. Broken relative .md links and [[wikilinks]]
    for md_file in collect_md_files(docs_dir):
        if "raw/ingested" in md_file.as_posix():
            continue
        text = md_file.read_text(encoding="utf-8")
        for lineno, line in strip_fenced_code(text):
            for m in MD_LINK_RE.finditer(line):
                target = m.group(1)
                if target.startswith(SKIP_URI_PREFIXES):
                    continue
                resolved = (md_file.parent / target).resolve()
                if not resolved.exists():
                    issues.append(f"[Broken Link] {md_file.relative_to(docs_dir)}:{lineno} -> {target}")
            for m in WIKILINK_RE.finditer(line):
                wiki_target = Path(m.group(1).strip()).stem
                if wiki_target and wiki_target not in all_stems:
                    issues.append(f"[Broken Wikilink] {md_file.relative_to(docs_dir)}:{lineno} -> [[{m.group(1)}]]")

    # 2. Orphan check against docs/wiki/index.md
    for md_file in all_wiki_and_plans:
        if md_file.name in {"index.md", "log.md", "README.md"}:
            continue
        rel_from_wiki = os.path.relpath(md_file, wiki_dir).replace(os.sep, "/")
        rel_stem = os.path.splitext(rel_from_wiki)[0]
        stem = md_file.stem
        if (
            rel_from_wiki not in index_text
            and md_file.name not in index_text
            and f"[[{rel_stem}" not in index_text
            and f"[[{stem}" not in index_text
        ):
            issues.append(f"[Orphan Page] {md_file.relative_to(docs_dir)} is not linked from wiki/index.md")

    # 3. Timestamp prefix (YYYYMMDD_HHmmss_) & Project Traceability on egm/ and plans/
    trace_dirs = [
        wiki_dir / "egm" / "brainstorms",
        wiki_dir / "egm" / "designs",
        wiki_dir / "egm" / "reviews",
        docs_dir / "plans",
    ]
    for folder in trace_dirs:
        for md_file in collect_md_files(folder):
            if md_file.name == "README.md":
                continue
            rel = md_file.relative_to(docs_dir)
            if any(md_file.name.startswith(prefix) for prefix in exempt_prefixes):
                continue
            if not TIMESTAMP_PREFIX_RE.match(md_file.name):
                issues.append(f"[Timestamp Naming] {rel} must start with YYYYMMDD_HHmmss_")
            content = md_file.read_text(encoding="utf-8")
            if "Project Traceability" not in content:
                issues.append(f"[Missing Traceability] {rel} lacks a 'Project Traceability' section")

    return issues


def load_config(repo_root: Path) -> dict:
    """Load optional .wiki-lint.json from repo_root if present."""
    cfg_path = repo_root / ".wiki-lint.json"
    if not cfg_path.exists():
        return {}
    try:
        data = json.loads(cfg_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Warning: ignoring invalid {cfg_path}: {exc}", file=sys.stderr)
        return {}


def discover_versions(code_roots: list[Path], skip_dirs: set[str]) -> list[tuple[str, str]]:
    """Discover (project_name, version) pairs across code_roots."""
    discovered: list[tuple[str, str]] = []
    seen_dirs: set[Path] = set()
    for code_root in code_roots:
        if not code_root.exists():
            continue
        for root, dirs, files in os.walk(code_root):
            dirs[:] = sorted(d for d in dirs if d not in skip_dirs and d != "docs")
            root_path = Path(root).resolve()
            if root_path in seen_dirs:
                continue
            seen_dirs.add(root_path)
            if "package.json" in files:
                try:
                    data = json.loads((root_path / "package.json").read_text(encoding="utf-8"))
                    name, ver = data.get("name"), data.get("version")
                    if isinstance(name, str) and isinstance(ver, str) and ver:
                        discovered.append((name, ver))
                except (OSError, json.JSONDecodeError):
                    pass
            if "pom.xml" in files:
                try:
                    tree = ET.parse(root_path / "pom.xml")
                    xml_root = tree.getroot()
                    ns = xml_root.tag.split("}")[0] + "}" if xml_root.tag.startswith("{") else ""
                    art = xml_root.findtext(f"{ns}artifactId")
                    ver = xml_root.findtext(f"{ns}version")
                    if art and ver and not ver.startswith("$"):
                        discovered.append((art.strip(), ver.strip()))
                except (OSError, ET.ParseError):
                    pass
            if "pyproject.toml" in files:
                text = (root_path / "pyproject.toml").read_text(encoding="utf-8")
                name_m = re.search(r'^name\s*=\s*["\']([^"\']+)["\']', text, re.MULTILINE)
                ver_m = re.search(r'^version\s*=\s*["\']([^"\']+)["\']', text, re.MULTILINE)
                if name_m and ver_m:
                    discovered.append((name_m.group(1), ver_m.group(1)))
    return discovered


def check_stage_2(code_roots: list[Path], docs_dir: Path, skip_dirs: set[str]) -> list[str]:
    """Compare live package versions against wiki pages that reference the package name."""
    issues: list[str] = []
    wiki_files = collect_md_files(docs_dir / "wiki")
    for pkg_name, live_ver in discover_versions(code_roots, skip_dirs):
        for wf in wiki_files:
            if wf.name in {"index.md", "log.md"}:
                continue
            text = wf.read_text(encoding="utf-8")
            if pkg_name in text and live_ver not in text:
                issues.append(
                    f"[Version Drift] {wf.relative_to(docs_dir)} mentions '{pkg_name}' without live version {live_ver}"
                )
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Living Engineering Wiki Stage 1 & 2 Audit")
    parser.add_argument("--root", default=".", help="Repository root (default: .)")
    parser.add_argument("--docs", default=None, help="Docs directory relative to root (overrides .wiki-lint.json)")
    parser.add_argument("--stage", action="append", type=int, choices=[1, 2], help="Stage(s) to run (default: 1 & 2)")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    cfg = load_config(repo_root)
    docs_rel = args.docs or cfg.get("docsDir", "docs")
    docs_dir = (repo_root / docs_rel).resolve()
    code_roots = [(repo_root / p).resolve() for p in cfg.get("codeRoots", ["."])]
    skip_dirs = SKIP_DIRS | set(cfg.get("excludeDirs", []))
    exempt_prefixes = list(cfg.get("exemptPrefixes", []))
    stages = sorted(set(args.stage or [1, 2]))

    total_issues: list[str] = []
    if 1 in stages:
        s1 = check_stage_1(docs_dir, exempt_prefixes)
        print(f"=== Stage 1 (Structure, Links, Timestamps & Traceability): {len(s1)} issue(s) ===")
        for item in s1:
            print(f"  - {item}")
        total_issues.extend(s1)

    if 2 in stages:
        s2 = check_stage_2(code_roots, docs_dir, skip_dirs)
        print(f"=== Stage 2 (Package & Dependency Version Sync): {len(s2)} issue(s) ===")
        for item in s2:
            print(f"  - {item}")
        total_issues.extend(s2)

    if total_issues:
        print(f"\nAUDIT FAILED: {len(total_issues)} total issue(s) detected.")
        return 1

    print("\nAUDIT PASSED: 0 issues across all selected stages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
