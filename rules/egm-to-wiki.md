---
trigger: always_on
---

# Upstream Design Gate: Antigravity EGM Plugin + Living Wiki

Pair Google's official Elephant–Goldfish Model plugin (`antigravity-plugins-official/plugin/egm`) with the Living Wiki before jumping into tactical `/plan` mode.

## Decision Gate (EGM vs. `/plan`)
- **Go straight to `/plan`:** Clear requirements, single-service edits, bounded bug fixes, or easily reversible changes.
- **Run `egm` plugin first (`brainstorm → draft → critique`), then `/plan`:** Ambiguous scope, new services, cross-service contracts, or hard-to-reverse auth/database schema changes.

## Integration Rules
1. **Elephant Context (Query First):** Before brainstorming or drafting in `egm`, read `docs/wiki/index.md` and load only relevant `platform/` or `domains/` pages so the design reflects live architecture.
2. **Goldfish Isolation:** Keep Goldfish critique stateless—evaluate only the standalone draft document across *Architecture & Scalability*, *YAGNI & Simplicity*, *Clarity & Comprehension*, and *Implementation Readiness*.
3. **Archive, Timestamp Naming & Bidirectional Traceability:** Store EGM outputs and resulting `/plan` archives using the chronological prefix `YYYYMMDD_HHmmss_` (matching local time, safe across all OSes/URLs):
   - `docs/wiki/egm/brainstorms/YYYYMMDD_HHmmss_<slug>.md`
   - `docs/wiki/egm/designs/YYYYMMDD_HHmmss_<slug>-design.md`
   - `docs/wiki/egm/reviews/YYYYMMDD_HHmmss_<slug>-review.md`
   - `docs/plans/YYYYMMDD_HHmmss_<slug>.md`
   Every file above MUST include a top **Project Traceability** table linking all 4 sibling phases (`Brainstorm`, `Formal Design`, `Review & Critique`, `Implementation Plan` — or `N/A` if skipped). Update the 4-column Traceability Matrix in `docs/wiki/egm/README.md`, link in `docs/wiki/index.md`, and append to `docs/wiki/log.md`.