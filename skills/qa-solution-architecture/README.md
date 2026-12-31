# qa-solution-architecture

Propose compatible enterprise solutions and justified redesign options with measurable quality goals, tradeoffs, delivery stages and rollback plans.

- **Agent role:** `qa-solution-architecture`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Source findings, current design and constraints.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-solution-architecture. Compare two scoped remedies for the pricing defect, keeping the present stack.

## How it works

Read findings and constraints; compare smallest compatible fix and alternatives; define measurable acceptance and rollback.

## Expected output and handoff

- **Deliverable:** Compatible options, tradeoffs and linked measurable validation
- **Return to:** qa-architect or qa-fix-proposal
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Decision, hypothesis, fix and requirement nodes linked to affected components; proposals are not applied changes.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Choose smallest effective change by default; redesign only with evidence and approval where necessary.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
