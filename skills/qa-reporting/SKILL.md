---
name: qa-reporting
description: "Produce an engineering report from evidenced QA analysis with coverage, defects, thresholds and prioritized recommendations."
license: MIT
---

# qa-reporting

Read `references/CONTRACT.md`. Read the selected analysis JSON and only its referenced evidence. Write `reports/engineering-RUN-ID.md` plus JSON index. Include application/revision/environment/run scope, coverage denominators, outcomes including blocked/not-executed, defects with reproduction and evidence, safe retry history, per-cause scores with caveats, performance percentiles/errors/throughput against approved thresholds, limitations, likely causes and prioritized recommendations with owners when known.
Separate facts from hypotheses; unknown results stay unknown. Do not assert a release is ready unless criteria and sufficient evidence establish it. Include traceability to knowledge rules/flows/cases/runs. Report proposed fixes; apply them only on request. Default output is Markdown/JSON with CSV execution/case records; other formats need a request.

Engineering/RCA reports carry suspected/probable/confirmed labels and the four-source evidence matrix. Jira/Confluence publication routes to their individual MCP specialists and requires explicit write approval.

For full-stack architecture reports read `references/ARCHITECTURE.md`. Combine only evidenced selected-domain findings, traceability, reproduced bugs versus causal hypotheses, proposed/accepted/implemented/validated solutions, tradeoffs and open risks. Separate readiness recommendations from tested outcomes or formal compliance. Link canonical architecture and engineering artifacts; do not manufacture coverage or enterprise certification.

Read `references/ARCHITECTURE-RECORDS.md` when writing or normalizing the structured quality plan and solution validation links.

Separate planned, direct-observed, synthetic, user-reported, blocked and failed results in the decision summary. Include coverage denominator, actual counts, business/SLO impact and source links. Report a missing gate or unsupported metric as inconclusive, not compliant.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For a structured multi-stage workflow, use `scripts/workflow_report.py --state STATE --application-root ROOT --output REPORT.html` to generate a visual local status report, separate test denominators and evidence fingerprints. Use native report and domain-specific SLO evidence for conclusions; an all-green stage graph is not release certification.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

When an existing Playwright Test runner provides native JSON, prefer the bounded native_report_import.py preview over manually reconstructing test statuses. Keep the raw report and exact scope, preserve retries and expected failures, and map actual project/spec IDs into functional coverage. Never invent success or rerun solely to import.

For existing JUnit XML results, use the native report import preview with explicit suite scope, independent expected count and inspected retry policy. Final-only ordinary passes are blocked when history is unknown; do not invent complete first-attempt evidence. Keep the existing framework and review the receipt before linking results to application coverage.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Separate observed, provisional, owner-confirmed and unverified criteria. Summarize go-live blockers, owners, rollback and residual risk; never declare production release authorized.
