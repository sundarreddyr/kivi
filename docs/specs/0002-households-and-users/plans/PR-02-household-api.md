# PR-02 — Household API

[SPEC-0002](../spec.md) AC-1, AC-2, AC-6, AC-7 · [Delivery status](../spec.md#delivery)

## Scope and base

Start from the reviewed [PR-01](PR-01-schema.md) commit after owner approval of the API proposal. Implement household operations with a complete, manually confirmed address and invariant-preserving validation. Keep access isolated and synthetic; do not expose a public domain API.

## Expected paths

`core/src/main/java/kivi/core/{HouseholdResource,HouseholdService,HouseholdRepository,HouseholdDto,ApiErrorMapper,AddressValidator}.java`, `core/src/test/java/kivi/core/{HouseholdServiceTest,AddressValidatorTest}.java`, `app/src/test/java/kivi/{HouseholdApiIT,ApiContractIT}.java`, `core/openapi.yaml`, `core/postman_collection.json`, this PR plan, `docs/specs/0002-households-and-users/spec.md`, `docs/STATUS.md` and `docs/codebase-map/index.md` — 16 paths. Recount against the actual base.

## Verification and recovery

Use the [shared API checks](../spec.md#setup-and-checks). Compare the API, authoritative OpenAPI and Postman assertions. Check invalid edits preserve rows and audit timestamps, forged audit fields fail, and inactive households block member writes. Follow the [spec’s recovery](../spec.md#recovery).

No implementation or verification result is recorded. Add candidate identity and Dev, independent QA, Architect and delivery evidence here using the [PR evidence template](../../../templates/pr-review-template.md) when performed.
