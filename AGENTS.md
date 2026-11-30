---
created_at: "2026-11-14T11:56:05+05:30"
created_by: "Codex"
updated_at: "2026-11-30T08:32:08+05:30"
updated_by: "Codex / Pi harness alignment session"
---

# Working in Kivi

## Mandatory reading order
1. Read this file and [ARCHITECTURE.md](ARCHITECTURE.md).
2. Read [documentation navigation](docs/index.md), then the relevant directory indexes.
3. Read the assigned spec in [specs/](docs/specs/index.md), its milestone plan, applicable workflows, and local instructions before editing.
4. Inspect branch, working tree, current revision, and the plan work-log. Preserve unrelated edits.

## Documentation location and feature lookup
All documentation lives under docs/ except root AGENTS.md, ARCHITECTURE.md, CLAUDE.md and README.md. No root index.md or per-package source indexes are required. Keep indexes for documentation directories; code is mapped through [codebase navigation](docs/codebase-map/index.md). Module-specific instructions/designs stay under docs/ and must be explicitly loaded for the task. Use scoped symbol/path search, inspect callers and tests, and expand lookup when evidence shows cross-module impact; planned edit scope does not limit review scope.

## Pi-discoverable resources
Pi discovers the on-demand [workflow router](.pi/skills/kivi-workflow/SKILL.md) and the `/kivi-plan` and `/kivi-review` prompt templates in `.pi/prompts/`. They are convenience entry points only: this file and `docs/agent-workflows/` remain the authoritative policies. Do not create Pi hooks, commands, or rules; add a `.pi/extensions` automation only after concrete owner approval. See the [Pi resource mapping](docs/agent-workflows/0016-pi-resources.md).

## Project location and directory naming
Use dedicated home-folder project roots: ~/BackEndProjects for backend and ~/FrontEndProjects for frontend. Do not create coding projects in default ChatGPT/Codex paths. New project/subdirectory names use lowercase kebab-case without spaces, except explicit owner names or language/tool-required conventions. Kivi migration to ~/BackEndProjects/kivi is pending destination access; do not claim it moved. Follow [directory and migration rules](docs/agent-workflows/0015-project-directories.md).

## Current authorization
The owner has authorized household-memory vision and modular-monorepo architecture planning for Kitchen and Wardrobe; see [vision and proposed boundaries](docs/design-docs/0001-household-memory-vision.md). On 2026-11-30, the owner additionally authorized the flat `common`/`kitchen`/`wardrobe` Maven source layout, `ai.kivi` group/package names, relocation of existing persistence to Common, YAML configuration, and independently bootable Quarkus dev modules. This does not approve provider integrations, a production deployment split, database migration, or the detailed [household/user CRUD draft](docs/specs/0001-household-user-crud.md); that spec and its milestone remain pending owner decisions and approval. Prior bounded authorization covers the minimal Quarkus main and Hibernate entity mappings for households, household members, users, roles, role permissions and user roles. Further behavior work requires approved specs/plans. Historical drafts in docs/archive remain historical, not reactivated. Proposed module guidance stays under docs/modules/<module>/ and must be explicitly loaded; retain one shared root policy.

## Non-negotiable rules
- Follow [workflows](docs/agent-workflows/index.md). Senior Engineer implements; QA independently verifies acceptance/integration/regression; Advisor independently reviews the whole proposed PR before commit. Do not review after every file edit.
- Advisor follows [detailed code-review criteria](docs/agent-workflows/0013-advisor-code-review.md). All maintained Java changes MUST follow [Google Java Style](docs/agent-workflows/0014-google-java-style.md); report formatter/manual-check evidence honestly.
- Use `lowerCamelCase` for Java fields, methods, parameters, and local variables, including entity fields such as `createdAt`, `createdBy`, `lastModifiedAt`, and `lastModifiedBy`. Use `UpperCamelCase` for Java types and follow Google Java Style for package names and constants.
- Use plural `snake_case` SQL table names, `snake_case` SQL column names, and singular Java entity types such as `User` for `users`.
- Consult Advisor during implementation only for doubt, unclear instructions, or anomalies. Stop dependent work and ask the owner after at most two unresolved resolution attempts. Never fabricate another agent's review.
- Each spec defines observable acceptance; each plan is a milestone with PR units, checklists, dependencies, recovery, migration safety, and evidence.
- Default PR limit: 20 changed tracked paths against its base. Exception: 21–25 only to finish one coherent workable unit, with recorded reason and Advisor agreement. Never exceed 25 after initial commit. Tests, docs, generated files, renames, and deletions count.
- Red–green–refactor for behavior changes; reproducing regression test for bugs. Explain non-executable changes. Implementation Engineer owns unit-test correctness; QA owns independent verification coverage.
- Run relevant checks before commit; full integration/regression suite after every commit while small. Run remote CI on pushes when configured. Require exact-candidate verification before merge. Do not mark absent suites or CI as passing.
- API-affecting changes MUST synchronize both openapi.yaml and postman_collection.json in the same PR. Locations are selected by the first applicable spec, not this bootstrap.
- Every checked checklist item requires evidence where applicable. Follow [revision-bound evidence](docs/agent-workflows/0011-revision-bound-evidence.md): identify the full pre-commit candidate and tested commit; refresh affected review/checks after changes.
- Follow [recovery and outcome checks](docs/agent-workflows/0012-recovery-and-outcome-checks.md): specs define observable success/failure; plans define recovery triggers/steps, post-recovery checks and migration safety, or justified N/A.
- Record unrelated debt and bugs individually. Security findings and evidence belong ONLY in local docs/security/, ignored by Git. Never force-add, publish, upload, or copy their details into public logs, reviews, specs, or PRs. Read [security handling](docs/agent-workflows/0008-findings-management.md).
- Begin context checkpointing near 60%; complete handover before 70% where measured. If usage is unavailable, use conservative milestone checkpoints and label estimates. Keep handover at most five lines, linking complete IST decision/work logs.
- Maintain created_at, created_by, updated_at, updated_by for each maintained file. Use [metadata policy](docs/agent-workflows/0010-audit-and-file-metadata.md); preserve real identities and distinguish roles from actors.
- Mechanical CI enforcement is deferred; [readiness review](docs/governance/0002-enforcement-readiness.md) is mandatory before the next commit. Manual checks apply now.

## Truth and authority
Owner instructions take priority. Current accepted records govern; archived drafts do not. New decisions supersede old decisions explicitly with links. Do not rely on chat memory in place of durable records. No commit, push, PR, suite result, reviewer approval, or context measurement may be claimed without evidence.
