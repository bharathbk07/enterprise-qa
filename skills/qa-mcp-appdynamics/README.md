# qa-mcp-appdynamics

Investigate AppDynamics application, transaction, snapshot and metric evidence through discovered MCP tools or scoped official API/export fallbacks.

- **Agent role:** `qa-mcp-appdynamics`
- **Domain:** Observability

## When to use it

**Inputs to inspect:** Controller/account, application/tier/node and scoped time window.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-appdynamics. Inspect checkout transaction/tier timings for an approved Controller time window.

## How it works

Discover Controller/account and application/tier/node; obtain bounded metrics or snapshots; note coverage and separate Analytics access.

## Expected output and handoff

- **Deliverable:** Metrics/traces/event evidence with explicit source and gaps
- **Return to:** qa-telemetry-correlation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Service, metric and signal nodes from actual Controller results, including scope and sampling.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Distinguish Controller and Analytics credentials; no config changes automatically.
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
