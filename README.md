# The Living Engineering Wiki & Upstream Design Critique (`EGM` + `/plan`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Obsidian Ready](https://img.shields.io/badge/Obsidian-Graph%20Ready-8B5CF6.svg)](https://obsidian.md)
[![Antigravity Plugin](https://img.shields.io/badge/Antigravity-EGM%20Compatible-10B981.svg)](https://egm.dev)

A Git-backed Markdown workflow, starter **AI agent rules**, and **slash-command workflows** that keep engineering architecture documentation in sync with live code—for both **humans (via Obsidian)** and **AI coding agents**—paired with upstream design critique (**Elephant–Goldfish Model / EGM**) before tactical `/plan` execution.

> **LinkedIn Articles:**
> - **Part 1:** [The Living Engineering Wiki](https://www.linkedin.com/pulse/living-engineering-wiki-irnawan-eka-putra-onazc)
> - **Part 2:** [Upstream Design Critique: Why EGM Comes Before `/plan`](https://www.linkedin.com/pulse/upstream-design-critique-why-egm-comes-before-plan-irnawan-eka-putra-psaac)

---

## Table of Contents

1. [The Two Problems This Solves](#the-two-problems-this-solves)
2. [The Closed Engineering Loop](#the-closed-engineering-loop)
3. [Part 1: The Living Engineering Wiki](#part-1-the-living-engineering-wiki)
   - [Day 1 Structure (Start Small)](#day-1-structure-start-small)
   - [Scaling to Multi-Product Workspaces](#scaling-to-multi-product-workspaces)
   - [The Query-First Rule & Concrete Examples](#the-query-first-rule--concrete-examples)
   - [Three Habits That Keep the Wiki Alive](#three-habits-that-keep-the-wiki-alive)
4. [Part 2: Upstream Design Critique (EGM vs. `/plan`)](#part-2-upstream-design-critique-egm-vs-plan)
   - [Elephant vs. Goldfish Roles](#elephant-vs-goldfish-roles)
   - [Decision Matrix: When to Use EGM vs. `/plan`](#decision-matrix-when-to-use-egm-vs-plan)
   - [Official Antigravity Plugin Integration](#official-antigravity-plugin-integration)
5. [What's Inside This Repository](#whats-inside-this-repository)
6. [Quick Start Guide](#quick-start-guide)
7. [IDE & AI Agent Compatibility](#ide--ai-agent-compatibility)
8. [Example Day-to-Day Workflows](#example-day-to-day-workflows)
9. [Common Pitfalls (What NOT to Do)](#common-pitfalls-what-not-to-do)
10. [References & Credits](#references--credits)

---

## The Two Problems This Solves

1. **Why architecture docs go stale:**
   Docs don't rot because engineers don't care—we're just too busy shipping features to maintain a separate wiki tool outside the coding loop. Weeks later, specs drift from reality, onboarding relies on buried Slack threads, and AI coding agents hallucinate because they read outdated docs.
2. **Why AI coding sessions fail before line 1:**
   Most AI coding failures happen when we jump straight into tactical `/plan` mode on an ambiguous, unchallenged design. Tactical planning is great at answering *how* to edit files and run tests—it is **not** a substitute for challenging *what* we should build and *why*.

This repository solves both by combining **a Git-backed Living Engineering Wiki** (adapted from Andrej Karpathy's LLM Wiki pattern) with **upstream design critique (EGM)** so every vetted decision is archived, indexed, and reused.

---

## The Closed Engineering Loop

Nothing disappears when a chat session closes. Every phase feeds into the next:

```text
  [Ambiguous / Cross-Service / Hard-to-Reverse?]
         │
         ├── YES ──▶ 1. Upstream Design Critique (EGM Plugin)
         │              Elephant (Brainstorm & Draft) ──▶ Goldfish (Fresh-Context Critique)
         │              └── Saved to: docs/wiki/egm/{brainstorms,designs,reviews}/
         │                        │
         │                        ▼ (vetted design)
         └── NO  ──▶ 2. Tactical Execution (/plan mode)
                        File edits, diffs, migrations & tests
                                  │
                                  ▼
                     3. Code & PR/MR Sync
                        Update affected wiki/ pages before merge
                        Archive summary to: docs/plans/YYYYMMDD_HHmmss_<slug>.md
                        Link all 4 phases via Project Traceability table
                                  │
                                  ▼
                     4. Index & Compound Knowledge
                        Update docs/wiki/index.md + docs/wiki/log.md
                        ├── Humans explore via Obsidian Graph View
                        ├── AI Agents read Query-First via wiki/index.md
                        └── Periodic /wiki-lint (3-Stage Audit) prevents drift
```

---

## Part 1: The Living Engineering Wiki

Instead of locking documentation inside an external SaaS wiki disconnected from Pull Requests, everything lives in plain Markdown inside Git. Humans browse it visually with **Obsidian**, while AI coding agents maintain and query it using explicit rules.

![The Living Engineering Wiki: Ingest, Sync & 3-Stage Lint](assets/part1-wiki-sync-flow.jpeg)

### Day 1 Structure (Start Small)

You do not need a heavy taxonomy on Day 1. Start with three folders inside `docs/`:

```text
docs/
├── raw/              # Immutable drop zone: meeting notes, rough RFCs, design dumps (never edited by hand)
│   └── ingested/     # Processed raw files moved here untouched via `git mv`
├── wiki/             # Synthesized, cross-linked Markdown ([[wikilinks]]), index.md & append-only log.md
│   ├── index.md      # Master Query-First map of the entire wiki
│   └── log.md        # Append-only chronological audit trail (ingest, plan, lint, design)
└── plans/            # Short summaries of executed work (YYYYMMDD_HHmmss_<slug>.md)
```

### Scaling to Multi-Product Workspaces

Once a second product or internal app joins the same workspace—sharing authentication, databases, or CI/CD—a flat `wiki/` folder breaks down. Shared infra docs get duplicated, and engineers have to wade through unrelated specs.

Scale `docs/wiki/` into **four dedicated layers**:

```text
docs/wiki/
├── index.md
├── log.md
├── platform/                       # Shared infra, IAM/auth, networking & CI/CD (written once, linked everywhere)
├── domains/
│   └── <product>/                  # Isolated per-product specs & ADRs grouped cleanly by subcategory
├── egm/                            # Elephant–Goldfish Model upstream artifacts (separate from final specs)
│   ├── brainstorms/
│   ├── designs/
│   └── reviews/
└── guidelines/                     # Team-wide engineering, testing & security standards
```

### The Query-First Rule & Concrete Examples

Loading dozens of architecture files into an AI prompt wastes context tokens and degrades accuracy. The **Query-First Rule** forces AI agents to:
1. Read `docs/wiki/index.md` **first**.
2. Follow `[[wikilinks]]` selectively to open only the 1–2 relevant specs.
3. Cite exact file sources when proposing changes.

Meanwhile, humans open `docs/` as an **Obsidian Vault** and get an interactive Graph View out of the box.

**Example `docs/wiki/index.md`:**
```markdown
# Engineering Wiki Index

## Platform & Shared Infra
- [[platform/auth-token-rotation]] — Refresh token rotation, revocation rules & gateway headers.
- [[platform/infrastructure-stack]] — Docker networks, ports, databases & deployment topology.

## Product Domains
- [[domains/billing/invoice-pipeline]] — Async priority queue, retry policy & idempotency keys.

## Upstream Designs (EGM) & Executed Plans
- [[egm/designs/20261210_140000_multi-tenant-rbac-design]] — Vetted RBAC boundary design.
- [[../plans/20261212_093000_rbac-middleware-rollout]] — Summary of executed RBAC rollout.
```

**Example `docs/wiki/log.md`:**
```markdown
# Wiki Change Log

## [2026-12-10] design | Multi-tenant RBAC vetted via EGM -> egm/designs/
## [2026-12-12] plan   | Executed RBAC middleware rollout -> plans/20261212_093000_rbac-middleware-rollout.md
## [2026-12-16] ingest | Auth Token Rotation RFC -> raw/ingested/
## [2026-12-16] lint   | Stage 1-3 sync: updated Docker ports & fixed 2 broken links
```

### Three Habits That Keep the Wiki Alive

1. **Automated Ingest (`/wiki-ingest`)**
   Drop rough meeting notes or RFCs into `docs/raw/`. Run the custom `/wiki-ingest` workflow: the AI agent synthesizes structured `docs/wiki/` pages with `[[wikilinks]]`, updates `index.md` and `log.md`, and moves the original raw file untouched via `git mv` into `docs/raw/ingested/`.
2. **Post-Change PR/MR Sync**
   Updating affected docs is part of finishing every feature or fix—committed in the same branch before the PR/MR merges.
3. **Staged Code-to-Docs Audit (`/wiki-lint` + Deterministic Pre-Scanner)**
   Dumping an entire codebase and dozens of docs into one prompt overflows context and misses drift. Instead, `/wiki-lint` runs a deterministic Python pre-scanner (`scripts/wiki-lint-audit.py`) first, then scoped LLM parity in **3 stages**:
   - **Stage 1 (Deterministic Structure, Links & Traceability):** `scripts/wiki-lint-audit.py --stage 1` detects orphan pages, broken links/`[[wikilinks]]`, missing `YYYYMMDD_HHmmss_` prefixes, and missing `Project Traceability` headers.
   - **Stage 2 (Deterministic Versions & Infra Configs):** `scripts/wiki-lint-audit.py --stage 2` auto-scans subdirectories (or custom paths in an optional `.wiki-lint.json`) to compare dependency files (`package.json`, `pom.xml`, `pyproject.toml`) and `docker-compose*.yml` ports/networks against documented specs.
   - **Stage 3 (Scoped LLM Code Parity):** Audits **one service or domain at a time**, verifying active REST/gRPC endpoints, DB migrations/tables, and UI routes against docs.

---

## Part 2: Upstream Design Critique (EGM vs. `/plan`)

Tactical execution modes (like `/plan`) excel once the architecture is clear, but fail when requirements are fuzzy or cross-cutting. For complex work, we place an upstream step in front of `/plan`: the **Elephant–Goldfish Model (EGM)** — `brainstorm → draft → critique`.

![Upstream Critique (EGM) vs. Tactical Execution (/plan)](assets/part2-egm-vs-plan.jpeg)

### Elephant vs. Goldfish Roles

- **Elephant (Long-Memory Builder Session):** Holds full project context, constraints, and `wiki/` history while brainstorming scope and drafting the design document section by section.
- **Goldfish (Stateless, Fresh-Context Reviewers):** Fresh-context reviewers given *only* the draft design—with **zero sunk-cost bias**—evaluating it across four focused lenses:
  1. **Architecture & Scalability:** Service boundaries, data ownership, failure modes, and bottlenecks.
  2. **YAGNI & Simplicity:** Premature abstractions, unnecessary queues, or over-engineered layers to cut.
  3. **Clarity & Comprehension:** Unstated assumptions that would force another engineer to guess during implementation.
  4. **Implementation Readiness:** Concrete API/DB contracts, migrations, and rollback paths ready for `/plan`.

> **Why separate them?** A long chat session naturally rationalizes its own earlier assumptions. A stateless Goldfish doesn't care how much effort went into the draft—it flags missing edge cases and weak boundaries immediately.

### Decision Matrix: When to Use EGM vs. `/plan`

| Dimension | EGM Plugin (`brainstorm → draft → critique`) | Tactical `/plan` Mode |
| :--- | :--- | :--- |
| **Core Question** | *What* should we build & *why*? | *Which* files, diffs & tests to run? |
| **Context** | Elephant (full context) + stateless Goldfish critics | Current implementation workspace |
| **Best Used For** | Ambiguous scope, new services, **cross-service** contracts, **hard-to-reverse** auth/schema changes | Clear specs, single-service edits, bounded bug fixes, post-EGM execution |
| **Archive & Index** | `docs/wiki/egm/{brainstorms,designs,reviews}/YYYYMMDD_HHmmss_<slug>.md` → `wiki/index.md` | `docs/plans/YYYYMMDD_HHmmss_<slug>.md` → `wiki/index.md` & `log.md` |

### Official Antigravity Plugin Integration

Rather than hand-rolling EGM prompts from scratch, we use Google's official **Elephant–Goldfish Model (`egm`)** plugin in Antigravity:
- **Marketplace ID:** `antigravity-plugins-official/plugin/egm` (Publisher: Google, Apache-2.0)
- **Website & Repo:** [egm.dev](https://egm.dev) · [github.com/google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)

We connect the plugin to the Part 1 wiki using a lightweight glue rule (`rules/egm-to-wiki.md`) so every EGM artifact and `/plan` summary is automatically archived and indexed in `docs/wiki/index.md` and `docs/wiki/log.md`.

---

## What's Inside This Repository

```text
.
├── assets/
│   ├── part1-wiki-sync-flow.jpeg  # Architecture diagram for Part 1
│   └── part2-egm-vs-plan.jpeg     # Architecture diagram for Part 2
├── rules/
│   ├── llm-wiki.md                # Always-on rule: folder conventions, Query-First, plan archiving & PR sync
│   ├── egm-to-wiki.md             # Always-on rule connecting official EGM plugin & /plan outputs to wiki/index.md
│   └── multi-repo-sync.md         # Optional always-on rule for multi-repo workspaces (remove if using a monorepo)
├── scripts/
│   └── wiki-lint-audit.py         # Zero-dependency Stage 1 & 2 deterministic pre-scanner
├── workflows/
│   ├── wiki-ingest.md             # /wiki-ingest: synthesize docs/raw/ into docs/wiki/ + git mv to raw/ingested/
│   └── wiki-lint.md               # /wiki-lint: 3-stage audit (deterministic pre-scanner + scoped code parity)
├── LICENSE
└── README.md
```

---

## Quick Start Guide

> **Prerequisite:** Make sure your workspace (or `docs/` directory) is inside an initialized Git repository (`git init`) so `/wiki-ingest` can move processed raw files cleanly using `git mv`.

### 1. Copy Rules, Scripts & Workflows into Your Workspace
Copy `rules/`, `scripts/wiki-lint-audit.py`, and `workflows/` into your AI coding environment's configuration directory (see the [IDE & AI Agent Compatibility](#ide--ai-agent-compatibility) table below). If your project is a **single monorepo**, delete `rules/multi-repo-sync.md`.

### 2. Initialize Your `docs/` Directory
Create the starter folders and seed `index.md` and `log.md`:

```bash
mkdir -p docs/raw/ingested docs/wiki/platform docs/wiki/domains docs/wiki/egm/{brainstorms,designs,reviews} docs/wiki/guidelines docs/plans
touch docs/wiki/index.md docs/wiki/log.md
```

*(For a Day 1 single-project setup, you only need `docs/raw/ingested`, `docs/wiki`, and `docs/plans`.)*

### 3. Open `docs/` in Obsidian
Open the `docs/` folder as a local vault in **Obsidian** to explore `[[wikilinks]]` and Graph View visually.

### 4. Install the Official EGM Plugin (Optional, for Part 2)
Install `antigravity-plugins-official/plugin/egm` in Antigravity (or follow [egm.dev](https://egm.dev)) to run upstream design critiques before `/plan`.

---

## IDE & AI Agent Compatibility

The starter files ship with **Antigravity** frontmatter (`trigger: always_on`), and can be adapted to other AI coding environments in under a minute:

| Environment | Rules Location | Workflows / Slash Commands | Adaptation Needed |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `.agent/rules/*.md` | `.agent/workflows/*.md` | Works out of the box (native `trigger: always_on`) |
| **Cursor** | `.cursor/rules/*.mdc` | `.cursor/commands/*.md` | Rename rules to `.mdc` and change frontmatter to `alwaysApply: true` |
| **Claude Code** | `CLAUDE.md` (or `.claude/rules/*.md`) | `.claude/commands/*.md` | Merge/import rules into `CLAUDE.md` and copy workflow files into `.claude/commands/` |

---

## Example Day-to-Day Workflows

- **Capturing messy notes:** Drop `2026-12-16-auth-rfc.md` into `docs/raw/`, then run `/wiki-ingest`. The agent extracts clean architecture docs into `docs/wiki/`, cross-links them, updates `index.md` + `log.md`, and moves the raw file to `docs/raw/ingested/`.
- **Building a complex feature:** Run the `egm` plugin to brainstorm, draft, and critique the design → hand off the vetted spec to `/plan` → implement code + tests → update affected `wiki/` pages and archive the summary in `docs/plans/` before merging the PR.
- **Preventing doc drift:** Run `/wiki-lint` Stage 1 & 2 weekly (links, versions, Docker ports), and run Stage 3 scoped to one service/domain after major releases.

---

## Common Pitfalls (What NOT to Do)

- **Don't edit files in `docs/raw/` by hand:** Keep raw drops immutable so `/wiki-ingest` can archive the exact original via `git mv` into `docs/raw/ingested/`.
- **Don't run `/wiki-lint` Stage 3 across all services at once:** Auditing an entire multi-service repo in a single pass overflows context and misses subtle drift—always scope Stage 3 to one service or domain per run.
- **Don't leak Elephant chat history into Goldfish critique:** Keep Goldfish reviewers stateless on the standalone draft design so they challenge assumptions without sunk-cost bias.
- **Don't keep `rules/multi-repo-sync.md` in a single monorepo:** Remove it if `docs/` and your application code already share one Git repository.

---

## References & Credits

- **LLM Wiki Inspiration:** [Andrej Karpathy's LLM Wiki Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- **Elephant–Goldfish Model (EGM):** [egm.dev](https://egm.dev) · [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)

---

## License

MIT License — feel free to fork, adapt, and customize these rules and workflows for your team's repository.