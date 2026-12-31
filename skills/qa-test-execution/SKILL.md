---
name: qa-test-execution
description: "Execute selected manual UI/API cases or existing native unit, component, contract, integration and end-to-end tests with truthful evidence and separate provenance."
license: MIT
---

# qa-test-execution

Read `references/CONTRACT.md`. Select the mode from the requested work before looking for flow records. Never require a recording or manual flow index to execute an existing native test. Inspect the actual runner, selection, hooks/fixtures, target and effects before execution; use qa-framework findings when available. Missing tooling is a concrete blocker/setup task, not permission to install or migrate a framework.

For manual-flow mode read `references/FLOWS.md`. Parse comma-separated flow names/numbers/IDs against the application index, resolving all selections first. Execute only selected current-version cases. Confirm missing environment/data/roles/locale/device settings. UI work goes through qa-playwright; read `references/BROWSER.md` before browser execution. Direct API cases may use their client without a browser. Ask for human judgment/MFA only when necessary. Track owned synthetic data and sandbox effects.

Write manual runs/RUN-ID.json, CSV and Markdown with case/flow versions, expected/actual, environment, timestamps, evidence and attempts. Preserve first failure and at most one safe retry; inconsistent outcomes are potentially flaky. Read `references/AUTOMATION.md` when reporting manual gate eligibility: only distinct current-version first-attempt manual passed/failed cases with evidence qualify. Cleanup only run-created data and retain evidence until requested deletion.

For native-runner mode read `references/NATIVE-EXECUTION.md`. Accept selected existing tests/paths/tags and layer directly; run the workspace's inspected CLI command in its working directory. Record actual exit code, source reports, runner test IDs, first outcomes/attempts, selection, environment/revision and limitations under native-runs/. Do not call an empty collection, skipped/blocked tests or zero exit alone a pass. UI-based native tests retain dedicated-browser ownership. Native results have automated-* kinds, do not enter manual runs/ and never satisfy the two-case manual prerequisite. Hand native results to qa-analysis and requirement results to the calling architect.

After actual execution normalize attempts and validate native records with native_run_checks.py; every recorded failure remains visible, even after an initial pass. An empty collection can have exit zero but is not a passed run. A partial blocked run retains real exit and explicit reason.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For coordinated existing native tests, attach exactly one validated native-run JSON as an output with `kind: native-run` and source logs; the coordinator refuses a green stage with failed native evidence. Preserve baseline and retest in distinct immutable revision/work records.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

When an existing Playwright Test runner provides native JSON, prefer the bounded native_report_import.py preview over manually reconstructing test statuses. Keep the raw report and exact scope, preserve retries and expected failures, and map actual project/spec IDs into functional coverage. Never invent success or rerun solely to import.

For existing JUnit XML results, use the native report import preview with explicit suite scope, independent expected count and inspected retry policy. Final-only ordinary passes are blocked when history is unknown; do not invent complete first-attempt evidence. Keep the existing framework and review the receipt before linking results to application coverage.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. First-release smoke results are observed checks, not accepted business outcomes until rules are confirmed. Run only the authorized exact candidate scope.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
