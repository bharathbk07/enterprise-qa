---
name: qa-analysis
description: "Analyze functional and performance test evidence and score likely failure causes independently from severity."
license: MIT
---

# qa-analysis

Read `references/CONTRACT.md`. Inventory supplied/workspace reports, runner formats (e.g. JUnit/Allure/Playwright/Cucumber), logs and performance results. Normalize without modifying originals. Link application/flow/case versions, environments and attempts; do not merge mismatched runs into misleading totals. Compare expected assertions and approved thresholds with actual values. Missing threshold is unknown, not pass.
For each failure score each cause independently 0–100: test-data, application-api-bug, automation-code, ui-locator-change, environment. Include evidence, contrary evidence and next validation action; scores are judgment-based support/confidence estimates, not measured probabilities and need not total 100. Use null/unknown when evidence is insufficient. Distinguish application UI bugs from locator drift. Severity and confidence are separate. Preserve failed→passed retry as potential flakiness. Produce `reports/analysis-RUN-ID.json` with coverage denominators, passed/failed/blocked/not-executed, exclusions, limitations, defects, performance assessment and prioritized findings. Hand to qa-reporting.

For formal root cause confirmation hand off to qa-rca. Do not average percentiles; do not use independent 0–100 estimates as causal proof. Missing data/thresholds or incomparable baselines remain unknown/inconclusive.

When analyzing pasted/exported monitoring or load results read `references/EVIDENCE.md`. Preserve the user-supplied channel, query/window, counts, omissions and units; missing telemetry is not a pass. JMeter-specific JTL interpretation belongs to qa-jmeter.

For native framework results read `references/NATIVE-EXECUTION.md`: analyze native-runs/ separately from manual runs/, retain actual CLI/report provenance and first attempts, and link requirements/components without inventing flow IDs or manual eligibility.

Reject contradictory run/attempt summaries rather than trust a green exit code. Preserve all failure evidence, first attempt, retry history, sample denominators and missing observations. Compare baselines only at matching workload/revision/environment or label confounders.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

When an existing Playwright Test runner provides native JSON, prefer the bounded native_report_import.py preview over manually reconstructing test statuses. Keep the raw report and exact scope, preserve retries and expected failures, and map actual project/spec IDs into functional coverage. Never invent success or rerun solely to import.

For existing JUnit XML results, use the native report import preview with explicit suite scope, independent expected count and inspected retry policy. Final-only ordinary passes are blocked when history is unknown; do not invent complete first-attempt evidence. Keep the existing framework and review the receipt before linking results to application coverage.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Report actual developer test outcomes, distinguish unconfirmed business expectations, and avoid converting health-probe measurements into capacity or SLA claims.
