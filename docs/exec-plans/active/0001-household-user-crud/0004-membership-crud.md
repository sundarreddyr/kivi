---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-22T20:46:28+05:30"
updated_by: "Pi coding assistant / spec-planning session"
---

# PR-04 — Household membership CRUD

Owner: Senior Engineer. Status: planned, not implemented. Plan: [PLAN-0001](plan.md).
Scope: membership Resource → Service → Repository, DTOs, contract/collection and tests. Acceptance: AC-3 and AC-5–AC-8.
Dependencies: PR-03; approved membership management, immutable parent and active/removal policy.
Expected paths/budget and recovery: see [plan](plan.md); exact path list pending, estimate ≤16 paths.

- [ ] Record actual base SHA and exact paths before work.
- [ ] Red/green/refactor scoped read/update/remove, membership creation and list tests.
- [ ] Verify wrong-household IDs, missing/inactive references, duplicate/racing membership inserts, immutable parents and dependent role assignments.
- [ ] Check failed writes preserve domain/audit invariants; synchronize and execute API artifacts.
- [ ] Record final candidate digest/environment/checks and independent QA/Advisor actors/results.
- [ ] Record commit author/committer, SHA and IST time; post-commit full available suites; push/CI/merge checks if applicable.

Implementation actor: unassigned. QA/Advisor: unassigned. Commit/push: not performed. No evidence or approval yet.
