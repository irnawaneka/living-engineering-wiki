---
trigger: always_on
---

# Multi-Repo Documentation Sync Guard

Apply this rule when `docs/` lives in its own Git repository alongside separate service/app repositories inside the same workspace. (Remove this file if you use a single monorepo.)

## Mandatory Checks Before Finishing Any Task
1. **Separate Git Status Check:** Before declaring a feature, fix, or refactor complete, run `git status` in both the modified service repo(s) AND the `docs/` repo. Never leave updated `docs/wiki/` or `docs/plans/` files uncommitted.
2. **Aligned Branch Naming:** When code and documentation change together, use a matching branch name across repos (for example, `feat/rbac-middleware` in the service repo and `docs/rbac-middleware` in `docs/`) so reviewers can cross-link PRs/MRs easily.
3. **Cross-Link PRs/MRs:** Reference the corresponding code PR/MR URL inside the `docs/` PR/MR description (and vice versa), and ensure `docs/wiki/log.md` records the change date and scope.
4. **Never Mix Remotes or Force-Push:** Commit and push each repository independently to its own remote. Do not run recursive `git add` across nested `.git` directories.