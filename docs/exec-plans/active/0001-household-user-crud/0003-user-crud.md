---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-22T20:46:28+05:30"
updated_by: "Pi coding assistant / spec-planning session"
---

# PR-03 — User CRUD

Owner: Senior Engineer. Status: planned, not implemented. Plan: [PLAN-0001](plan.md).
Scope: user Resource → Service → Repository, DTOs, contract/collection and tests. Acceptance: user AC-2 and AC-5–AC-8.
Dependencies: PR-02 shared foundation; username normalization/uniqueness and account-access rules approved.
Expected paths/budget and recovery: see [plan](plan.md); exact path list pending, estimate ≤15 paths.

- [ ] Record actual base SHA and exact paths before work.
- [ ] Red/green/refactor service, HTTP and real-MySQL tests, including duplicate/racing usernames and case/collation behavior.
- [ ] Verify unauthorized reads/mutations, validation boundaries, list pagination, approved deletion/deactivation, restart persistence and audit/rollback invariants.
- [ ] Synchronize and validate both API artifacts; execute scenarios.
- [ ] Record final candidate digest/environment/checks and independent QA/Advisor actors/results.
- [ ] Record commit author/committer, SHA and IST time; post-commit full available suites; push/CI/merge checks if applicable.

Implementation actor: unassigned. QA/Advisor: unassigned. Commit/push: not performed. No evidence or approval yet.
