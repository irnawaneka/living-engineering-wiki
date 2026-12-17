---
name: wiki-lint
description: 3-stage audit of docs/wiki/ and docs/plans/ against live code, versions, configs, and links
---

# Workflow: wiki-lint

Perform a staged health check across `docs/wiki/` and `docs/plans/` against live code (auto-discovered across repository subdirectories, or scoped via optional `.wiki-lint.json`) without overflowing context in a single pass.

## Stages (Run Sequentially or Scoped by Argument)

### Stage 1: Deterministic Structure, Links & Traceability (`scripts/wiki-lint-audit.py`)
1. Run `python3 scripts/wiki-lint-audit.py --stage 1` first so structural checks are deterministic and fast:
   - **Orphan pages:** Pages in `docs/wiki/` (including vetted `egm/designs/`) or `docs/plans/` not linked from `docs/wiki/index.md`.
   - **Broken links & wikilinks:** Any `[...](...)` or `[[...]]` pointing to missing `.md` files.
   - **Chronological naming & traceability:** Files in `docs/wiki/egm/{brainstorms,designs,reviews}/` and `docs/plans/` missing the `YYYYMMDD_HHmmss_` prefix or a `Project Traceability` section.
2. Fix any reported Stage 1 issues and ensure executed `plans/` / `egm/designs/` have matching entries in `docs/wiki/log.md`.

### Stage 2: Version & Infrastructure Config Sync
1. Run `python3 scripts/wiki-lint-audit.py --stage 2` to compare live dependency/package versions (`package.json`, `pom.xml`, `pyproject.toml`) against `docs/wiki/` pages.
2. Compare container/deployment manifests (`docker-compose.yml`, ports, profiles, networks) against `docs/wiki/platform/`.

### Stage 3: Scoped Code-to-Docs Feature Parity (One Service/Domain at a Time)
1. Pick **one** target service or domain per pass so context stays focused.
2. Verify active API endpoints (REST/gRPC), database migrations/tables, and UI routes against `docs/wiki/domains/<product>/`.
3. Fix any drift found, append a `lint` entry (`## [YYYY-MM-DD] lint | Stage <1-3>: <scope>`) to `docs/wiki/log.md`, and sync via PR/MR.