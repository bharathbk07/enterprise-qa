# qa-resilience

Assess service and infrastructure resilience, failure handling and recoverability using measurable reliability objectives and scoped test plans.

- **Agent role:** `qa-resilience`
- **Domain:** Security, accessibility, resilience and data quality

## When to use it

**Inputs to inspect:** Dependency risks, environment and recovery objectives.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-resilience. Design a safe checkout dependency timeout recovery experiment; do not inject faults.

## How it works

Inspect dependency risks and recovery objectives; propose bounded experiment, stop conditions and measured recovery criteria.

## Expected output and handoff

- **Deliverable:** Bounded failure hypothesis, safe experiment plan and recovery evidence
- **Return to:** qa-performance-engineering
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Dependency, requirement, hypothesis and decision nodes. Only actual authorized recovery evidence becomes a test-run claim.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

No unapproved chaos injection; separate proposed and actually measured recovery.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RESILIENCE.md](references/RESILIENCE.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
