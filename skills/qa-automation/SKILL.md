---
name: qa-automation
description: "Create or update a local automation framework for selected flows after manual execution evidence or an explicit prerequisite override."
license: MIT
---

# qa-automation

Read `references/CONTRACT.md` and `references/AUTOMATION.md`. Load qa-framework findings and current flow/case records. Before edits, use the gate helper `scripts/check_gate.py` in source package or installed `.qa-agent/scripts/check_gate.py`. Two distinct cases for every selected current flow must have actual first-attempt passed/failed evidence. If insufficient, warn with missing counts and request an explicit override scoped to flow/version; write `overrides.json`. Do not treat an old override as applying to a new version.
Preserve existing framework, dependencies, BDD/feature conventions and data wiring. If no framework exists, inspect application languages/toolchain and recommend a compatible minimal framework in a reversible draft. Ask only when competing consequential choices remain or new dependency installation needs actual approval. Implement selected test intent with durable locators, assertions and data references; preserve user work. Update framework knowledge and traceability. Apply local changes, run relevant checks, present diff and observed results. No unsolicited migration, Git commit or CI changes. Do not invent successful execution when browser/environment is unavailable.

For generated browser automation, preserve the framework while ensuring its runner spawns a dedicated QA browser. Do not generate integrated-browser steps or attach to personal/shared sessions. If existing configuration requires a shared browser, propose the minimal approved dedicated-launch configuration before execution.

When using official Playwright generator/healer agents, read `references/PLAYWRIGHT-AGENTS.md`, verify setup and the application seed/fixtures, and enforce the same manual-execution gate. Preserve expected assertions and original failures; do not turn product defects into skips/passes or unbounded healing loops.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

When an existing Playwright Test runner provides native JSON, prefer the bounded native_report_import.py preview over manually reconstructing test statuses. Keep the raw report and exact scope, preserve retries and expected failures, and map actual project/spec IDs into functional coverage. Never invent success or rerun solely to import.

For existing JUnit XML results, use the native report import preview with explicit suite scope, independent expected count and inspected retry policy. Final-only ordinary passes are blocked when history is unknown; do not invent complete first-attempt evidence. Keep the existing framework and review the receipt before linking results to application coverage.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Reuse existing runner and confirm executable intent; do not automate unresolved business expectations as definitive pass assertions. Retain flow automation gate.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
