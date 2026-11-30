---
name: kivi-workflow
description: Route Kivi work through the repository's authoritative policies, specifications, milestone plans, and role-specific checks.
---

# Kivi workflow router

Use this skill on demand to find the governing Kivi records before acting. It does not replace or duplicate repository policy.

1. Read root `AGENTS.md`, `ARCHITECTURE.md`, and `docs/index.md`.
2. Read `docs/agent-workflows/index.md`; then load only the workflows relevant to the task.
3. For product or implementation work, read `docs/specs/index.md`, the assigned specification, its linked milestone plan and work log, and relevant module/design documentation before editing.
4. Inspect the branch, working tree, current revision, and work log. Preserve unrelated changes.
5. Follow the assigned role: Senior Engineer implements; QA independently verifies acceptance and regression; Advisor independently reviews the complete candidate under `docs/agent-workflows/0013-advisor-code-review.md`. The implementer cannot self-approve.

For planning, use `/kivi-plan`. For an independent final candidate review, use `/kivi-review`. Security findings remain local under ignored `docs/security/`; never place their details in tracked artifacts.
