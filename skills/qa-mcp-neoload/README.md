# qa-mcp-neoload

Discover NeoLoad Web MCP actions and read results or execute an explicitly approved NeoLoad run profile.

- **Agent role:** `qa-mcp-neoload`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Discovered edition/workspace/scenario and selected action/profile.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-neoload. Inspect the selected NeoLoad scenario and prior result; report population mix and pacing without starting a test.

## How it works

Discover actual endpoint and nested action schema; read selected scenario/result; classify plan vs launch; report tool and result scope.

## Expected output and handoff

- **Deliverable:** Scenario or run receipt, result provenance and limits
- **Return to:** qa-performance or qa-analysis
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Journey, test-run and metric claims from verified NeoLoad results; no claim that a template is connected.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Distinguish meta-tool action discovery from execution; no launch without profile approval.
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
