# qa-jmeter

Inspect, create or update JMeter JMX plans, prepare approved CLI load runs and assess JTL/dashboard evidence without migrating existing tools.

- **Agent role:** `qa-jmeter`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Actual GUI/standalone mode, plan or selected JTL, scoped tool schema.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-jmeter. Inspect my saved checkout JMX and JTL, verify transaction hierarchy and calculate business TPS versus HTTP RPS; do not run it.

## How it works

Check native MCP mode/schema or inspect saved XML; review assertions, correlation and CSV ownership; analyze selected JTL; use native MCP for approved changes.

## Expected output and handoff

- **Deliverable:** Plan validation, workload preview, revision-bound draft or separate TPS/RPS/SLA evidence
- **Return to:** qa-performance or qa-analysis
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Journey, test-case, endpoint, test-run and metric nodes with JMX/JTL provenance; reading disk does not prove GUI attachment.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Use established native MCP or local read batch; inspect disk without implying GUI open. Native mutations/run stay approved.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [INTERACTION.md](references/INTERACTION.md)
- [JMETER-MCP.md](references/JMETER-MCP.md)
- [JMETER.md](references/JMETER.md)
- [RECORDS.md](references/RECORDS.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
