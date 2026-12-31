# qa-performance

Create or update k6/JMeter performance scripts and execute only a confirmed load profile for selected application flows.

- **Agent role:** `qa-performance`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Existing load runner, approved target/profile and preflight evidence.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-performance. Prepare a checkout load plan from the approved workload; show preflight and stop criteria without launching.

## How it works

Choose the existing runner; check authorized scope, data, environment, load and monitoring; preview; execute only after exact profile approval.

## Expected output and handoff

- **Deliverable:** Plan/preview, execution receipt, JTL or equivalent, stop and error outcomes
- **Return to:** qa-analysis and qa-telemetry-correlation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Requirement, test-run, metric and artifact nodes for actual run settings and outputs; a planned run is not executed.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Separate plan preparation from load launch. Never infer a test passed from exit code.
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
