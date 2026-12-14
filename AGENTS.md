# Working in Kivi

Owner instructions take priority. Follow current accepted records and preserve earlier decisions with links. Historical examples, templates and chat memory cannot authorize product work. See [current status](docs/STATUS.md) for the owner’s requested scope and next milestone.

## Startup

1. Read this file and [ARCHITECTURE.md](ARCHITECTURE.md), then [docs/index.md](docs/index.md) and relevant directory indexes.
2. Load the assigned profile, [handoff rules](docs/agent-workflows/index.md) and relevant guides. Resume from [status](docs/STATUS.md). Read the relevant planning records in the order below, latest handover and scoped guidance where applicable.
3. Check branch, HEAD, worktree, scope and available checks. Preserve unrelated edits. Product work requires an owner-defined spec and milestone.
4. Use the [codebase map](docs/codebase-map/index.md) and scoped search. Trace callers, contracts, persistence and tests. Expand review when shared behavior warrants it.

## Planning order

Start every idea or change in the [roadmap](docs/ROADMAP.md), then proceed through [design-docs](docs/design-docs/index.md) → [specs](docs/specs/index.md) → that spec’s `plans/` PR files. Follow the [planning workflow](docs/agent-workflows/planning.md#planning-order) and link each stage to its predecessor.

## Three agents

| Profile | Responsibility | Pi prompt |
| --- | --- | --- |
| [Architect](.pi/agents/architect.md) | [Plan](docs/agent-workflows/planning.md), consult and independently [review](docs/agent-workflows/review.md) Dev and QA work | `/architect` |
| [Dev](.pi/agents/dev.md) | [Implement](docs/agent-workflows/development.md), own unit tests and coordinate [delivery](docs/agent-workflows/delivery.md) | `/dev` |
| [QA](.pi/agents/qa.md) | Independently [verify](docs/agent-workflows/verification.md) acceptance, integration, regression and recovery | `/qa` |

Use separate sessions. The planning Architect can return for final review. Consult Architect during implementation only for uncertainty or anomalies. After two unresolved attempts, stop dependent work and ask the owner.

Start `pi` from the repository root. [Pi and Codex setup](docs/agent-workflows/index.md#pi-and-codex) and the [workflow skill](.pi/skills/kivi-workflow/SKILL.md) route to these rules. These instructions and the workflows are authoritative. Do not create Pi hooks, commands or rules. Extensions require concrete owner approval.

## Required checks

- Keep PRs within [the path budget](docs/agent-workflows/planning.md#split-the-work). Define observable outcomes, dependencies and recovery before implementation.
- Use red–green–refactor for behavior and reproduce bugs with regression tests. Follow [engineering practices](docs/agent-workflows/engineering-practices.md) for coding conventions and PR review. Update [both API artifacts](docs/agent-workflows/development.md#api-contracts) together for API changes.
- Verify the [exact candidate](docs/agent-workflows/delivery.md#candidate-identity). Require independent QA PASS, whole-PR Architect APPROVE and [readiness review](docs/agent-workflows/delivery.md#before-commit) before commit. Recheck after edits. Follow [post-commit and merge checks](docs/agent-workflows/delivery.md#after-commit). Never invent evidence or approvals.
- Record unrelated bugs and debt individually. Keep security findings and evidence only in ignored `docs/security/`. Never force-add, publish, upload or share them. Follow [findings handling](docs/agent-workflows/development.md#findings).
- Write a [short handover](docs/agent-workflows/delivery.md#session-handover) only when someone needs context to resume. Skip routine action logs.

## Files and documentation

Keep documentation under `docs/` except the four root files `AGENTS.md`, `ARCHITECTURE.md`, `CLAUDE.md` and `README.md`. Maintain documentation directory indexes. In spec directories, `spec.md` and its PR table replace duplicate indexes for the spec and `plans/`; follow the [spec layout](docs/specs/index.md#structure-and-numbering). Root and per-package source indexes are unnecessary.

Use Git for history. Skip per-file audit headers and metadata registries. [Record each decision or result once](docs/agent-workflows/planning.md#what-to-record) and link to it. Keep workflow filenames descriptive and unnumbered. Follow [record numbering](docs/agent-workflows/planning.md#record-names) for specs, plans and decisions.

Use dedicated `~/BackEndProjects/<project-name>` or `~/FrontEndProjects/<project-name>` folders. New project directories use lowercase kebab-case. Preserve these parent names, framework conventions and existing paths.
