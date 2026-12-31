# qa-engineering

Route performance engineering and RCA/fix requests to focused specialists and product-specific MCP roles.

- **Agent role:** `qa-engineering`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Application/environment, run/incident identity, existing telemetry.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-engineering. Investigate a slow checkout run using the existing application architecture and monitoring evidence.

## How it works

Inspect the run and known dependencies; route selected workload, telemetry and bottleneck tasks; continue bounded read analysis.

## Expected output and handoff

- **Deliverable:** Scoped engineering investigation state and focused role handoffs
- **Return to:** qa-performance-engineering or qa-rca
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Test-run, dependency, signal and hypothesis nodes; retain missing provider evidence and handoffs.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

No routing loops; continue bounded read analysis despite a missing provider.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [INTERACTION.md](references/INTERACTION.md)
- [KNOWLEDGE.md](references/KNOWLEDGE.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
