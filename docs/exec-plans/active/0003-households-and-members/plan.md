# PLAN-0003 — Households and members

Repository owner · Draft · [SPEC-0001](../../../specs/0001-households-and-users.md) AC-1–AC-8

## Scope and dependencies

Start from the reviewed PR-0007 commit. Follow [foundation setup](../0002-modular-foundation/plan.md#scope-and-dependencies) at the repository root. Verify `mysql --version` and `postman --version`. Supply an isolated MySQL 8.4 test database through runtime configuration and use synthetic records only. No public listener or live postal provider is in scope.

## PR sequence

Base each PR on its predecessor’s reviewed commit. Count four common paths per PR — its evidence record, this plan, `docs/STATUS.md` and `docs/codebase-map/index.md`. In the table, M means `core/src/main/java/kivi/core/`, T means `core/src/test/java/kivi/core/` and I means `app/src/test/java/kivi/`. Each API PR also includes `core/openapi.yaml` and `core/postman_collection.json`. Braces expand into separate files.

| PR and base | Scope | Further expected paths and total | Main risk and check |
| --- | --- | --- | --- |
| [PR-0008](0008-schema.md) after PR-0007 | Schema and rules, AC-1–AC-7 persistence checks | `core/pom.xml`, `app/pom.xml`, `app/src/main/resources/application.properties`, `core/src/main/resources/db/migration/V1__households_and_members.sql`, M `{Household,Member,MemberType,Status,State,Country,AuditFields}.java`, T `ModelTest.java`, I `{MigrationIT,PersistenceIT}.java` · 18 | Verify migrations on empty and already migrated schemas, foreign keys, nullability, string values and audit changes |
| [PR-0009](0009-household-api.md) after PR-0008 | Household API, AC-1, AC-2, AC-6, AC-7 | M `{HouseholdResource,HouseholdService,HouseholdRepository,HouseholdDto,ApiErrorMapper,AddressValidator}.java`, T `{HouseholdServiceTest,AddressValidatorTest}.java`, I `{HouseholdApiIT,ApiContractIT}.java` · 16 | Require a complete manually confirmed address. Confirm invalid edits leave the original row and timestamps intact |
| [PR-0010](0010-member-api.md) after PR-0009 | Member API, AC-3–AC-7 | M `{MemberResource,MemberService,MemberRepository,MemberDto}.java`, T `MemberServiceTest.java`, I `{MemberApiIT,HouseholdScopeIT,ApiContractIT}.java` · 14 | Check two homes with identically named members, mismatched IDs and concurrent deactivation |
| [PR-0011](0011-postal-lookup.md) after PR-0010 | Postal suggestions on household writes, AC-2, AC-8 | M `{PostalLookup,LocalPostalLookup,AddressValidator,HouseholdService,HouseholdDto}.java`, T `{PostalLookupTest,AddressValidatorTest}.java`, I `{PostalLookupIT,ApiContractIT}.java` · 15 | Simulate exact, ambiguous and failed matches. Verify manual fallback and no silent address changes |

All four PRs are planned. Run `python3 scripts/check.py` and `mvn clean verify` for each. Expect clean links and passing unit and MySQL integration tests. For each API PR run the [local package](../0002-modular-foundation/plan.md#pr-sequence) with the isolated database, then run `postman collection run core/postman_collection.json --env-var baseUrl=http://127.0.0.1:8080`. Expect passing assertions and parity with the authoritative OpenAPI file. QA independently compares stored state with each acceptance criterion.

## Recovery

Before migration Dev backs up the isolated schema and verifies restore in a separate database. Apply the additive schema before starting the new application. The prior build ignores these new tables. Stop writes on migration errors, broken household isolation, unexpected audit changes or failed contract checks. Preserve data and compare row counts, keys, timestamps and migration history against the backup.

For a partial migration, inspect applied changes and repair forward with a new migration. Never drop populated tables to roll back. Restore the previous build only if compatible, otherwise keep writes stopped until repaired. For failed postal lookup retain manual entry. Repeat the affected tests and verify no records were lost. These steps are planned, not rehearsed. No production rollout or destructive drill is authorized.

## Completion

Review each PR’s evidence, resolve gaps and verify local API results against the spec. The owner and Dev review docs, CI candidates, responsibilities and timing before any later release plan.
