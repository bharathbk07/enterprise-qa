# qa-performance-engineering

Coordinate full performance engineering from SLO/workload design through monitoring, bottlenecks, tuning proposals and retesting.

- **Agent role:** `qa-performance-engineering`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** NFRs, workload/business mix, observed baseline and dependency scope.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-performance-engineering. Define a checkout latency and throughput evaluation using the existing baseline and NFRs.

## How it works

Trace NFRs to workload and monitoring; compare equivalent windows and mix; connect analysis and retest requirements.

## Expected output and handoff

- **Deliverable:** Workload-to-run-to-telemetry plan, comparison and test/retest traceability
- **Return to:** qa-workload-model, qa-performance, qa-rca
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Requirement, metric, journey, test-run and decision nodes tying workload and telemetry to acceptance.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Use verified SLOs and same-load comparisons; no unsolicited load or environment change.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RECORDS.md](references/RECORDS.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
