---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-30T08:18:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# PLAN-0001 work log

Owner: Senior Engineer. Status: planning only; no implementation or independent review performed.
Actor: Pi coding assistant, local session label `spec-planning`.

## 2026-11-22 IST — First owner-defined spec planning
- Owner requested spec-driven planning for the kitchen backend: household, users, cart and order overall; first complete existing entities with Liquibase changelog diff and CRUD through Resource → Service → data access. Future voice/text commands should reuse the services/APIs.
- Initial observation at 20:46:28+05:30: branch `main`, HEAD `a614663b7c80648c9ac0609944347a3859b10428`; 13 pre-existing modified tracked paths plus untracked application/entity/workflow/development/governance files. No changes were staged or committed in this session. Earlier handover branch/startup statements are historical, not current verification.
- Read architecture, documentation/spec/plan/codebase indexes, templates and applicable planning/API/metadata/recovery/evidence workflows. Inspected all six entities, shared audit base, Maven configuration and application properties. No cart/order implementation, migration, API stack or tests found in the inspected application/module source tree.
- Created draft SPEC-0001 and PLAN-0001 with PR records; proposed six-entity completion, deferred cart/order/voice to separately defined specs, and preserved all implementation edits. Proposed defaults are not owner-approved decisions.
- Blocking decisions: endpoint scope, deletion/deactivation and dependents, trusted identity/authorization, MySQL/baseline/Envers, JDK/module ownership, contract/validation defaults. Next action: owner answers and approves the draft before dependent behavior work.
- Independent QA/Advisor unavailable in this tool session and not claimed. No Maven, MySQL, HTTP, Postman, formatter, runtime recovery, commit, push or CI result claimed.

## Planning verification
Evidence scope: the new spec, this milestone directory, and edited specs/plan indexes and handover only. Pre-existing implementation/workflow changes remain excluded. Documentation checks and candidate digest are recorded below. The digest excludes this work log to avoid self-reference; verify the log separately by inspection and link/metadata checks. No approval is attached to the digest.

At 2026-11-22T20:51:17+05:30, Pi coding assistant ran:
- `python3 scripts/check.py`: passed Maven module/XML and repository Markdown local-link checks.
- `git diff --check`: passed for tracked diffs (including pre-existing edits); a separate Python check covered all 13 planning files, including untracked files, for required front matter and trailing whitespace: passed.
- Planning candidate SHA-256: `66d7b0bc9de787fd4ba75b612e98064eb7cd81f8bf3afe702b08e3ec3688e042`, base `a614663b7c80648c9ac0609944347a3859b10428`.

Digest reproduction: sort repository-relative paths lexicographically from `docs/STATUS.md`, `docs/specs/index.md`, `docs/specs/0001-household-user-crud.md`, `docs/exec-plans/index.md`, `docs/exec-plans/active/index.md`, and every `*.md` directly in this milestone directory except `work-log.md`. Treat the four existing index/handover paths as `M` and the spec plus milestone paths as `A`. Feed UTF-8 `status + NUL + path + NUL`, then raw file bytes, then NUL into one SHA-256 in that order. This is the planning scope only, not an identity for the unrelated dirty working tree. The log's subsequent evidence update is outside that digest; structural checks are rerun after the update. No runtime behavior changed, so runtime red/green tests are not applicable to this candidate.

## 2026-11-30 IST — Owner-authorized modular source restructuring
- Owner explicitly authorized a flat Maven reactor with `common`, `kitchen`, and `wardrobe` peer directories; group ID `ai.kivi`; packages `ai.kivi.common`, `ai.kivi.kitchen`, and `ai.kivi.wardrobe`; existing persistence moved into Common; and YAML-only application configuration. This supersedes the prior no-relocation proposal for the source-layout prerequisite only.
- Moved source rather than deleting it: existing `KiviApplication` and all household/user/role mappings are now under `common/src/main/java/ai/kivi/common`; Kitchen is under `kitchen/src/main/java/ai/kivi/kitchen`; Wardrobe is a new module. All three are Quarkus applications for local dev-mode smoke checks. This does not approve separate production deployment, schema migration, CRUD/API behavior, or provider integrations.
- Replaced `application.properties` with `application.yml` in Common and added equivalent YAML configuration to Kitchen and Wardrobe. Added `quarkus-config-yaml` to each application POM. ORM remains explicitly inactive and no database migration or connection was attempted.
- Baseline `mvn -o -q validate` failed because children still named the parent `dev.kivi` while the root was `org.kivi`. After the restructure, `mvn -o -q validate`, `mvn -q test`, and `mvn -q install -DskipTests` passed. Direct `mvn quarkus:dev` smoke checks from `common/`, `kitchen/`, and `wardrobe/` each started Quarkus successfully and were stopped cleanly. There are no tests in these modules and no HTTP/API behavior to verify.
- A prior staged package-info rename and unrelated dirty changes were present before this work. The implementation preserves their content; no commit, push, independent QA result, Advisor review, migration/recovery rehearsal, or CI result is claimed. Final candidate digest/review remains pending because the worktree includes pre-existing changes.
- Final structural checks at the current working candidate: `python3 scripts/check.py`, `git diff --check`, and `mvn -q verify` passed. Common was also restarted with its final YAML configuration and emitted no unrecognized-configuration warning. Independent QA and Advisor review are still pending; the implementation agent did not self-approve the change.

### Candidate identity and commit boundary
Base: `a614663b7c80648c9ac0609944347a3859b10428`. The deterministic source-layout scope digest is `56adee6077d1d96e2734e878c4a12206e96079bb3193396028584a05152121e8`; it covers 11 modified paths, 5 removed legacy paths, and 17 added module paths. `work-log.md` is excluded to avoid self-reference, and the pre-existing staged interim path `apps/backend/src/main/java/org/kivi/package-info.java` is excluded because it is replaced by the final Common package-info path.

Reproduce it by sorting the path lists from this entry in the recorded M/D/A order; for each modified or added path, feed UTF-8 `status + NUL + path + NUL + SHA-256(file bytes) + NUL`; for each deletion, feed `status + NUL + path + NUL`; then SHA-256 the byte stream. This is a working-candidate identity, not a commit identity. Its 33 paths exceed the 25-path maximum and overlap pre-existing dirty work, so it must be reconciled and split into independently workable source and documentation PR units before any commit. No Advisor exception or commit authorization is claimed.
