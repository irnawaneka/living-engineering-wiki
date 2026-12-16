---
trigger: always_on
---

# Living Engineering Wiki Standard

Keep project documentation in Git-backed Markdown under `docs/`:
- `docs/raw/` — immutable drops (meeting notes, RFCs, design dumps); processed originals move via `git mv` to `docs/raw/ingested/`
- `docs/plans/` — append-only summaries of executed `/plan` work (`YYYY-MM-DD-<slug>.md`)
- `docs/wiki/` — synthesized, cross-linked Markdown (`[[wikilinks]]`), `index.md`, and append-only `log.md`, scaled into four layers:
  - `docs/wiki/platform/` — shared infra, IAM, networking, and CI/CD (written once, linked everywhere)
  - `docs/wiki/domains/<product>/` — isolated per-product specs and ADRs
  - `docs/wiki/egm/{brainstorms,designs,reviews}/` — Elephant–Goldfish Model (EGM) upstream artifacts
  - `docs/wiki/guidelines/` — team-wide engineering standards

## Mandatory Operations
1. **Query First:** Always read `docs/wiki/index.md` before opening large files in `docs/wiki/platform/*` or `docs/wiki/domains/*`. Follow `[[wikilinks]]` selectively and cite exact file sources.
2. **Plan Archiving:** After executing an approved `/plan`, archive a concise summary in `docs/plans/YYYY-MM-DD-<slug>.md`, register it in `docs/wiki/index.md`, and append a `plan` entry to `docs/wiki/log.md`.
3. **Post-Change PR/MR Sync:** Whenever code, configs, or specs change, update affected `docs/wiki/` pages, `index.md`, and `log.md` in the same branch before merging the PR/MR.