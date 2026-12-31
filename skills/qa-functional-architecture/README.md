# qa-functional-architecture

Design full-stack functional quality strategy and trace business rules, state transitions, API contracts and data invariants to tests and reproducible defects.

- **Agent role:** `qa-functional-architecture`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Actors, business rules, state transitions and API/UI contracts.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-functional-architecture. Map checkout actors, state transitions and pricing rules; identify missing acceptance criteria.

## How it works

Inspect confirmed journeys, state transitions, permissions and API contracts; identify failure paths and trace requirements to coverage.

## Expected output and handoff

- **Deliverable:** Traceable risk coverage and unresolved acceptance criteria
- **Return to:** qa-test-design
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Role, journey, business-rule, requirement and endpoint nodes; downstream case design reuses these facts.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Plan meaningful tests against confirmed behavior; security/data boundaries explicit.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
