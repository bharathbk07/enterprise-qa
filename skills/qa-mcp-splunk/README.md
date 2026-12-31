# qa-mcp-splunk

Discover approved Splunk MCP capabilities and retrieve bounded environment-scoped log/search evidence for performance or RCA.

- **Agent role:** `qa-mcp-splunk`
- **Domain:** Observability

## When to use it

**Inputs to inspect:** Verified index/source, window, scoped query/tool and fields.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-splunk. Inspect the approved checkout index and time window for failed trace IDs; produce bounded redacted SPL evidence.

## How it works

Verify index, window and permissions; discover query tools; report bounded matches, omitted fields and completeness.

## Expected output and handoff

- **Deliverable:** Bounded SPL evidence, source reference, completeness
- **Return to:** qa-telemetry-correlation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Signal and artifact nodes with query provenance and time scope; no matches are not proof of health.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Do not broaden production query or infer zero matches means healthy.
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
