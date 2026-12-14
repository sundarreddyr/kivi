# PR-03 — Member API

[SPEC-0002](../spec.md) AC-3–AC-7 · [Delivery status](../spec.md#delivery)

## Scope and base

Start from the reviewed [PR-02](PR-02-household-api.md) commit. Implement household-scoped member operations without changing membership or exposing another household’s records. Keep optional contact formatting and attribution intact.

## Expected paths

`core/src/main/java/kivi/core/{MemberResource,MemberService,MemberRepository,MemberDto}.java`, `core/src/test/java/kivi/core/MemberServiceTest.java`, `app/src/test/java/kivi/{MemberApiIT,HouseholdScopeIT,ApiContractIT}.java`, `core/openapi.yaml`, `core/postman_collection.json`, this PR plan, `docs/specs/0002-households-and-users/spec.md`, `docs/STATUS.md` and `docs/codebase-map/index.md` — 14 paths. Recount against the actual base.

## Verification and recovery

Use the [shared API checks](../spec.md#setup-and-checks). Exercise two homes with identically named members, mismatched IDs, concurrent household deactivation, required and future birth dates, immutable membership and preserved audit values. Compare both homes’ stored state after rejected writes. Follow the [spec’s recovery](../spec.md#recovery).

No implementation or verification result is recorded. Add candidate identity and Dev, independent QA, Architect and delivery evidence here using the [PR evidence template](../../../templates/pr-review-template.md) when performed.
