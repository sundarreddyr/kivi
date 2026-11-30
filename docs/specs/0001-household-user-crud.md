---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-30T08:08:00+05:30"
updated_by: "Codex / modular-monolith-restructure session"
---

# SPEC-0001 — Existing household and user entities: schema and CRUD

Status: draft; owner authorized the source-layout prerequisite on 2026-11-30, not the CRUD/migration behavior in this draft.
Owner: repository owner (product decisions); Senior Engineer (maintenance).
Plan: [PLAN-0001](../exec-plans/active/0001-household-user-crud/plan.md).

## Problem and goals
Complete the loop from the existing Hibernate entities to a versioned MySQL schema and usable CRUD APIs. Establish the first backend slice for the kitchen idea. Later cart/order APIs and voice-to-text/text-to-command adapters must reuse these APIs and application services rather than duplicate business rules.

The owner's direction on 2026-11-22 authorizes this first specification/planning task, replacing the earlier instruction to wait for the first owner-defined spec. Acceptance of the detailed draft and resolution of its decisions remain implementation prerequisites.

## Observed starting point
- `common` contains `Household`, `User`, `HouseholdMember`, `Role`, `RolePermission`, `UserRole`, and shared `AuditedEntity` under `ai.kivi.common.persistence`. The owner authorized this source relocation only; it does not create a schema or CRUD API.
- Membership connects users to households; user roles reference a membership; roles/permissions are shared definitions. IDs use identity-generated `Long`; audit fields and Envers annotations already exist.
- MySQL, Hibernate ORM and Envers dependencies exist. ORM is disabled in current configuration. No Liquibase files, REST resources, services, repositories, or tests were found in the inspected application/module source tree.
- Root compiler release is 21; the documented owner preference for Java 25 requires reconciliation, not a silent upgrade.

## Scope and non-goals
Proposed scope: migrate all six existing entity tables plus the schema required by Envers; implement CRUD for households, users, memberships, roles, role permissions, and membership-scoped role assignments, subject to approval of public access and deletion rules.

Non-goals: cart/order models and endpoints, inventory/catalog, checkout/payment, voice transcription, command interpretation, authentication-provider implementation, and production deployment. Cart and order require separate specifications defining their domain and lifecycle; their absence must not be disguised as completed work.

## Proposed design and contract
Dependency direction: **Resource → Service → Repository/DAO → Hibernate ORM → MySQL**. This is both the request flow and contract-first implementation order; merge complete tested vertical slices, not disconnected layers.

- Resources handle HTTP, request validation and DTO mapping; never expose entities or call repositories directly.
- Services own use-case rules, transactions, household boundaries, and trusted actor context. They do not depend on HTTP request/response types or voice/text parsing.
- Repositories own persistence queries and scoped lookup. Use injected repositories/DAOs backed by `EntityManager`; confirm this choice before implementation. No active-record persistence in resources/services.
- Response DTOs include stable identifiers and approved audit metadata, never lazy entity graphs. Caller-supplied audit identity is not authoritative.
- Proposed contract authority: reviewed, design-first `docs/api/openapi.yaml`; synchronized `docs/api/postman_collection.json` in every API-affecting PR. Create neither as an empty placeholder in this planning change.

Proposed route families (not yet implemented):

| Aggregate | Collection route | Detail route |
| --- | --- | --- |
| Households | `/api/v1/households` | `/api/v1/households/{householdId}` |
| Users | `/api/v1/users` | `/api/v1/users/{userId}` |
| Memberships | `/api/v1/households/{householdId}/members` | `/api/v1/households/{householdId}/members/{memberId}` |
| Roles | `/api/v1/roles` | `/api/v1/roles/{roleId}` |
| Role permissions | `/api/v1/roles/{roleId}/permissions` | `/api/v1/roles/{roleId}/permissions/{permissionId}` |
| User role assignments | `/api/v1/households/{householdId}/members/{memberId}/roles` | `/api/v1/households/{householdId}/members/{memberId}/roles/{assignmentId}` |

Proposed operations: POST collection; GET collection/detail; PUT detail for mutable fields; DELETE detail using the approved removal policy. Immutable relationship assignments are created/read/removed, not arbitrarily re-parented; decide whether PUT is unnecessary for `RolePermission` and `UserRole`. List endpoints use bounded pagination and deterministic ordering (proposed `offset=0`, `limit=20`, maximum 100, ordered by ID). Proposed statuses: 201 + Location on create, 200 on reads/updates, 204 on removal, 400 invalid input, 404 unavailable/scoped-missing resource, 409 uniqueness/dependency conflict, 401/403 when authentication/authorization applies. Use a shared documented error envelope; finalize schemas, auth and semantics before coding each slice.

## Acceptance criteria
All criteria are proposed and unchecked; evidence is pending.

- [ ] AC-1 — On an empty approved MySQL version, Liquibase applies the reviewed baseline, producing the six entity tables, necessary Envers revision/audit schema, keys, lengths, nullability and uniqueness constraints. Hibernate validation succeeds without creating/updating schema. Reapplying changes is a no-op; an approved-baseline-versus-mapping diff has no unexplained changes.
- [ ] AC-2 — Given a valid household or user request, create → read → update → list → remove/deactivate follows the approved contract, and committed data survives application restart. Missing IDs return the documented error; invalid fields return 400 without writes; duplicate usernames return 409 without exposing SQL internals.
- [ ] AC-3 — Given existing users/households, membership CRUD preserves uniqueness of `(household_id, user_id)` and immutable parent links. Requests addressed through another household never read or mutate that membership. Unknown references and duplicate membership requests produce documented errors and no partial writes.
- [ ] AC-4 — Approved role, permission and role-assignment operations preserve the existing unique keys and membership scope. Invalid references, duplicate assignments, and unauthorized privilege changes are rejected without partial writes. Immutable permission/assignment keys are not silently updated.
- [ ] AC-5 — Every API operation has matching OpenAPI and Postman definitions, request/response examples, validation, status/error semantics, pagination where applicable, permission requirements and deletion behavior. Postman scenarios exercise real application behavior, not only schema validation.
- [ ] AC-6 — Resource/service/repository boundaries are exercised by tests. The same service use case can be called without an HTTP or voice adapter. Successful writes attribute audit metadata to a trusted actor and create expected Envers history; rejected/rolled-back writes leave neither partial domain state nor committed audit revisions.
- [ ] AC-7 — Removal/deactivation follows the approved relationship policy, preserves required audit history and does not orphan memberships, permissions or assignments. Repeated removal and subsequent read/list behavior match the contract. Tests cover relationships and inactive entities.
- [ ] AC-8 — Failed migration and failed multi-write service operations leave a diagnosable, recoverable state. Recovery on disposable MySQL is demonstrated with known fixture data preserved; the application does not accept traffic against an incompatible schema.

## Outcomes and invariants
Success is persisted, contract-observable CRUD plus validated, repeatable schema management—not compilation alone. Failures must not cause cross-household access, client-forged attribution, orphan rows, accidental cascading loss, or partial use-case writes. Schema application failure stops dependent rollout. Existing persistent databases must be inspected and reconciled before applying a baseline; no automatic `changelogSync`, drop/recreate, or invented production baseline.

## Milestones and follow-on roadmap
| Plan/spec | Scope | Dependencies | Status |
| --- | --- | --- | --- |
| [PLAN-0001](../exec-plans/active/0001-household-user-crud/plan.md) | Existing entity migrations and CRUD; AC-1–AC-8 | Draft approval and decisions below | Draft |
| Future cart spec | Cart ownership, items, quantities, lifecycle and CRUD | Household/user boundaries; owner-defined domain | Not authored |
| Future order spec | Order creation, cart conversion if desired, immutable snapshots and lifecycle | Owner-approved cart/order rules | Not authored |
| Future voice/text integration spec | Interpret commands and invoke existing contracts/services | Stable APIs and explicit command safety rules | Not authored |

## Decisions required before dependent implementation
1. **Endpoint scope:** expose CRUD for all six entity types, or only households/users/memberships with roles and permissions managed internally? Proposed: complete all six, restrict administrative operations.
2. **Removal:** hard deletion or deactivation? Proposed: deactivate entities with `active`; hard-remove assignment/permission links only when explicitly allowed. Define dependent-reference handling, inactive visibility, reactivation and repeated DELETE results. Do not assume this policy is accepted because `active` exists.
3. **Identity and permissions:** choose trusted identity source, household membership checks and role administration permissions. If authentication is deferred, explicitly approve an isolated local-only development identity mode; no unprotected public deployment. Role entities alone do not implement authorization.
4. **Database/baseline:** confirm MySQL version, empty local database versus an existing persistent schema, and Envers naming/retention. Proposed: disposable MySQL for generation and tests; reviewed XML Liquibase changesets; applied changesets immutable.
5. **Toolchain/ownership:** owner selected the flat `common`/`kitchen`/`wardrobe` reactor and moved the existing mappings into `common` on 2026-11-30. Java 21 versus 25 and the ORM-backed repository/DAO approach remain unresolved. This source relocation does not approve a database baseline, CRUD behavior, or a production deployment split.
6. **Contract defaults:** approve route/versioning, PUT versus PATCH (proposed PUT), list defaults, error envelope, username case/normalization, validation lengths and assignment immutability before implementing affected operations.

## Verification and completion
Unit tests cover service rules; HTTP tests cover DTO/status/contract behavior; real-MySQL integration tests cover constraints, repository scoping, transactions, Envers and migration lifecycle. Independent QA adds negative, relationship, regression and recovery scenarios. Advisor independently reviews the complete proposed PR and exact candidate; neither role's work is claimed by the implementation assistant.

- [ ] Owner accepts scope and resolves blocking decisions.
- [ ] All acceptance results link exact-candidate/commit evidence through the plan.
- [ ] Independent QA and Advisor outcomes recorded; migration recovery demonstrated.
- [ ] Contracts, architecture/codebase navigation and local-development instructions describe the delivered behavior.
