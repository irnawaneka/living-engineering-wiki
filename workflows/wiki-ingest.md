---
name: wiki-ingest
description: Ingest raw documents from docs/raw/ into structured Obsidian-ready pages in docs/wiki/ and sync via PR/MR
---

# Workflow: wiki-ingest

Compile one or more raw documents from `docs/raw/` into the Living Wiki (`docs/wiki/`) without modifying the original raw file(s), then move processed originals to `docs/raw/ingested/`.

## Steps
1. **Locate Raw Sources:**
   - If a file path is provided, read that file in `docs/raw/`.
   - Otherwise, list top-level files in `docs/raw/` (excluding `README.md` and `ingested/`) to find un-ingested drops.
2. **Read Index & Existing Wiki (Query First):**
   - Read `docs/wiki/index.md` to inspect existing pages and `[[wikilinks]]`.
3. **Synthesize & Cross-Link into the Right Layer:**
   - Route synthesized pages cleanly:
     - Shared infra/IAM/CI-CD → `docs/wiki/platform/`
     - Product-specific specs/ADRs → `docs/wiki/domains/<product>/`
     - Team standards → `docs/wiki/guidelines/`
     - Upstream rough design/RFC notes → `docs/wiki/egm/brainstorms/`
     - *(On Day 1 single-project setups, place directly under `docs/wiki/`.)*
   - Link back to the archived source (`raw/ingested/<filename>`) and connect related pages using `[[wikilinks]]` for Obsidian Graph View.
4. **Move to `ingested/` & Update Index/Log:**
   - Move each processed raw file untouched: `git mv docs/raw/<filename> docs/raw/ingested/<filename>`.
   - Register new/updated pages in `docs/wiki/index.md`.
   - Append a dated entry (`## [YYYY-MM-DD] ingest | <title> -> raw/ingested/<filename>`) to `docs/wiki/log.md`.
5. **Git Sync:**
   - Commit on a dedicated branch (`docs/wiki-ingest-<topic>`), push, and open a PR/MR to `main`.