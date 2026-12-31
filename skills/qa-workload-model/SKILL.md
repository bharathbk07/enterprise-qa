---
name: qa-workload-model
description: "Define realistic performance workloads, documented SLO targets and comparable baseline criteria before load execution."
license: MIT
---

# qa-workload-model

Read `references/CONTRACT.md` and `references/ENGINEERING.md`. Derive transaction mix from confirmed business flows and available production aggregates (read-only, redacted). Recover business volumes, arrival/concurrency patterns, session time, data cardinality and role mix from existing artifacts. If inputs remain unknown, show a labelled estimate/range and prepare the rest; ask once for missing inputs only when exact execution or a business decision is blocked. Specify open vs closed model, units, peaks, ramp/steady/warmup/cooldown, load/stress/spike/soak/scalability/regression types, dependency assumptions and generator capacity checks.
Map each SLO/threshold to documented source, transaction, metric, percentile/unit/time window, sample count and owner. Record approved baseline/environment/build/data/configuration and confounders. Do not infer transactions/sec from request/sec without a request mix model. Write a versioned workload document/JSON under engineering/workloads and acceptance criteria; unresolved targets block pass/fail conclusions, not all useful analysis. No load execution in this role.

Use structured criterion fields metric, unit, operator, value, source; calculate and state the cycle-time/arrival-rate assumptions, including ramp and pacing, instead of guessing from sample counts. Provide independent TPS and RPS when transaction size is known. Only claim measured values after a real run.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. No launch history: derive volume ranges from known channels, expected business events and forecast assumptions. Mark TPS/VUs, pacing and targets TBD if inputs are missing; no arbitrary load.
