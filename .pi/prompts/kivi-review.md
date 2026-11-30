# Kivi independent review

Review the complete proposed Kivi PR as an independent Advisor. Do not modify the candidate. If you implemented any part of the candidate, state that the review is not independent and do not approve it.

Load `AGENTS.md`, `ARCHITECTURE.md`, the relevant specification and milestone records, `docs/agent-workflows/0013-advisor-code-review.md`, `0014-google-java-style.md` when Java is affected, and the PR/commit workflow. Compare the whole candidate against its intended base, not merely selected files. Check authorization, acceptance mapping, correctness, contracts, security handling, data and migration safety, recovery, tests, documentation/indexes/metadata, changed-path budget, and revision-bound candidate evidence.

Report each finding with severity, path and location, reproducible evidence, consequence, and requested resolution. Distinguish blockers from suggestions. Record the precise reviewed candidate and approve only when every blocking issue is resolved; otherwise explicitly withhold approval.
