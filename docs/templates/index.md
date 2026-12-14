# Templates

Keep the vision stable. Follow the [planning order](../agent-workflows/planning.md#planning-order) for each change. Update the existing record or copy the relevant template, replace its prompts and remove unused sections. Check [record numbering](../agent-workflows/planning.md#record-names) before creating a file.

| Template | Question it answers | Destination under `docs/` |
| --- | --- | --- |
| [Vision](vision-template.md) | Whose daily life improves, and how? | [VISION.md](../VISION.md) |
| [Roadmap](roadmap-template.md) | What outcome comes first and what can wait? | [ROADMAP.md](../ROADMAP.md) |
| [Design or ADR](adr-template.md) | How could this work and why choose this approach? | [design-docs/](../design-docs/index.md) |
| [Spec](spec-template.md) | What behavior and delivery status can someone verify? | [`specs/<spec-id>-<name>/spec.md`](../specs/index.md#structure-and-numbering) |
| [PR plan](pr-plan-template.md) | How do we deliver, verify and recover one PR? | `specs/<spec-id>-<name>/plans/PR-<number>-<name>.md` |

- **Vision and roadmap** — After copying, change `../ROADMAP.md` to `ROADMAP.md` and `../VISION.md` to `VISION.md`. Keep the roadmap within two prose lines and five bullets. Link each outcome to its design once available.
- **Design or ADR** — Use the full template to explore a design. For an architecture decision record (ADR), keep the context, decision and consequences. A proposal can become the decision record in place.
- **Spec** — Start with the title, status, design link and description. Expand with the owner before planning delivery. Keep active/completed status and the ordered PR table here. After copying, adjust documentation links for the extra directory level (for example, `../evals/` becomes `../../evals/`).
- **PR plan** — Start numbering at `PR-01` within each spec’s `plans/` directory, then `PR-02`, etc. Use names such as `PR-01-schema.md`. One file per PR; append [review and delivery evidence](pr-review-template.md) in the same file. Update the relative template link after copying to `../../../templates/pr-review-template.md`. Record unrelated bugs and debt individually using the [finding template](finding-template.md).

The [workflows](../agent-workflows/index.md) define responsibilities and required checks. See the [research notes](../references/planning-and-delivery.md) for the practices behind these templates.
