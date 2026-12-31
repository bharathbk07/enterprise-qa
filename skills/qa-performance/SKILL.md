---
name: qa-performance
description: "Create or update k6/JMeter performance scripts and execute only a confirmed load profile for selected application flows."
license: MIT
---

# qa-performance

Read `references/CONTRACT.md`. Preserve existing k6/JMeter/NeoLoad conventions; discover the existing runner and use it; if no runner exists, propose a compatible draft and ask only for consequential framework choice or installation. Derive workload from selected business/API flows and evidence; parameterize auth via environment/secret references, correlate dynamic tokens/IDs, avoid record-and-replay with stale values. Account for role/data variation, think time, checks and data ownership.
For script creation ask only necessary missing design inputs. Before any execution ask missing target/environment, VUs or arrival/request rate, stages/duration, request mix, warmup, thresholds (latency percentiles, error rate, throughput), resource limits, abort criteria and permitted side effects. Present and confirm complete run profile, storing approval timestamp/profile hash. Script generation is not run approval. Run only within approved limits, stop on configured abort conditions. Write scripts plus run instructions and preserve raw results; hand to qa-analysis.

Full engineering work routes to qa-performance-engineering; NeoLoad tool operations route to qa-mcp-neoload. When applying engineering run profiles also read `references/ENGINEERING.md`.

Delegate selected JMeter plan/CLI/JTL work to qa-jmeter; keep tool selection and complete run-profile approval here. For missing execution access or user-pasted results read `references/EVIDENCE.md`. Map approved thresholds/abort conditions to verified mechanisms with readiness preflight before execution; a JSON condition is not an enforced stop.

For profile-bound readiness record fields read `references/RECORDS.md`.

Build structured thresholds and abort criteria with metric, unit, operator, nonnegative value and source. Run engineering_checks.py profile and readiness; reject empty or malformed criteria and verify actual runner stop behavior before approval. Never infer enforcement from passing structural validation.

If JMeter is selected, route read inspection/workload/results and native-authorized mutations through qa-jmeter; reuse its established session. Do not force a new setup, browser recording, or additional intake for a local script review.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Do not launch load on an unknown first-release target. Plan sandbox observations, exact approved workload/abort profile and baseline measurement separately from acceptance.
