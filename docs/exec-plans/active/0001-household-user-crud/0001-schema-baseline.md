---
created_at: "2026-11-22T20:46:28+05:30"
created_by: "Pi coding assistant / spec-planning session"
updated_at: "2026-11-22T20:46:28+05:30"
updated_by: "Pi coding assistant / spec-planning session"
---

# PR-01 — Liquibase schema baseline

Owner: Senior Engineer. Status: planned, not implemented. Plan: [PLAN-0001](plan.md).
Scope: migration integration, reviewed generation procedure, baseline for existing mappings including Envers, and real-MySQL lifecycle tests. Acceptance: AC-1, AC-8 and audit-schema portion of AC-6.
Dependencies: approved spec decisions, prerequisite reviewed entity base, working toolchain/database.
Expected paths/budget and recovery: see [plan](plan.md); exact path list pending, maximum estimate 16 paths.

- [ ] Record actual base SHA and exact included/excluded paths before work.
- [ ] Reproduce failing migration/validation test, then implement and record green.
- [ ] Inspect generated DDL; prove no-op repeat application, mapping parity and audit writes.
- [ ] Rehearse disposable migration-failure recovery; no persistent data destruction.
- [ ] Record final candidate digest, environment and checks; refresh after changes.
- [ ] Record independent QA actor/result and Advisor actor/result against final candidate.
- [ ] Record commit author/committer, SHA and IST time; post-commit full available suites; push/CI/merge checks if applicable.

Implementation actor: unassigned. QA/Advisor: unassigned. Commit/push: not performed. No evidence or approval yet.
