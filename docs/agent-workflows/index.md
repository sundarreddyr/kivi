# Agent workflows

Start with [AGENTS.md](../../AGENTS.md) and the assigned profile. Read the guide for the current task and follow its relevant links. These guides supersede the numbered workflows.

Use [engineering practices](engineering-practices.md) for coding conventions and PR review. Development and review workflows define responsibilities and handoffs.

| Task | Who | Hand off |
| --- | --- | --- |
| [Plan](planning.md) | Architect | Scope, acceptance, PR sequence and decisions for the owner |
| [Develop](development.md) | Dev | Implementation, unit tests and candidate identity |
| [Verify](verification.md) | QA | Independent results for the combined candidate |
| [Review](review.md) | Architect | Decision on both Dev and QA work |
| [Deliver](delivery.md) | Dev | Authorized Git actions, results and recovery status |

## Handoffs

Use separate sessions and one writer per file. Dev maintains the PR record. QA returns independent results and the read-only Architect returns a whole-PR decision. Dev preserves both verdicts with attribution. Anyone who authored changes or performed QA cannot approve them. Report BLOCKED if independence is unavailable. Keep [restricted findings](development.md#findings) local.

Consult Architect for uncertainty, contradictions, unexpected behavior or scope mismatch. After two unresolved attempts across sessions, stop affected work and ask the owner. Pass on the blocker and what was tried. Continue unrelated authorized work.

## Pi and Codex

Start `pi` at the repository root. After project trust, use `/reload` for changes. Shortcuts expand in the current session. They do not spawn agents or restrict permissions.

- `/architect plan <goal>` is the default. Use `/architect consult <question>` or `/architect review <candidate and evidence>` in that session.
- Use `/dev <approved PR unit>` and `/qa <scope and candidate>` in their own sessions.
- For a persistent role, run `pi --name dev --append-system-prompt .pi/agents/dev.md` with `dev`, `architect` or `qa` in both positions. In Codex, assign the same profile in separate conversations or delegations.

Keep [personal preferences](https://docs.pi.dev/latest/configuration) in `~/.pi/agent/`. Kivi's prompts, profiles and optional `/skill:kivi-workflow` work without personal extensions.

## Maintaining these guides

Dev maintains this directory with QA and Architect review. Use descriptive lowercase kebab-case filenames without numeric prefixes. Omit per-file audit headers, including on this index. [PR evidence](delivery.md) still applies.
