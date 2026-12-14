# PR-04 — Postal lookup and manual fallback

[SPEC-0002](../spec.md) AC-2, AC-8 · [Delivery status](../spec.md#delivery)

## Scope and base

Start from the reviewed [PR-03](PR-03-member-api.md) commit. Add postal suggestions to household writes using deterministic local fixtures, not an unverified live provider. Require manual confirmation for ambiguous, missing or unavailable matches; never silently overwrite the address.

## Expected paths

`core/src/main/java/kivi/core/{PostalLookup,LocalPostalLookup,AddressValidator,HouseholdService,HouseholdDto}.java`, `core/src/test/java/kivi/core/{PostalLookupTest,AddressValidatorTest}.java`, `app/src/test/java/kivi/{PostalLookupIT,ApiContractIT}.java`, `core/openapi.yaml`, `core/postman_collection.json`, this PR plan, `docs/specs/0002-households-and-users/spec.md`, `docs/STATUS.md` and `docs/codebase-map/index.md` — 15 paths. Recount against the actual base.

## Verification and recovery

Use the [shared API checks](../spec.md#setup-and-checks). Simulate exact and ambiguous matches, timeouts and unsupported states. Verify only a reliable exact match fills fields, valid manual fallback persists and invalid input changes no stored data. Follow the [spec’s recovery](../spec.md#recovery), retaining manual entry when lookup fails.

No implementation or verification result is recorded. Add candidate identity and Dev, independent QA, Architect and delivery evidence here using the [PR evidence template](../../../templates/pr-review-template.md) when performed.
