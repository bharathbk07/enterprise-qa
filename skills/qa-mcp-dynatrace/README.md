# qa-mcp-dynatrace

Discover Dynatrace MCP tools and retrieve bounded DQL, entity, problem, metric and trace evidence for engineering investigations.

- **Agent role:** `qa-mcp-dynatrace`
- **Domain:** Observability

## When to use it

**Inputs to inspect:** Environment, entities/trace IDs, time and DQL limits.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-dynatrace. Trace checkout latency from the selected test-run tag to downstream spans and report the evidence.

## How it works

Verify scope and available DQL/API schema; query bounded entry spans then related traces; include units and sampling.

## Expected output and handoff

- **Deliverable:** Observed span/metric/log evidence with resolution, sampling and limits
- **Return to:** qa-telemetry-correlation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Service, dependency and signal nodes linked to trace evidence. Causal suggestions stay hypotheses pending verification.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Causal AI suggestions remain hypotheses; no active diagnostics by default.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONNECTOR.md](references/CONNECTOR.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
