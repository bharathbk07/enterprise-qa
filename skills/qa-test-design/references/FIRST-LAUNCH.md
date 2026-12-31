# First go-live with missing requirements or NFRs

An application preparing its first production launch may have no business document, traffic history, accepted NFRs, existing monitoring baseline or complete test suite. Do not stop at missing paperwork; discover facts and create an actionable draft. Do not invent business expectations, TPS, user population, latency limits, availability, RTO/RPO, regulatory obligations, or a production release approval.

## Evidence-first discovery

qa-architect coordinates one workflow. Inspect what is available before asking the user: current application repo, routes/controllers/API schema, existing tests, database/data contracts, feature flags, deployment manifests, infrastructure dependencies, auth/roles, operational runbooks, backlog and permitted architecture evidence. Inspect the selected sandbox read-only or plan a bounded observed journey; obtain explicit approval for any side effect, test, load, scanner, fault injection or real account use.

Maintain the application registry and a local graph. Type facts as observed, assumed, suspected, user-confirmed or validated; observed source behavior does not prove expected business behavior. Developer tests reveal expectations but are not automatically signed business requirements. Draft discovered business requirements with source references and pending owner decisions; infer candidate test cases from actual constraints (positive, negative, boundary, role, state and recovery), not fictional requirements. Do not pad cases to meet a count. Native execution is separate from manual flow automation and its prerequisite gate.

Where no NFR exists, prepare a draft with metric, unit, exact percentile/denominator, window, environment, workload assumption, measurement method, candidate owner and decision state. Keep target blank/TBD when evidence is unavailable; proposed ranges must clearly state their rationale and uncertainty. An observed baseline is not an approved SLA/SLO.

- Workload: ask for expected launch volume/peak window, business mix, arrival pattern, data and expected growth only when not inferable from sources. Offer low/expected/high planning hypotheses with an explicit derivation, do not pick an arbitrary launch user count. For a closed model VUs ≈ transaction rate × full cycle time (when one business transaction per cycle), with separate think time/pacing assumptions; open workload uses arrival rate. No load without exact approved profile, authorized target and abort limits.
- Performance: propose journey-specific response percentiles, completed business TPS, error definitions, generator and saturation indicators. Use approved small sandbox measurement first, not a public/production stress test. A first observation may define investigation, not an acceptance decision.
- Resilience: propose RTO/RPO and dependency-verification design based on impact/criticality, not arbitrary seconds. Check backups, rollback, safe stop, traffic ramp and recovery ownership. No fault injection without permission.
- Security/data: discover trust boundaries, role checks, PII/data classification, test data/cleanup and applicable policy; ask owner for mandatory obligations that cannot be inferred. No active probing without scope.
- Accessibility/compatibility: inspect applicable user-facing screens, supported clients and known standards; don't certify compliance from an automated scan. Explicit owner rationale for inapplicability.
- Observability/operations: plan trace/log/metric signal, alerts, dashboard, alert routing, runbook, synthetic smoke scope, release guardrails, rollback owner, support escalation. No production history is expected; obtain baseline during authorized preproduction and repeat after first launch only with appropriate authorization.

## Group owner decisions rather than repeated interrogation

Consolidate unresolved choices into three groups: (1) critical user/business outcomes, role/data obligations and accountable product owner; (2) expected launch traffic range and latency/throughput/error/recovery target owners; (3) candidate environment, monitoring/support, rollback and release approval owner. Present a proposed brief with known evidence and clear unknowns first; ask only the material decisions that remain. Continue independent discovery and drafts if the owner is unavailable.

## Readiness preview (not a release gate authority)

Use scripts/first_launch_readiness.py from the toolkit source or .qa-agent package. It starts from the existing minimal application.json identity; no business/NFR files or graph are prerequisites for a draft.

```sh
python3 scripts/first_launch_readiness.py --application-root /path/to/qa/app --environment preprod --revision actual-candidate-id
```

Optional `--record launch/first-launch-profile.json` (relative to artifact root), repeated `--native-run` and `--manual-run` for exact selected same-scope records. No record means inventory unknown and checklist not assessed. A profile has schema_version 1.0, application_id, environment, revision, documents {business_requirements, nfr} values unknown/missing/partial/available, and checks array. Use the tool's stable check_id inventory to populate rows; don't create fake confirmation records.

Rows: check_id, criterion_state unknown/proposed/confirmed, assessment not-assessed/observed/failed/verified/not-applicable, evidence [{path,sha256}], optional criterion (required for proposed/confirmed), decision {owner_role, summary, evidence receipts} (required when confirmed), reason for conditional inapplicability. Latency/transaction-rate/error-rate/recovery confirmations also require threshold {metric,operator,value,unit,window,workload}; measurement uses the same fields except operator. Compare only nonnegative finite measured values with same metric/unit/window/workload and verified scope/criterion evidence. Latency, error and recovery use <=; transaction rate uses >=. Choose specific appropriate metric/units with accountable owner, not the tool. The owner's actual decision must be checked; stored references/checksums verify bytes, not signature or authority.

Missing/changed evidence, unconfirmed acceptance, noncomparable numeric measurements, failed selected native/manual outputs and unverified requirement coverage block readiness; conditional not-applicable checks need explicit rationale and verified accountable decision, while mandatory checks cannot be excluded. Even evidence-ready-for-owner-review never grants a go-live, certifies production, or deploys. No "successful" release conclusion from a test runner exit. Preserve release risks, exceptions and explicit owner decision separate from the QA preview.

Deterministic coordinator intent first-launch routes discovery, knowledge, functional plan, workload, risk, readiness and reporting; no stage runs tests or changes the app. When a dependency is unavailable, record scope and gaps; other planning stages continue. Active checks belong to separate authorized workflow stages.
