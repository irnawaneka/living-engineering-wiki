---
name: wiki-lint
description: 3-stage audit of docs/wiki/ and docs/plans/ against live code, versions, configs, and links
---

# Workflow: wiki-lint

Perform a staged health check across `docs/wiki/` and `docs/plans/` against live code (`services/`, `apps/`, `deploy/`, `infrastructure/`) without overflowing context in a single pass.

## Stages (Run Sequentially or Scoped by Argument)

### Stage 1: Structural, Link & Archive Integrity
1. Read `docs/wiki/index.md`, `docs/wiki/log.md`, and scan `docs/wiki/{platform,domains,egm,guidelines}/` plus `docs/plans/`.
2. Check for:
   - **Orphan pages:** Pages in `docs/wiki/` (including vetted `egm/designs/`) or `docs/plans/` not linked from `docs/wiki/index.md` or their domain `README.md`.
   - **Broken relative links & wikilinks:** Any `[...](...)` or `[[...]]` pointing to missing `.md` files.
   - **Stale metadata & missing log entries:** Outdated status tags/owners, or executed `plans/` / `egm/designs/` missing entries in `docs/wiki/log.md`.

### Stage 2: Version & Infrastructure Config Sync
1. Compare dependency/package versions (`package.json`, `pom.xml`, `pyproject.toml`, etc.) against documented versions in `docs/wiki/domains/` and service `README.md` files.
2. Compare container/deployment manifests (`docker-compose.yml`, ports, profiles, networks) against `docs/wiki/platform/`.

### Stage 3: Scoped Code-to-Docs Feature Parity (One Service/Domain at a Time)
1. Pick **one** target service or domain per pass so context stays focused.
2. Verify active API endpoints (REST/gRPC), database migrations/tables, and UI routes against `docs/wiki/domains/<product>/`.
3. Fix any drift found, append a `lint` entry (`## [YYYY-MM-DD] lint | Stage <1-3>: <scope>`) to `docs/wiki/log.md`, and sync via PR/MR.