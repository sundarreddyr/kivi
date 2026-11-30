---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-22T20:46:28+05:30"
updated_by: "Pi coding assistant / spec-planning session"
---

# PR-02 — Household CRUD and shared API foundation

Owner: Senior Engineer. Status: planned, not implemented. Plan: [PLAN-0001](plan.md).
Scope: household Resource → Service → Repository; DTO validation, trusted actor/authorization boundary, shared error mapping, contract and collection, service/HTTP/persistence tests. Acceptance: household AC-2 and AC-5–AC-8.
Dependencies: PR-01; approved identity, removal and contract rules. Do not expose tenant endpoints while waiting for future role administration APIs to supply authorization.
Expected paths/budget and recovery: see [plan](plan.md); exact path list pending, maximum 20 paths including new API index and both artifacts.

- [ ] Record actual base SHA, exact paths and readiness gates before work.
- [ ] Add failing contract/service tests; implement resource, service and repository; record green/refactor evidence.
- [ ] Verify restart persistence, invalid/missing requests, pagination, permissions, deletion/deactivation, audit attribution and transaction rollback.
- [ ] Synchronize OpenAPI/Postman and execute applicable scenarios.
- [ ] Record final candidate digest/environment/checks and independent QA/Advisor actors/results.
- [ ] Record commit author/committer, SHA and IST time; post-commit full available suites; push/CI/merge checks if applicable.

Implementation actor: unassigned. QA/Advisor: unassigned. Commit/push: not performed. No evidence or approval yet.
