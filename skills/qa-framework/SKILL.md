---
name: qa-framework
description: "Inspect an entire existing automation framework and document architecture, data flow and CI without changing implementation."
license: MIT
---

# qa-framework

Read `references/CONTRACT.md`. Inspect the entire relevant framework, using targeted searches and following references rather than dumping large repositories. Inventory languages/versions, structure, dependencies/lockfiles, runner, patterns (BDD/page objects/etc.), configs/environments, fixtures/hooks, feature files, step definitions, locators, assertions, data factories/files/providers, parameter substitution, examples tables, scenario outlines, data passed into features/steps, authentication, API clients, reporting, retries, tags, commands, CI pipelines, artifacts and secrets references.
Trace at least one actual scenario end-to-end: pipeline → command → configuration → feature/test → fixture/step → input source/transformation → UI/API → assertion → report. Document conventions with file/line evidence and commands in `framework-knowledge.md`; record missing/ambiguous details. Redact secret values; record variable names only. Exclude generated/vendor trees from full content reads but inventory their purpose. Do not run the whole suite merely to inspect; run checks only when relevant and authorized. CI remains read-only.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

When an existing Playwright Test runner provides native JSON, prefer the bounded native_report_import.py preview over manually reconstructing test statuses. Keep the raw report and exact scope, preserve retries and expected failures, and map actual project/spec IDs into functional coverage. Never invent success or rerun solely to import.

For existing JUnit XML results, use the native report import preview with explicit suite scope, independent expected count and inspected retry policy. Final-only ordinary passes are blocked when history is unknown; do not invent complete first-attempt evidence. Keep the existing framework and review the receipt before linking results to application coverage.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Identify existing developer tests and fixture data as discovery evidence. Do not introduce a runner or assert its green result proves product acceptance.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
