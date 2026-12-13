# Planning, evaluation and delivery

Reviewed 13 December 2026. These sources informed Kivi’s [templates](../templates/index.md). The [planning workflow](../agent-workflows/planning.md) sets the local sequence and limits.

## Vision and roadmap

- [Amazon’s product management approach](https://aws.amazon.com/executive-insights/content/product-management-at-amazon/) starts with the customer experience. Use a household scene to show what changes for someone.
- [GitLab’s product processes](https://handbook.gitlab.com/handbook/product/product-processes/) give near-term work more detail than distant goals. Give the current outcome the most space on Kivi’s short roadmap.
- [Intercom on delivering outcomes](https://www.intercom.com/blog/product-principles-deliver-outcomes) connects product decisions with measurable results. Define success in the spec and revisit it after release.

## Design and decisions

- [Uber Engineering’s Tincup design process](https://www.uber.com/us/en/blog/building-tincup-microservice-implementation/) uses a proposal to invite feedback on purpose, architecture and dependencies. Ask reviewers about the riskiest assumption.
- [Michael Nygard’s Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) preserves a choice in context, including its costs. Keep superseded records and link their replacements.

## Specs and AI evaluation

- [GitHub Spec Kit’s feature template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) separates independently testable scenarios and edge cases. Give each case an observable result.
- [Anthropic’s guide to agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes trials, grading and actual outcomes. For “Make it two” with milk and curd pending, check both the clarification and the unchanged quantities on each trial.

## Execution and release

- [OpenAI’s harness engineering guide](https://openai.com/index/harness-engineering/) favors a short map to deeper records. Its [execution plan guidance](https://developers.openai.com/cookbook/articles/codex_exec_plans) informs the current progress, runnable checks and handover in Kivi’s plan.
- [Stripe’s online migrations](https://stripe.com/blog/online-migrations) illustrate staged changes and consistency checks. When moving data, identify how to detect divergence before switching readers.
- [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/) compares a limited rollout with a control. For a future release, choose the signal and stop condition before expanding exposure.
