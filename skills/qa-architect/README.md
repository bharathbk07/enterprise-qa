# qa-architect

Coordinate full-stack functional and nonfunctional quality architecture, testing, defect investigation, RCA and evidence-backed enterprise solutions.

- **Agent role:** `qa-architect`
- **Domain:** Coordination and application knowledge

## When to use it

**Inputs to inspect:** Current objective, scope, available URL/API/source/recording evidence and any existing requirements; Git and formal requirements optional.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-architect. Assess a first-launch application from an approved URL, selected local evidence or API contract; Git and requirements may be missing.

## How it works

Inspect existing architecture and scope; select relevant specialists; map acceptance requirements and risk; compare compatible improvements.

## Expected output and handoff

- **Deliverable:** Scoped quality plan with preserved risks, acceptance and domains
- **Return to:** qa-orchestrate or relevant specialist
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Application, requirement, service, dependency and decision nodes; unknown architecture remains unknown.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Select only relevant domains; no scanner/load or redesign merely because full-stack was requested.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE-RECORDS.md](references/ARCHITECTURE-RECORDS.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [KNOWLEDGE.md](references/KNOWLEDGE.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
