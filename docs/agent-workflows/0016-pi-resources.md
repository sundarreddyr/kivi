---
created_at: "2026-11-30T08:32:08+05:30"
created_by: "Codex / Pi harness alignment session"
updated_at: "2026-11-30T08:32:08+05:30"
updated_by: "Codex / Pi harness alignment session"
---

# Pi-discoverable resource mapping

Owner: Senior Engineer. This note maps the repository's authoritative human-readable workflow policy to Pi's project-discoverable entry points. It does not migrate or weaken the policy in `AGENTS.md` or `docs/agent-workflows/`.

| Need | Authoritative record | Pi resource | Expected use |
| --- | --- | --- | --- |
| Workflow routing | `AGENTS.md`, `ARCHITECTURE.md`, and workflow indexes | `.pi/skills/kivi-workflow/SKILL.md` | On-demand `/skill:kivi-workflow` routing before work. |
| Decision-complete planning | Specs, milestone plans, work logs, and planning workflow | `.pi/prompts/kivi-plan.md` | `/kivi-plan` prepares a plan without edits. |
| Independent candidate review | `0013-advisor-code-review.md` and PR workflow | `.pi/prompts/kivi-review.md` | `/kivi-review` forbids self-approval and routes an Advisor review. |

Pi 1.5.2 discovers project skills and prompt templates from `.pi/skills/` and `.pi/prompts/`; `.pi/settings.json` needs no change for these resources. Keep workflow rules in `AGENTS.md` and `docs/agent-workflows/`, not in `.pi/rules`. Do not add `.pi/hooks` or `.pi/commands`. Add `.pi/extensions` only when a concrete TypeScript automation is approved; none executes automatically through this mapping.

References: [Pi context files](https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/usage.md), [Pi skills](https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md), and [Pi 0.35 migration](https://pi.dev/changelog/releases/0.35.0).
