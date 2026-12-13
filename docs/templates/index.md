# Templates

Keep the vision stable. Follow the [planning order](../agent-workflows/planning.md#planning-order) for each change. Update the existing record or copy the relevant template, replace its prompts and remove unused sections. Check [record numbering](../agent-workflows/planning.md#record-names) before creating a file.

| Template | Question it answers | Destination under `docs/` |
| --- | --- | --- |
| [Vision](vision-template.md) | Whose daily life improves, and how? | [VISION.md](../VISION.md) |
| [Roadmap](roadmap-template.md) | What outcome comes first and what can wait? | [ROADMAP.md](../ROADMAP.md) |
| [Design or ADR](adr-template.md) | How could this work and why choose this approach? | [design-docs/](../design-docs/index.md) |
| [Spec](spec-template.md) | What behavior can someone verify independently? | [specs/](../specs/index.md) |
| [Execution plan](milestone-plan-template.md) | How do we deliver, verify and recover one milestone? | [exec-plans/active/](../exec-plans/active/index.md)`<id>-<milestone>/plan.md` |

- **Vision and roadmap** — After copying, change `../ROADMAP.md` to `ROADMAP.md` and `../VISION.md` to `VISION.md`. Keep the roadmap within two prose lines and five bullets. Link each outcome to its design once available.
- **Design or ADR** — Use the full template to explore a design. For an architecture decision record (ADR), keep the context, decision and consequences. A proposal can become the decision record in place.
- **Spec** — Start a draft with just the title, status, design link and description. Expand it with the owner before planning delivery.
- **Execution plan** — Update progress in the PR table. Keep verification and delivery evidence in [PR records](pr-review-template.md) alongside the plan. Record unrelated bugs and debt individually using the [finding template](finding-template.md).

The [workflows](../agent-workflows/index.md) define responsibilities and required checks. See the [research notes](../references/planning-and-delivery.md) for the practices behind these templates.
