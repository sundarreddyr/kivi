# PR-01 — Core schema and persistence

[SPEC-0002](../spec.md) AC-1–AC-7 persistence checks · [Delivery status](../spec.md#delivery)

## Scope and base

Start from the reviewed [SPEC-0001 / PR-02](../../0001-modular-foundation/plans/PR-02-module-boundaries.md) commit only after the owner resolves the spec’s implementation blockers. Add the household/member schema and persistence rules. Revise migration and test setup for PostgreSQL before implementation; older MySQL assumptions are superseded.

## Expected paths

`core/pom.xml`, `app/pom.xml`, `app/src/main/resources/application.properties`, `core/src/main/resources/db/migration/V1__households_and_members.sql`, `core/src/main/java/kivi/core/{Household,Member,MemberType,Status,State,Country,AuditFields}.java`, `core/src/test/java/kivi/core/ModelTest.java`, `app/src/test/java/kivi/{MigrationIT,PersistenceIT}.java`, this PR plan, `docs/specs/0002-households-and-users/spec.md`, `docs/STATUS.md` and `docs/codebase-map/index.md` — 18 paths. Recount after PostgreSQL replanning.

## Verification and recovery

Use the [shared setup and checks](../spec.md#setup-and-checks). Verify migrations on empty and already migrated databases, foreign keys, nullability, canonical enum strings and audit invariants. Follow the [backup, restore and forward-repair steps](../spec.md#recovery); do not drop populated tables to roll back.

No implementation or verification result is recorded. Add candidate identity and Dev, independent QA, Architect and delivery evidence here using the [PR evidence template](../../../templates/pr-review-template.md) when performed.
