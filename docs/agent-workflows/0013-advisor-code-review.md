---
created_at: "2026-11-16T18:16:01+05:30"
created_by: "Codex / Advisor-and-Java-style session"
updated_at: "2026-11-16T18:16:01+05:30"
updated_by: "Codex / Advisor-and-Java-style session"
---

# Advisor code review

Owner: independent Advisor. Required for the whole proposed PR before commit, not after each file edit. The [Google reviewer guide](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [review standard](https://google.github.io/eng-practices/review/reviewer/standard.html) inform this policy. The agent-specific controls below are Kivi's adaptation, not claims about Google's internal agent policy. Source review date: 2026-11-16.

## Review procedure
Read root instructions, architecture, applicable spec/milestone or explicit bounded owner authorization, and the exact candidate/base identity. Review all assigned authored changes (including agent-written application code), relevant surrounding files, callers, contracts and tests. Scope can extend beyond edited files. For reproducibly generated files, inspect generator/source and representative output with rationale; do not treat agent-written application code as exempt generated output. Declare partial coverage and obtain complementary qualified review before whole-change approval.

## Engineering checklist
- [ ] Design: boundaries and interactions fit current requirements and accepted decisions.
- [ ] Correctness: success, failure and edge cases match acceptance; no unintended behavior.
- [ ] Concurrency: races, locking, ordering and lifecycle hazards considered where relevant.
- [ ] Simplicity: no speculative framework, unused capability or unnecessary abstraction.
- [ ] Tests: assertions use meaningful independent expectations and detect regressions; failures are not hidden by mocks or weakened assertions.
- [ ] Naming/readability: intent and interfaces are understandable to a future maintainer.
- [ ] Comments/Javadoc: explain purpose, constraints and non-obvious rationale; stale statements removed.
- [ ] Style/consistency: applicable published rules followed; Java uses [mandatory Google Style](0014-google-java-style.md).
- [ ] Documentation: usage, build, operation and contract guidance reflect changes.
- [ ] System impact: callers, compatibility, data integrity, dependencies and operational effects reviewed; applicable recovery/migration checks covered.

For each item record evidence, findings or a reasoned N/A. A tick without supporting assessment is not review evidence.

## Additional agent-specific checks
- Verify that implemented intent follows the spec rather than merely matching the implementing agent's explanation. Never invent a missing requirement.
- Inspect dependency/import/API names against actual project artifacts or primary documentation; flag guessed or incompatible APIs.
- Inspect the tests as critically as implementation. Compare expectations with acceptance and independent QA, not only a second paraphrase of generated code.
- Verify claimed command results, actual scope, environment and candidate/commit identity. Static inspection cannot establish runtime success. Refresh relevant review/checks after candidate edits.
- Assess input/trust boundaries, authorization, sensitive data handling, idempotency and external effects when implicated by the diff. Detailed security findings stay only in ignored docs/security/ under the findings policy.
- If the changed product implements model/tool execution, also assess prompt-injection exposure, tool permissions, approval boundaries and evaluation coverage. N/A for ordinary code without such a path; do not add agent-product requirements speculatively.

## Comments and outcomes
Each actionable comment identifies severity, path/location, evidence/trigger, consequence and required resolution. Label discretionary suggestions or nits nonblocking. Facts, project policy and engineering consequences justify blockers; personal taste does not. Do not invent findings to fill a quota.

Outcome is APPROVE, REQUEST_CHANGES, or BLOCKED. Record scope, candidate identity, checks actually executed, missing verification, findings/dispositions and residual limitations. Say 'static review passed; runtime verification blocked' when appropriate; never convert that into whole-change approval while mandatory verification is missing.

Favor an appropriate improvement over endless polishing, while preserving correctness and mandatory gates. Accept equally sound design choices without demanding the reviewer's favorite. Follow [two-attempt escalation](0003-engineering-and-escalation.md): unresolved disagreements block dependent work and go to the owner after two attempts; no unlimited review loop. See [PR workflow](0004-pr-review-and-commit.md) and [revision-bound evidence](0011-revision-bound-evidence.md).
