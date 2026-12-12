# Engineering practices

Apply these conventions to Java application code and tests. Choose the simplest design that meets the accepted requirements.

## Java and SQL

- Follow [Google Java Style](https://google.github.io/styleguide/javaguide.html). Use UTF-8, two-space block indentation, explicit imports, braces and the 100-column limit with its documented exceptions. Check type layout and Javadoc.
- Use `UpperCamelCase` types, `lowerCamelCase` methods, fields and variables, lowercase packages and `UPPER_SNAKE_CASE` constants. Map singular entities to plural `snake_case` tables, e.g. `User.createdAt` to `users.created_at`.
- Run [google-java-format](../references/0001-google-engineering-guides.md) in Google mode when available. Include the version, command, result and manual checks or limitations in PR evidence. Document owner-approved exceptions. Keep unrelated formatting separate and pin the formatter before CI adoption.

## Application code

- **Boundaries.** Keep business rules independent of HTTP, persistence and provider clients. Pass required dependencies through [constructors](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html). Prefer immutable values and keep request state out of shared services.
- **Failures.** Catch specific exceptions where you can recover or translate them. Preserve causes. Propagate `InterruptedException` or restore the interrupt flag when translating it. Use [try-with-resources](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html) for resources you own.
- **Data.** Bind query parameters. Wrap related writes in a short [transaction](https://docs.oracle.com/javase/tutorial/jdbc/basics/transactions.html). Keep network calls outside it. Back invariants with constraints and test concurrent updates.
- **Retries.** Set connection and request timeouts. [Retry](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) transient failures at one layer with bounded backoff and jitter. For writes, make retries safe with a stable operation ID and atomic duplicate detection. Test a timeout after a successful write.
- **Compatibility.** Add a [versioned migration](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) for schema changes. Leave applied migrations intact. [Expand, migrate, then remove](https://martinfowler.com/bliki/ParallelChange.html) obsolete fields after old callers retire. Verify upgrade and recovery with existing data.
- **Configuration.** Validate required settings at startup. Load [secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) at runtime. Keep credentials out of source, fixtures and errors.
- **Observability.** Use [structured logs](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) with operation, correlation ID and outcome. Measure latency, failures and retries. Exclude tokens, audio, transcripts and personal data.
- **AI output.** [Validate](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/) model responses against a typed schema, allowed actions, permissions and current state. Reject invalid output. Ask for clarification before an ambiguous change. Test that both paths preserve existing state.

## Preparing a PR

Follow [red–green–refactor](development.md). Test observable behavior. Inject a [Clock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html) for time-dependent rules. Exercise database behavior against the target engine.

Keep one coherent change with its tests and documentation within the [path budget](planning.md#split-the-work). Explain the problem, resulting behavior, rationale and verification.

## Reviewing a PR

Apply [Google’s review guidance](../references/0002-google-code-review-guidelines.md) and [Kivi’s review criteria](review.md#review-criteria). Check the design, callers, failure paths and whether tests would catch a regression. Explain required fixes with a trigger and consequence. Mark preferences as optional.
