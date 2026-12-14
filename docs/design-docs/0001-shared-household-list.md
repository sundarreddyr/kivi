# ADR-0001 — One shared household shopping list

Repository owner · Proposed · [Roadmap](../ROADMAP.md) · [Draft specifications](../specs/index.md)

## Context and options

One person can ask for several items at once. Several people can also ask for the same thing throughout the day. The household needs to know what’s still missing and why the list changed.

- **Keep only the current list** — Uses less storage but loses earlier requests, corrections and inputs that left the list unchanged.
- **Keep the list and its history** — Uses more storage and lets members trace each change to its source.

## Decision

Keep one shared list of outstanding needs alongside a history of every input. Link each change to its source and record corrections separately so the original request remains available.

Approval is pending. Should Kivi retain raw audio?

## Design details

### Flow

1. Record the [household](0002-modular-monolith.md), member if known, time, channel and original text or unedited voice transcript. Keep the outcome and reason for every input.
2. Store a plain name and free-text remarks for brands, varieties and preferences directly on each item. Kivi maintains no item master. “Get 1 kg of Roma tomatoes, firm ones” becomes **Tomatoes**, **1 kg**, remarks **Roma, firm**.
3. Leave missing quantities, units and needed dates unspecified. Resolve “tomorrow” from the request date in the household’s time zone. Priority defaults to normal, with high for “urgent” and low for “no hurry”.
4. Track each item as pending, partially fulfilled, completed or cancelled. “Get two packets of milk” followed by “I picked up one packet on the way home” leaves one packet on the list.
5. Show or read out the same outstanding items, with dated and urgent needs first. Keep completed and cancelled items in history.

### Boundaries

Check remarks before merging similar requests and ask when the difference matters. This step ends at review, before any cart or order.

Keep the list unchanged for both of these outcomes.

- `UNCLEAR` — Kivi couldn’t interpret the input or identify what to change. If milk and curd are pending, “Make it two” prompts “Milk or curd?” Both quantities stay unchanged until someone clarifies.
- `NO_ACTION` — Kivi understood the input but it called for no change, as with “Thanks” or a question about the list.

### Failure and recovery

If speech yields no transcript, keep the capture record and the reason. How should Kivi resume after an interruption without applying the same request twice?

## Consequences

Members can explain the current list, but free-text descriptions can make similar requests hard to distinguish. The [evaluation examples](../evals/index.md#shared-list-examples) show how to check the remaining quantity, original requests and what stays unchanged when Kivi asks for clarification.
