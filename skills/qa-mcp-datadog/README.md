# qa-mcp-datadog

Investigate Datadog APM, logs and metrics through the observability MCP server or scoped official API/export fallbacks.

- **Agent role:** `qa-mcp-datadog`
- **Domain:** Observability

## When to use it

**Inputs to inspect:** Site/service/environment tags, time window, selected tool.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-datadog. Compare checkout APM p95 and errors for two approved windows with identical service/environment tags.

## How it works

Verify tenant site and metric aggregation; bound the queries; compare matching tags/windows and disclose sampling.

## Expected output and handoff

- **Deliverable:** Redacted APM/log/metric evidence and sampling completeness
- **Return to:** qa-telemetry-correlation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Service, metric and signal claims with query provenance, units and denominators. No monitor modifications.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Verify site and metric aggregation; no monitor/downtime/workflow mutation by default.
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
