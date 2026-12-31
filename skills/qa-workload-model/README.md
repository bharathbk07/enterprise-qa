# qa-workload-model

Define realistic performance workloads, documented SLO targets and comparable baseline criteria before load execution.

- **Agent role:** `qa-workload-model`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Business transaction volume, cycle time, think time, pacing and source.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-workload-model. Estimate VUs for 10 business TPS and a five-second closed cycle; separate pacing and request rate.

## How it works

Confirm transaction count and complete cycle time; calculate closed population or open arrival rate; label assumptions and ramp effects.

## Expected output and handoff

- **Deliverable:** Calculated open/closed workload and explicit assumptions, SLO criteria
- **Return to:** qa-performance
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Requirement and metric claims documenting input source, cycle definition, estimated VUs and open questions. Example: 50 VUs for one transaction per five-second cycle, before headroom.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Differentiate TPS/RPS, minimum-cycle pacing and post-delay. Missing data can produce estimates, not exact launch.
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
