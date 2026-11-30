---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-22T20:46:28+05:30"
updated_by: "Pi coding assistant / spec-planning session"
---

# PR-05 — Roles, permissions and membership-scoped role assignments

Owner: Senior Engineer. Status: planned, not implemented. Plan: [PLAN-0001](plan.md).
Scope: approved access-management operations through Resource → Service → Repository, DTOs, both API artifacts and tests. Acceptance: AC-4 and AC-5–AC-8.
Dependencies: PR-04; explicit administrative authorization policy and decision whether these are public administrative APIs or internal operations.
Budget: ≤20 paths per independently workable unit. Before work enumerate exact paths; expect to split this group into separately recorded 05a (roles), 05b (permissions), 05c (assignments) if needed. Never implement three full stacks and treat tests/docs as uncounted paths.

- [ ] Resolve API scope and administrative permission rules; record base, subunit dependencies and exact paths.
- [ ] Red/green/refactor role, permission and assignment cases including unique keys, immutable links and invalid references.
- [ ] Verify ordinary users cannot grant privileges; wrong-household member IDs cannot be used for assignments; inactive/dependent deletion rules preserve invariants.
- [ ] Synchronize/execute both API artifacts per API-affecting subunit; verify audit and transaction failure cases.
- [ ] Record final candidate digest/environment/checks and independent QA/Advisor actors/results per subunit.
- [ ] Record commit author/committer, SHA and IST time; post-commit full available suites; push/CI/merge checks if applicable.
- [ ] Close milestone only after all AC evidence, recovery rehearsal and architecture/development docs are current.

Implementation actor: unassigned. QA/Advisor: unassigned. Commit/push: not performed. No evidence or approval yet.
