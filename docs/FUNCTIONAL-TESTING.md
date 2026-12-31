# Functional testing and automation

Enterprise QA builds on the application's knowledge of actual rules, flows, services, roles, state and existing tests. The focus is to find product defects and maintain useful regression suites without repeatedly asking the user for known details.

```mermaid
flowchart LR
  R[Requirements and acceptance] --> D[Functional test design]
  D --> M[Manual and API execution]
  D --> F[Existing framework inventory]
  M --> A[Approved flow automation]
  F --> A
  A --> N[Native test results]
  M --> K[Shared evidence-linked knowledge]
  N --> K
  K --> C[Coverage and risk-based regression]
  C --> D
  N --> X[Defect triage and retest]
```

## Choose the specialist

- [Functional architecture](../skills/qa-functional-architecture/README.md): requirements, state/permission model, API and cross-layer coverage.
- [Test design](../skills/qa-test-design/README.md): risk, equivalence classes, boundaries, decision tables, negative cases, data setup and traceability.
- [Recording](../skills/qa-recording/README.md) and [Playwright](../skills/qa-playwright/README.md): dedicated browser capture, actual UI/API behavior, screenshots and assertions.
- [Framework analysis](../skills/qa-framework/README.md) and [automation](../skills/qa-automation/README.md): existing BDD/step definitions, fixtures, page/component objects, API clients, reusable test data, maintainable locators, explicit assertions and parallel isolation.
- [Test execution](../skills/qa-test-execution/README.md): selected manual UI/API or native unit/component/contract/integration/E2E runs with actual attempts and evidence.
- [Analysis](../skills/qa-analysis/README.md), [RCA](../skills/qa-rca/README.md) and [reporting](../skills/qa-reporting/README.md): differentiate product, test implementation, data and environment failures; preserve baseline and retest.

Use existing framework and approved tools; do not require Playwright or a second framework just because the toolkit describes those techniques. Official Playwright agent initialization is still the supported setup integration where compatible. Native tests can be executed without a manual flow index; manual-to-automation retains its two-case gate. No test result is fabricated.

## Example prompts

> Use qa-functional-architecture and qa-test-design to inspect checkout requirements and existing cases. Identify uncovered rules, negative paths and permission/data risks. Reuse confirmed knowledge; keep unresolved expectations pending.

> Use qa-framework and qa-automation to inspect current tests, reuse page objects/API clients and fixtures, propose missing regression coverage, and implement only the approved selected change. Keep failed assertions and actual run reports.

> Based on the changed pricing service, use the scoped coverage preview and existing runner IDs. Identify affected rules and recommend unit/API/UI regression tests. Do not execute outside the approved test scope.

## Deterministic evidence and regression preview

Run the following offline demonstration from the toolkit root, with a new directory outside the repo:

```sh
python3 examples/functional_coverage_smoke.py --output-dir ../eq-functional-demo
```

The demo runs the actual synthetic Python pricing fixture twice, builds scoped acceptance, test and native ID relationships, and creates separate coverage JSON files. The previous revision fails quantity calculation but passes empty-cart price; the changed revision passes both. An unresolved tax requirement is explicitly untested in both, and manual execution remains zero. Both cases are selected when pricing is the changed component. See [recorded demonstration](functional-coverage-demo-evidence.json).

For your application, form the sourced graph proposals as described in [functional contract](../contracts/FUNCTIONAL-QUALITY.md). Preview/apply via [application knowledge](APPLICATION-KNOWLEDGE.md). Select the exact application, revision and recorded run paths; use the returned selected-case coverage and impacted case IDs as an analytical starting point. This is not automated test generation, a framework runner, proof of full coverage, or an LLM behavior certification. Preserve native reports and inspect target authorization before any execution.

## What to report

Separate confirmed acceptance from observation, designed/mapped cases from executed cases, and manual results from automation results. State the known requirement denominator, unlinked and pending requirements, blocked/skipped/failed attempts, actual runner identity and environment/revision. A passing case does not make every scenario or the entire application green. Use scoped target evidence rather than screenshots of reported numbers alone.

## Real browser and API automation workflow

See the [native functional lab](NATIVE-FUNCTIONAL-LAB.md) for actual Playwright API and Chromium UI tests, native report normalization, evidence-linked requirement coverage and before/after screenshots. Reuse this importer and the existing framework rather than hand-writing result JSON from a reported total.

For existing CI or non-Playwright runners, see [JUnit XML integration](JUNIT-INTEGRATION.md). The actual cross-runner fixture verifies one business rule at unit, API and UI layers without inflating the requirement count.

For committed source changes, use [Git regression preview](GIT-REGRESSION.md) to resolve exact changed paths to scoped baseline components, impacted requirements and cross-layer cases. Review unknown changes broadly; source mapping is not proof of complete coverage.
