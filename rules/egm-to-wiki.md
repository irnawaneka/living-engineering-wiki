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
3. **Archive & Index:** Store or archive EGM outputs under `docs/wiki/egm/{brainstorms,designs,reviews}/YYYY-MM-DD-<slug>.md`, link vetted designs in `docs/wiki/index.md`, and append a `design` entry (`## [YYYY-MM-DD] design | <title>`) to `docs/wiki/log.md`.