# Review

Architect reviews the complete proposed PR once ready, before commit. Review against the intended base and accepted requirements, including relevant callers beyond the diff. Verify the [candidate identity](delivery.md#candidate-identity) and [independence](index.md#handoffs). Challenge earlier planning assumptions.

## Review criteria

Return findings and supporting evidence for applicable areas to Dev. Explain material gaps. Dev records the verdict in the [PR record](../templates/0006-pr-review-template.md).

| Area | What to verify |
| --- | --- |
| Scope and design | Owner authorization, acceptance mapping, architecture, dependencies, PR size and simplest workable design |
| Correctness | Success, failure, edge cases, state transitions, races, ordering, locking and lifecycle |
| Dev tests | Reproduced defects, meaningful assertions and coverage without masking errors through mocks |
| Independent QA | Expected outcomes derived from requirements, plausible defects caught, gaps and [results](verification.md) for the same combined candidate |
| Maintainability | Names, interfaces, comments, Javadoc, [style](engineering-practices.md#java-and-sql), formatting evidence and current usage, build and operations docs |
| System impact | Callers, API compatibility, data integrity, migrations, recovery, idempotency and external effects |
| Trust boundaries | Inputs, permissions and sensitive data. For model or tool execution also check prompt injection, tool access, approvals and evaluations. Keep [restricted evidence](development.md#findings) local. |

Check dependencies, imports and APIs against actual artifacts or primary sources. Review agent-written code in full. For reproducible outputs, inspect the generator and justify representative sampling. Disclose partial coverage and obtain complementary qualified review before approval. Verify claimed checks and environment. Apply [engineering practices](engineering-practices.md#reviewing-a-pr) and the [Google review reference](../references/0002-google-code-review-guidelines.md).

## Decision

- **APPROVE** only with independent QA PASS, complete mandatory evidence and resolved blockers.
- **REQUEST_CHANGES** for actionable defects. Give severity, location, trigger, consequence and resolution. Route implementation issues to Dev and coverage gaps to QA. Mark preferences as suggestions.
- **BLOCKED** for missing independence, evidence or other prerequisites. State the limitation and next action.

Return the reviewed candidate ID, checks, findings, dispositions and remaining risks. Follow [escalation](index.md#handoffs) and [delivery gates](delivery.md#before-commit). Approval grants no permission to commit or publish.
