# SPEC-0002 — Household and user management

Draft · Delivery: **deferred** · [Core design](../../design-docs/0001-modular-monolith.md) · [Shared list](../../design-docs/0003-shared-household-list.md)

A household needs to record where it is and who belongs to it. Family, workers and guests can share a name or belong to more than one home without mixing their details.

## Scope

Repository owner · Approval pending

Core manages two tables and local development APIs to create, retrieve, list, correct, deactivate and reactivate records. A household can start empty. Deactivating a member preserves the record for attribution. A cook working in two homes has a separate member ID in each.

Exclude login, accounts, permissions, shopping requests, permanent deletion, postal lookup and public access. Until a trusted caller and household access policy exist, use synthetic data on isolated local systems only. Never log addresses, contact details or birth dates.

## Data model

Store enums as canonical strings. Required text must be nonblank after trimming. Proposed defaults and validation rules below await review.

Map generated IDs to Java `Long` and enforce the member foreign key in the database. Map enums with `@Enumerated(EnumType.STRING)` to string columns. Exclude ordinal storage and native database enums. Use `@Column(nullable = false)` for required columns and `nullable = true` for optional ones. Validate required text with `@NotBlank` and required enums with `@NotNull`; validate an optional birth date when supplied.

### `households`

| Column | Type | Nullable | Rule |
| --- | --- | --- | --- |
| `id` | BIGINT | No | Generated, stable primary key |
| `name` | Text | No | Household display name |
| `address_line_1` | Text | No | Building, house or flat |
| `address_line_2` | String | Yes | Optional street or additional address detail |
| `city` | Enum string | No | One of the owner-selected cities below |
| `state` | Enum string | No | One of the owner-selected states and territories below |
| `country` | Enum string | No | One of the owner-selected countries below |
| `postal_code` | Integer | No | Unrestricted integer values; no postcode-format or location validation |
| `timezone` | Text | No | Valid IANA zone, e.g. `Asia/Kolkata` |
| `status` | Enum string | No | `ACTIVE` by default or `INACTIVE` |

### `members`

| Column | Type | Nullable | Rule |
| --- | --- | --- | --- |
| `id` | BIGINT | No | Generated, stable primary key |
| `household_id` | BIGINT | No | Immutable foreign key to `households.id`, no cascading delete |
| `name` | Text | No | Display name, duplicates allowed |
| `member_type` | Enum string | No | `FAMILY`, `WORKER` or `GUEST` |
| `relationship` | Text | Yes | Free text such as sibling, cook, maid, nanny or friend |
| `date_of_birth` | Date | Yes | When supplied, no later than today in the household’s zone. Derive age in completed years when needed. |
| `phone_number` | Text | Yes | Preserve country prefix and leading zeros |
| `email` | Text | Yes | Validate address format when supplied |
| `status` | Enum string | No | `ACTIVE` by default or `INACTIVE` |

### Audit columns on both tables

| Column | Type | Nullable | Rule |
| --- | --- | --- | --- |
| `created_at` | UTC timestamp | No | Server time at creation, immutable |
| `updated_at` | UTC timestamp | No | Initially equal to creation time, refreshed on each successful change |
| `created_by` | BIGINT | Yes | Reserved for the trusted creator |
| `updated_by` | BIGINT | Yes | Reserved for the trusted updater |

Until actor identity is defined, both actor fields stay null. Reject client-supplied IDs and audit values on writes. A membership or relationship grants no permissions.

## Address choices

Address line 1 is mandatory nonblank text. City, state and country are mandatory enums stored as canonical strings. The owner selected these initial values:

- City: `AHMEDABAD`, `BENGALURU`, `CHENNAI`, `DELHI`, `HYDERABAD`, `JAIPUR`, `KOCHI`, `KOLKATA`, `MUMBAI`, `PUNE`.
- State or territory: `GUJARAT`, `KARNATAKA`, `TAMIL_NADU`, `DELHI`, `TELANGANA`, `RAJASTHAN`, `KERALA`, `WEST_BENGAL`, `MAHARASHTRA`.
- Country: `INDIA`.

Postal code is a mandatory integer with unrestricted values. Apart from enum membership and integer type, do not apply address-format, postcode or location validation, impose city-state matching, or invent numeric ranges. Postal lookup is deferred. Address line 2 is optional.

## Local API proposal

Use `POST` and `GET` on `/households` and `/households/{householdId}/members`. Use `GET` and `PATCH` on an individual resource by appending its ID. Change status through `PATCH`. Restrict member operations to the household in the path. Lists include inactive records with status; provide a separate active-only endpoint for each list. Inactive households and members cannot be corrected except by reactivation. Reactivating a household preserves every member status. An inactive household retains its members and blocks member writes; the active-household check and each member write must be atomic. A member cannot be reactivated while its household is inactive; reactivate the household first. Core publishes minimal household and member context through `kivi.core.api`; its precise shape remains to be specified.

Return 201 for creation, 200 for reads, lists and updates, 400 for invalid input, 404 for unknown or mismatched household and member IDs, and 409 for member writes blocked by an inactive household.

Maintain `core/openapi.yaml` as the authoritative contract and `core/postman_collection.json` by hand in the same PR. Check routes, permissions, payloads, errors and examples against the implementation and each other.

## Acceptance criteria

| ID | Starting state and action | Observable result | What must remain true | Independent check |
| --- | --- | --- | --- | --- |
| AC-1 | Create a household without address line 2, with required address fields including `CHENNAI`, `TAMIL_NADU`, `INDIA` and an integer postal code, then correct line 1 while active | Values persist, address line 2 is null, and the ID and active status stay the same | Creation audit values stay fixed | Read back and compare stored values |
| AC-2 | Omit a required field or send blank address line 1, an unknown address enum value, a non-integer postal code, an invalid IANA zone or invalid status | Reject the change | No new row or partial update; no postcode range, address-format or location validation | Compare rows and audit times before and after; verify acceptance of each selected enum value, unrestricted integer postal values and a city-state combination such as `CHENNAI` and `KERALA` |
| AC-3 | Add family, worker and guest entries, including duplicate names in two homes, with and without birth dates | Each gets its own ID and appears only in its home; omitted birth date is accepted | Optional details may remain null | List each home and compare IDs, categories and dates |
| AC-4 | Use an unknown parent, another home’s member ID, invalid type or future supplied birth date | Reject without revealing another home’s record | Membership and prior values stay unchanged | Check both homes and test the foreign key directly |
| AC-5 | In an active household, correct a member’s date of birth or contact detail, deactivate the member, attempt a correction, then reactivate | Correction persists, inactive correction fails and reactivation succeeds | ID and household stay fixed; record remains available for attribution | Compare stored record and phone formatting throughout |
| AC-6 | With an inactive member, deactivate its household, attempt household corrections, other member writes and member reactivation, then reactivate the household and the member | Corrections and member writes while the household is inactive fail; member reactivation returns 409; after household reactivation the member can be reactivated | Existing member IDs and statuses survive household deactivation and reactivation unchanged; active-household check and member write are atomic | Compare members and statuses before and after each step; exercise concurrent deactivation and member writes |
| AC-7 | Create and update each entity at controlled times, then submit forged audit fields | UTC timestamps reflect successful writes only; forged fields fail | Actor fields remain null | Check both tables and rejected write responses |
| AC-8 | List households and members containing active and inactive records, then use each separate active-only endpoint | Default lists include both statuses with status visible; active-only lists contain only active records | Records are not removed or modified by listing | Compare both lists with stored statuses |
| AC-9 | A consuming module obtains household and member context | It uses Core’s published minimal contract | No direct access to Core internals or tables | Review contract and module dependencies after its shape is specified |

## Open questions and decisions

Specify the minimal Core context contract and active-only endpoint routes. Confirm the remaining API proposal before implementation. Decide who can view and change a household and how to establish trusted actor identity before external use. Postal lookup and its provider are deferred.

## Delivery

Deferred until the [foundation](../0001-modular-foundation/spec.md) and the owner’s open product decisions permit implementation. The draft milestone covers AC-1–AC-9; acceptance and PR plans must be revisited after the open decisions. Existing plans predate these requirements and are not implementation-ready. Base each PR on its predecessor’s independently reviewed commit.

| PR plan | Acceptance IDs | Base | Status |
| --- | --- | --- | --- |
| [PR-01 — Core schema and persistence](plans/PR-01-schema.md) | AC-1–AC-7 persistence checks | Reviewed [SPEC-0001 / PR-02](../0001-modular-foundation/plans/PR-02-module-boundaries.md) commit | Planned — deferred |
| [PR-02 — Household API](plans/PR-02-household-api.md) | AC-1, AC-2, AC-6, AC-7 | Reviewed PR-01 commit | Planned — deferred |
| [PR-03 — Member API](plans/PR-03-member-api.md) | AC-3–AC-7 | Reviewed PR-02 commit | Planned — deferred |
| [PR-04 — Postal lookup and manual fallback](plans/PR-04-postal-lookup.md) | Historical proposal; no current acceptance mapping | Reviewed PR-03 commit | Deferred outside current scope; replan later |

### Setup and checks

Follow [foundation setup](../0001-modular-foundation/spec.md#setup) at the repository root. Before implementation, revise the schema and test setup for the [PostgreSQL decision](../../design-docs/0002-hosting-and-database.md#context-and-decision); the earlier MySQL setup is superseded. Verify the configured Supabase PostgreSQL version before implementation; it is currently unverified. Use an isolated test database and synthetic records only. No public listener or live postal provider is in scope.

Run `python3 scripts/check.py` and `mvn clean verify` for each PR. Expect valid links and passing unit and target-engine integration tests. For each API PR run the [local package](../../../README.md#build-and-run) with the isolated database, then `postman collection run core/postman_collection.json --env-var baseUrl=http://127.0.0.1:8080`. Expect passing assertions and parity with the authoritative OpenAPI file. QA independently compares stored state with each acceptance criterion.

### Recovery

Before migration Dev backs up the isolated schema and verifies restore in a separate database. Apply the additive schema before starting the new application. The prior build ignores these new tables. Stop writes on migration errors, broken household isolation, unexpected audit changes or failed contract checks. Preserve data and compare row counts, keys, timestamps and migration history against the backup.

For a partial migration, inspect applied changes and repair forward with a new migration. Never drop populated tables to roll back. Restore the previous build only if compatible; otherwise keep writes stopped until repaired. Repeat affected tests and verify no records were lost. These steps are planned, not rehearsed. No production rollout or destructive drill is authorized.
