# SPEC-0001 — Household and user management

Draft · [Core design](../design-docs/0002-modular-monolith.md) · [Shared list](../design-docs/0001-shared-household-list.md)

A household needs to record where it is and who belongs to it. Family, workers and guests can share a name or belong to more than one home without mixing their details.

## Scope

Repository owner · Approval pending

Core manages two tables and local development APIs to create, retrieve, list, correct and deactivate records. A household can start empty. Deactivating a member preserves the record for attribution. A cook working in two homes has a separate member ID in each.

Exclude login, accounts, permissions, shopping requests, permanent deletion and public access. Until a trusted caller and household access policy exist, use synthetic data on isolated local systems only. Never log addresses, contact details or birth dates.

## Data model

Store enums as canonical strings. Required text must be nonblank after trimming. Proposed defaults and validation rules below await review.

Map generated IDs to Java `Long` and enforce the member foreign key in the database. Map enums with `@Enumerated(EnumType.STRING)` to string columns. Exclude ordinal storage and native database enums. Use `@Column(nullable = false)` for required columns and `nullable = true` for optional ones. Validate required text with `@NotBlank` and required enums and birth dates with `@NotNull`.

### `households`

| Column | Type | Nullable | Rule |
| --- | --- | --- | --- |
| `id` | BIGINT | No | Generated, stable primary key |
| `name` | Text | No | Household display name |
| `address_line_1` | Text | No | Building, house or flat |
| `address_line_2` | Text | Yes | Street or additional address detail |
| `city` | Text | No | Free text, any nonblank city |
| `state` | Enum string | No | State or union territory in the selected country |
| `country` | Enum string | No | Confirmed two-letter country code |
| `postal_code` | Text | No | Preserve the exact digits. For India, require six digits with a nonzero first digit. |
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
| `date_of_birth` | Date | No | No later than today in the household’s zone. Derive age in completed years when needed. |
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

Use the [ISO 3166-1 alpha-2 list](https://www.iso.org/iso-3166-country-codes.html) as the country enum source. The first proposed address set supports India only. Offer `IN` for confirmation. A postal code alone cannot establish country. See [UPU country-specific addressing guidance](https://www.upu.int/en/Postal-Solutions/Programmes-Services/Addressing-Solutions).

The proposed state enum covers all 28 states and 8 union territories in the [National Portal of India directory](https://www.india.gov.in/directory/contact-directory/state-uts). Use uppercase names with underscores, such as `TAMIL_NADU`, `DELHI` and `ANDAMAN_AND_NICOBAR_ISLANDS`.

Use the confirmed country and postal code to suggest a city and state only for one reliable exact match with a nonblank city and a supported state. For missing, ambiguous or unavailable results, require manual confirmation of a valid combination. Resolve conflicting entries before saving. Reject unsupported state or country values without guessing or partially writing an address. [India Post’s locator](https://www.indiapost.gov.in/locate-postoffice) is for human reference. Test the lookup with deterministic local examples pending verification of a live provider.

## Local API proposal

Use `POST` and `GET` on `/households` and `/households/{householdId}/members`. Use `GET` and `PATCH` on an individual resource by appending its ID. Change status through `PATCH`. Restrict member operations to the household in the path. An inactive household retains its members but blocks further member writes.

Return 201 for creation, 200 for reads, lists and updates, 400 for invalid input, 404 for unknown or mismatched household and member IDs, and 409 for member writes blocked by an inactive household.

Maintain `core/openapi.yaml` as the authoritative contract and `core/postman_collection.json` by hand in the same PR. Check routes, permissions, payloads, errors and examples against the implementation and each other.

## Acceptance criteria

| ID | Starting state and action | Observable result | What must remain true | Independent check |
| --- | --- | --- | --- | --- |
| AC-1 | Create a household in Madurai without address line 2, then correct line 1 | Free-text city persists, line 2 stays null, same ID and active status | Creation audit values stay fixed | Read back through API and compare stored values |
| AC-2 | Omit a required field or send a blank first address line, invalid zone, status or PIN | Reject the change | No new row or partial update | Compare rows and audit times before and after |
| AC-3 | Add family, worker and guest entries, including duplicate names in two homes | Each gets its own ID and appears only in its home | Optional details may remain null | List each home and compare IDs and categories |
| AC-4 | Use an unknown parent, another home’s member ID, invalid type or missing or future birth date | Reject the operation without revealing another home’s record | Membership and prior values stay unchanged | Check both homes and test the foreign key directly |
| AC-5 | Correct a date of birth or contact detail, then deactivate the member | Corrections persist and status becomes inactive | ID and household stay fixed. The record remains available for attribution. | Compare stored record before and after, including phone formatting |
| AC-6 | Deactivate a household, then try to add or change members | Member writes fail | Existing member records survive unchanged | Compare all member IDs and statuses |
| AC-7 | Create and update each entity at controlled times, then submit forged audit fields | UTC timestamps reflect successful writes only. Forged fields fail. | Actor fields remain null | Check both tables and rejected write responses |
| AC-8 | Try an exact postal match, multiple matches, timeout and an unsupported state | Only the exact match fills fields. Manual confirmation works for supported alternatives. | No silent overwrite or invalid location persists | Run isolated fixtures and compare the saved address |

## Open questions and decisions

Confirm initial country coverage, status transitions and the API proposal before implementation. Decide who can view and change a household, how to establish trusted actor identity and which provider can supply reliable postal matches before external use.

## Milestones

[PLAN-0003 — Households and members](../exec-plans/active/0003-households-and-members/plan.md) covers AC-1 through AC-8 after the [foundation](0005-modular-foundation.md).
