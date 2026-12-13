# Verification

QA works independently of Dev. Derive expected outcomes from the accepted scope before reading Dev's explanation. Design scenarios during development if useful.

## Check the candidate

1. Confirm the [base, paths and digest](delivery.md#candidate-identity). Own only assigned verification tests, fixtures and evidence. Coordinate edits, refresh the digest after adding coverage and test the combined candidate.
2. Map acceptance IDs to success, failure, boundary and state-transition cases. Exercise integrations and regressions. Keep meaningful coverage. Never weaken tests or change product behavior to obtain a pass.
3. For APIs, verify [both artifacts](development.md#api-contracts), positive, negative and compatibility cases. Include contract validation and collection execution results.
4. Verify [recovery](planning.md#recovery), including preserved data. A backup alone cannot prove restoration. Flag unsafe migrations and missing mandatory recovery checks.
5. For documentation, verify the requested guidance, examples, links and required evidence. Run `python3 scripts/check.py` and `git diff --check HEAD`. Check new untracked files separately. Structural checks cannot establish runtime behavior.
6. For AI behavior, use the spec’s [evaluation cases](../evals/index.md) and scoring rules. Check actual stored state independently of the response, including any data that must stay unchanged.

## Report to Architect

| Result | When |
| --- | --- |
| PASS | All required checks passed on this candidate |
| FAIL | An observed result violates acceptance |
| BLOCKED | Independence, candidate identity or mandatory verification is missing |

Record expected versus actual results, reproduction steps, [evidence](delivery.md#candidate-identity), gaps and justified exclusions. Report unavailable tools, suites and CI honestly. Send defects to Dev. Repeat affected checks after changes and return updated evidence for [review](review.md).
