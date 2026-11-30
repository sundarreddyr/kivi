---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-30T08:08:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# PLAN-0001 — Existing entity persistence and CRUD milestone

Status: draft; the owner authorized the source-layout prerequisite on 2026-11-30, while CRUD/migration behavior remains blocked on SPEC-0001 decisions/approval.
Spec: [SPEC-0001](../../../specs/0001-household-user-crud.md), AC-1–AC-8.
Started by: Pi coding assistant, planning/Senior Engineer role; locally declared session label `spec-planning`, not a provider agent ID.
Started at: 2026-11-22T20:46:28+05:30. Owner: repository owner (approval); Senior Engineer (execution).

## Goal and dependencies
Deliver one complete existing-entity milestone: reviewed Liquibase schema and Resource → Service → Repository/DAO CRUD, ready for later adapters. No cart/order implementation or voice parser. Follow the spec's dependency direction and contract-first sequence within each slice; do not merge nonfunctional resource stubs while waiting for services/data access.

Before behavior work:
- [x] Owner selected the flat `common`/`kitchen`/`wardrobe` Maven layout, `ai.kivi` coordinates, YAML configuration and relocation of existing persistence into `common`. This is source topology only; no database/schema behavior is approved.
- [ ] Approve spec and settle each decision affecting the next unit. Record decisions in the work log and spec; use ADRs for consequential accepted architecture decisions.
- [ ] Inventory current dirty tracked/untracked edits with the owner and establish a reviewed prerequisite base containing the entities/startup work. Do not absorb unrelated edits or claim all current changes belong to this milestone.
- [ ] Establish dependency resolution, selected JDK, MySQL version, local credentials/environment injection and disposable test database. Current startup limitations are historical reports, not freshly reproduced failures.
- [ ] Select independent QA and Advisor actors; no separate-agent tool is available in this session. Arrange separate reviewers/sessions before claiming their gates.
- [ ] Read [enforcement readiness](../../../governance/0002-enforcement-readiness.md) before the next commit, assign freshness ownership/cadence, and apply all manual gates.

## Work order
1. Confirm contracts/use-case rules and migration target; settle each blocking product question.
2. Prove migration generation and application on disposable MySQL; compare the approved baseline against Hibernate mappings including Envers. Merge a schema-capable, tested application slice.
3. For each API unit: write failing acceptance/service tests and its OpenAPI/Postman contract; implement Resource DTO/validation → Service use case/transaction → Repository persistence; green tests, refactor, independently verify/review the complete candidate.
4. Regress the entire delivered slice, rehearse recovery, and document callable service boundaries for later cart/order and command integration.

## PR units and path budgets
Budgets include production code, tests, contracts, metadata registry, docs, indexes and PR evidence. They are estimates, not permission to exceed the 20-path default. List exact paths/statuses against each actual base before coding; split a unit before 20 would be exceeded. Shared foundation classes count in the first unit that adds them. Every unit must be workable and tested; no temporary broken main. The owner's existing dirty candidate may already exceed the cap and needs separate reconciliation.

| Record | Goal / likely paths | Dependencies | Budget | Acceptance |
| --- | --- | --- | --- | --- |
| [PR-01](0001-schema-baseline.md) | Common POM/config; Liquibase master/baseline XML; diff-generation config or script; migration/repository test support and tests; local-development instructions; metadata and evidence | Approved spec, reconciled entity base and toolchain | ≤16 paths | AC-1, AC-8; audit schema part of AC-6 |
| [PR-02](0002-household-crud.md) | Household resource/service/repository, DTO container; shared actor/error infrastructure; HTTP/service/repository tests; both API artifacts and API index; metadata/evidence | PR-01; approved identity/removal/contracts | ≤20 paths | Household AC-2; AC-5–AC-8 |
| [PR-03](0003-user-crud.md) | User resource/service/repository, DTO container; tests; both API artifacts; metadata/evidence | PR-02 shared foundation | ≤15 paths | User AC-2; AC-5–AC-8 |
| [PR-04](0004-membership-crud.md) | Membership resource/service/repository, DTO container; scoping/constraint/HTTP tests; both API artifacts; metadata/evidence | PR-03 | ≤16 paths | AC-3; AC-5–AC-8 |
| [PR-05](0005-access-management-crud.md) | Role, permission and assignment slices, tests and contracts; split into 05a/05b/05c before work if exact list exceeds cap | PR-04; administrative authorization approved | ≤20 paths per independently workable subunit | AC-4; AC-5–AC-8 |

Existing six entity files and shared base are assumed to be in the prerequisite reviewed base, not free exclusions from path counts. If not, revise PR boundaries. Cross-household authorization required by an earlier unit cannot be postponed until PR-05; implement its minimum trusted authorization boundary before exposing those endpoints.

## Liquibase generation and migration sequence
- Add Quarkus Liquibase integration and a pinned compatible generation approach. First spike whether the matching Liquibase/Hibernate tooling correctly understands the current Jakarta/Quarkus mappings and Envers. If direct metadata diff is incompatible, generate reference DDL using Hibernate on an isolated reference MySQL schema, then diff that reference against the empty baseline/target. Record exact dependency versions and commands; these are proposed approaches, not verified working commands.
- Keep generation developer-invoked against disposable databases; never run generation as runtime schema mutation. Commit reviewed XML changesets under `common/src/main/resources/db/changelog/` and configure explicit migration ownership/startup ordering.
- Inspect generated SQL before apply: identity types, timestamp precision/timezone round-trip, column lengths, foreign/unique keys, audit tables and revision metadata, indexes, engine/collation and delete behavior. Resolve naming drift explicitly. Do not allow generated drops merely because a diff proposes them.
- Use Hibernate schema validation after Liquibase; leave ORM create/update disabled. Choose and test a startup mode that fails on incompatible schemas. Keep local provisioning separate from production rollout authority.
- Verify empty install, second no-op update, mapping parity, insertion/update and Envers revision behavior. For later changes add immutable incremental changesets; test old-baseline → new-state upgrade with fixtures. Existing database adoption, if needed, requires an approved reconciliation path before any baseline marking.

## Acceptance and test matrix
| Criteria | Red/green and observable checks | Independent QA |
| --- | --- | --- |
| AC-1 | Empty MySQL migration test; second apply leaves changeset/schema counts unchanged; Hibernate validates; reviewed diff is empty/unexplained drift fails | Inspect physical schema against mappings and audit fixtures |
| AC-2 | Service tests first; HTTP create/read/update/list/remove; read after restart; duplicate and boundary validation cases | Execute collection and verify persistence directly |
| AC-3/AC-4 | Duplicate/racing insert, invalid references, immutable relationship and wrong-household tests; trusted permission checks | Multi-household fixtures and unauthorized role mutations |
| AC-5 | OpenAPI validation, explicit manual contract/collection comparison, HTTP response assertions | Run positive and negative Postman scenarios; record runner/version |
| AC-6 | Mock/stub repository unit tests, real-MySQL repository tests, non-HTTP service invocation, audit actor and failed-transaction tests | Observe committed state and Envers history independently |
| AC-7 | Approved delete/deactivate matrix including dependents, repeat calls, inactive visibility and reactivation | Check orphan absence and retained history |
| AC-8 | Fault-injected transaction/migration cases on disposable MySQL; known fixtures compared after recovery | Independently rehearse approved recovery and restart |

Proposed build gate: `mvn verify` from repository root after wiring the actual unit/integration-test lifecycle. Do not call this a complete suite until test discovery and integration execution are verified. Record exact Maven profiles, DB/JDK versions, formatter command and coverage/scenario results. Use real MySQL for persistence evidence, not an in-memory replacement. Behavior requires red–green–refactor; this initial planning change is non-executable documentation and gets structural checks only.

## Recovery procedure and migration safety
Status: planned, not rehearsed. Recovery actor: implementing engineer for disposable local environments; owner approval required for persistent environments.

Triggers: unexpected destructive generated SQL, schema drift, failed/partial migration, incompatible application startup, unauthorized access, or failed data/audit invariants. Stop dependent work and traffic/startup; preserve diagnostics without publishing sensitive data. Escalate after at most two unresolved resolution attempts.

1. Before migration, identify environment and actual starting schema; record changeset status and fixture counts. For persistent data, require an authorized backup and demonstrated restore before rollout; no persistent migration is authorized by this plan.
2. On disposable empty-install failure, stop the app, inspect actual DDL and Liquibase lock/history state. MySQL DDL can commit independently; do not assume changeset transactions roll it back. Recreate only the explicitly disposable database, then replay the corrected, unapplied baseline.
3. Where data exists, do not drop/rebaseline or edit applied changesets. Diagnose partial DDL, preserve data, and propose reviewed forward-repair changesets. Release a stale migration lock only after confirming no migrator runs. If restore is required, get owner approval, restore into an isolated target, validate it, and explicitly plan cutover/data-loss implications.
4. Revert application code only when schema compatibility is proven; otherwise retain the stop condition and forward-repair. Reverting code is not schema/data rollback. Baseline down-migration is not safe for retained data.
5. Re-run migration validation/no-op update, ORM validation, startup, fixture read/update, row/relationship counts, audit-history checks and the relevant suite. Compare against pre-failure fixtures; record all differences and reviewer outcome.

Initial rollout uses an empty DB: migrate before enabling persistence-dependent behavior. Before any populated upgrade, define old/new application compatibility and expand/contract sequencing as needed; no rolling-version compatibility is assumed for this baseline. Recovery cannot be marked complete merely because a backup exists.

For this documentation-only planning candidate: restore only this session's document changes if rejected, preserve pre-existing edits, then repeat links/metadata/whitespace checks. Runtime rollback is not applicable because no code/schema is changed.

## Evidence identity and completion
Observed branch: `main`; initial HEAD/base: `a614663b7c80648c9ac0609944347a3859b10428`. Working tree was already dirty; the plan work log records scope. Each PR must replace provisional base with its actual base, list added/modified/deleted paths, record a reproducible SHA-256 digest covering final path/status/content (including untracked additions), and bind checks/reviews to that candidate. Exclude an evidence record from its own digest and state the exclusion. Follow [revision-bound evidence](../../../agent-workflows/0011-revision-bound-evidence.md).

- [ ] Each PR record includes red/green evidence, exact candidate, independent QA/Advisor outcomes and applicable recovery evidence.
- [ ] Readiness, Google Java Style, metadata, API artifacts and ≤20-path checks completed before commit.
- [ ] After every commit, full available integration/regression checks run against the actual SHA; remote CI on push when configured; exact merge candidate verified.
- [ ] Architecture/codebase map and development documentation updated to actual delivered boundaries.
- [ ] Owner decisions and limitations retained; all acceptance evidence linked; work log and ≤5-line handover current.

No test pass, reviewer approval, commit, push or deployed behavior is implied by this plan. Work log: [work-log.md](work-log.md).
