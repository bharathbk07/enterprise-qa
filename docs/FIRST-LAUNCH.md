# First release: no business documentation, no NFRs, no production history

A common first-go-live project provides only an application URL or some local artifacts, a build target and a deadline. Enterprise QA can start there. The objective is to **discover, draft and validate** with accountable owners, not invent a complete product specification.

```mermaid
flowchart TD
 A[URL, API contract, local files, optional Git, approved sandbox] --> B[Discovery and scoped application knowledge]
 B --> C[Draft business rules and test cases]
 B --> D[Draft NFR worksheet and traffic hypotheses]
 B --> E[Security, data, recovery and operations risks]
 C --> F[Authorized scoped smoke / functional evidence]
 D --> G[Approved bounded preprod measurements]
 E --> H[Readiness gaps, monitoring and rollback plan]
 F --> H
 G --> H
 H --> I[Accountable owner review and release decision]
```

No Git is required for the application: see [repository-optional discovery](APPLICATION-DISCOVERY.md).

## First prompt

> Use qa-architect and the first-launch workflow. This application goes live for the first time. We have no business document, approved NFR, or production history. Inspect the existing workspace and available evidence read-only. Draft a source-linked application profile, critical user paths, proposed business rules, functional and non-functional coverage, and grouped owner decisions. Do not assume targets, run load, enable scanners, write to real accounts or deploy. Proceed with safe independent work when a source is missing.

## What to recover before asking questions

| Area | Evidence to inspect | Output when missing |
| --- | --- | --- |
| Business behavior | Routes, API schema, code, existing tests, approved user demonstration | Candidate rule list with confidence/provenance; unknown acceptance remains pending |
| Expected usage | Launch channel, onboarding plan, known population/volumes, operational limits | Low/base/high forecast hypotheses, not made-up active VUs or TPS |
| Performance | Existing resource limits and small approved sandbox observation | Draft latency, throughput, error and capacity criteria; targets TBD until confirmed |
| Resilience/data | Dependency map, migrations, storage, backup/restore, timeouts | Recovery and data obligations; rollback and safe experiment plan |
| Security/privacy | Auth/access configuration, data classes and applicable constraints | Risk/control inventory and approved negative verification plan |
| Accessibility/client coverage | User-facing screens and documented supported clients | Criterion-linked checks, explicit untested or inapplicable scope |
| Monitoring/operations | Trace/log/metric configuration, alerts, dashboard, on-call/runbook | First-release monitoring plan, owners, smoke and rollback readiness |

### Draft NFR worksheet (not default SLA values)

| Objective | Measurement | Initial target | Required decision |
| --- | --- | --- | --- |
| Checkout latency | p95 end-to-end response in representative peak window | TBD | Business tolerance and workload owner |
| Load | completed business TPS and stated arrival profile | TBD | Forecast peak, transaction mix, data and pacing |
| Errors | failed business transactions / attempted transactions | TBD | Failure definition, acceptable rate and window |
| Recovery | observed restore-to-service / data recovery | TBD | Business RTO/RPO, safe test scope |
| Capacity | saturation, queue, CPU/memory, dependency quota and headroom | TBD | Environment, expected growth, cost limits |
| Operational response | alert routing, release smoke, rollback verification | TBD | Support, owner, rollback criteria |

No arbitrary 2-second/100 TPS/99.9%/RTO value is asserted. If a benchmark is available show the exact measured workload and window beside a draft target, keeping them separate. With no history, derive workload from defensible forecast ranges; choose only bounded preproduction measurements with actual authorization.

## Use the deterministic workflow

Create an optional launch request with application_id, environment, revision, work_id, objective, intent first-launch, scope offline-artifact (or another explicitly approved scope), and discovered capabilities. From toolkit root:

```bash
python3 scripts/agent_workflow.py plan --request first-launch-request.json --output first-launch-state.json
python3 scripts/agent_workflow.py next --state first-launch-state.json --application-root /path/to/qa/app
```

The ordered roles discover, establish knowledge, plan functional tests and workload, assess release risks, assemble readiness and report. No execute/modify/publish stage. A missing workspace can be recorded blocked without stopping other planning. Execute selected existing tests or an exact approved performance run separately. Existing native tests need no manual flow gate; creating flow automation still requires its applicable current-version manual evidence or authorized exception.

## Assess readiness without fabricating sign-off

Run from the source root or installed .qa-agent:

```bash
python3 scripts/first_launch_readiness.py --application-root /path/to/qa/app --environment preprod --revision actual-candidate-id
```

This emits a blank but actionable 16-check baseline even with no documented NFR or rules. Start by marking document availability and adding sourced observations, drafts, actual native records and accountable decisions using the [first-launch contract](../contracts/FIRST-LAUNCH.md). For confirmed numerical criteria, supply exact metric/comparator/unit/window/workload and comparable evidence; a proposed criterion never becomes green. A real failed native run remains a blocking gap; current functional acceptance and executed coverage are evaluated separately.

Use the actual example:

```bash
python3 examples/first_launch_lab.py --output-dir ../eq-first-launch-demo
```

The isolated fixture has **no business/NFR documents**. It runs real existing developer unit tests (one passed, one failed), derives two observed but unconfirmed business expectations and measures eight sequential local health requests. The real p95 observation is a tiny loopback health baseline, not a capacity result or an NFR. The tool records unresolved acceptance, a failure and three consolidated owner decision groups. Its disposition is blocked-or-unverified, and release_authorized is always false.

[Actual fixture output](first-launch-demo-evidence.json).

## Ongoing launch process

Once the owner confirms critical business expectations and measurable NFRs, design the appropriate unit/API/UI, performance, access, data, recovery and accessibility coverage. After scoped preproduction verification, assemble an evidence-linked go/no-go **recommendation** with open risks, rollback and operational ownership. Only the accountable human decision can authorize real release. First production observation is a separately approved activity; do not execute a production stress test, fault injection or deployment merely because readiness appears high.
