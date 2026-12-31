# qa-bottleneck-analysis

Diagnose latency, saturation, capacity and scalability bottlenecks using correlated workload and system evidence.

- **Agent role:** `qa-bottleneck-analysis`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Measured service/host/runner signals and baseline.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-bottleneck-analysis. Rank checkout latency bottlenecks using generator health, queue timing and dependency evidence.

## How it works

Align windows and load; inspect generator saturation, queues and dependencies; rank alternatives and discriminating checks.

## Expected output and handoff

- **Deliverable:** Ranked candidate bottlenecks with contrary evidence and discriminating checks
- **Return to:** qa-rca
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Signal and hypothesis nodes with supports/contradicts links; suspected bottlenecks are not confirmed causes.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Check generator saturation, queue and dependency timing before application blame.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
