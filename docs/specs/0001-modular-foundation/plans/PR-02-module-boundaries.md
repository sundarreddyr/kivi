# PR-02 — Module boundaries

[SPEC-0001](../spec.md) AC-3 · [Delivery status and predecessor](../spec.md#delivery)

## Scope and base

Current delivery is the [owner-authorized integrated batch](../spec.md#delivery) on original `dev` at `d62027aeaddc0e71a76a089f8a8542f19fa2a7e7`. The earlier separate [PR-01](PR-01-root-build.md) commit prerequisite is historical; the build remains a dependency within the batch. Root Maven `verify` checks the resolved reactor dependency graph and Java source access. Only `kivi.core.api` and its subpackages are published Core contracts; other `kivi.core` code is internal. Own production Java sources live in `kivi.<module>` or its subpackages. App can compose module artifacts without accessing their internals.

## Expected paths

Historical separate-unit estimate, not the current batch count: `pom.xml`, `app/src/test/java/kivi/ModuleBoundaryIT.java`, `scripts/verify_module_boundaries.py`, `README.md`, `ARCHITECTURE.md`, `docs/codebase-map/index.md`, `docs/STATUS.md`, `docs/specs/0001-modular-foundation/spec.md` and this plan — 9 paths against PR-01. Use the whole-batch candidate count in the Dev handoff; the path-limit waiver applies only to this batch. Fresh local results and pending independent gates are linked from [PR-01 readiness](PR-01-root-build.md#independent-review-and-readiness).

## Verification and recovery

Run [root checks](../spec.md#setup) and `python3 scripts/verify_module_boundaries.py` with Java 25 and Maven on `PATH`. The fixture script builds independent temporary source copies; it does not rewrite POMs or sources in the real build. Pass fixture names to rerun a subset. The preview's [PR-03 CI workflow](PR-03-ci-and-deployment.md) runs the same script after root verification and before the container build. Restore the preceding reviewed build if a legitimate dependency is blocked; do not weaken the contract to get a green build. Follow [shared recovery](../spec.md#recovery).

## Coverage and limits

Maven Dependency Plugin 3.9.0 records each project's resolved dependency tree at `prepare-package`. App's Failsafe test checks every reachable `dev.kivi` artifact, including transitive and test dependencies, against the project's allowlist. This covers the default reactor as built, not inactive profiles, plugin dependencies, or arbitrary modules added outside the declared list. Revisit the guard when changing reactor membership or coordinates. Run `clean verify` without test-skip flags; `package` alone does not enforce the guard.

The JDK compiler attributes the standard `src/main/java` and `src/test/java` sources using Maven Dependency Plugin's recorded compile and test dependency classpaths, respectively, plus the module's applicable compiled outputs. The guard checks the declaring package of resolved source references and the type or package qualifier of static and wildcard imports, even if unused. Thus a type named `kivi.core.api` declared in `kivi.core` is internal, while a local field chain is not a module path. Java attribution errors fail verification rather than silently skipping unresolved types. Source package ownership remains `kivi.<module>` or a subpackage, with `kivi` allowed for App tests.

The guard models the current classpath-based build. It does not re-run annotation processors, walk generated source trees, audit bytecode, or inspect reflective names, runtime wiring, resources or types exposed only indirectly through published signatures. Align attribution with Maven before changing compiler flags, adding module-path builds or relying on compiler/processor transformations that change attribution. This is not a runtime security boundary.

## Preview Dev verification

- Before the guard, isolated Kitchen → Wardrobe and fully qualified Kitchen → Core internal fixtures built successfully, demonstrating the missing enforcement.
- The first guard passed the initial fixtures but missed the Core `api` type lookalike. On incoming tree `deb1036be2ab239f73b6a85f520ad32f5fc6604a`, the owner relayed QA verification of AC-1/AC-2, QA failure of AC-3 and Architect `REQUEST_CHANGES`. Those results apply only to that tree.
- **Red:** Both new fixtures failed their expectations on the prior guard. Kitchen's static import of `kivi.core.api.marker` compiled and `verify` incorrectly succeeded. The legal local `kivi.core.internal.value` chain compiled but `verify` wrongly rejected it as a cross-module reference.
- **Green (Dev, Java 25, Maven 3.10.1):** Fresh root `clean verify` passed the seven-project reactor, both packaged startup tests (including only App runnable, root 404 and graceful shutdown), and both boundary tests. The eight isolated fixtures passed their expectations: real API imports/references in the published package and a subpackage plus the local chain passed; the lookalike static import, ordinary/qualified/static/wildcard internal references and forbidden Maven edge were rejected with Kitchen and the offending reference or edge. In a separate scratch check, omitting Core only from Kitchen's attribution classpath failed the guard with an unresolved-source diagnostic after Maven compilation succeeded. No fixture source was added to the real reactor.
- Reused a local Maven cache copy offline; the fixture suite took about 31 seconds locally. CI YAML parsed with the fixture step before Docker; cold-run timing and real CI remain unverified. `google-java-format` was unavailable; checked Java line lengths and whitespace locally. AC-4 real Docker remains blocked; AC-5 remains pending remote verification. No fresh independent QA or Architect verdicts.
