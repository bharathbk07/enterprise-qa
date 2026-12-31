# qa-accessibility

Assess web accessibility through scoped automated and manual checks, evidence-linked criteria and practical frontend remediation plans.

- **Agent role:** `qa-accessibility`
- **Domain:** Security, accessibility, resilience and data quality

## When to use it

**Inputs to inspect:** Selected screens/states, applicable standard and technology.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-accessibility. Review keyboard navigation and focus behavior of the approved checkout form, citing applicable criteria.

## How it works

Identify selected screens/states and standard; inspect automated evidence and scoped manual checks; report untested criteria.

## Expected output and handoff

- **Deliverable:** Criterion-linked automated/manual findings and untested criteria
- **Return to:** qa-functional-architecture or qa-fix-proposal
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Screen, requirement, test-case and defect nodes linked to criterion evidence; a scan is not full conformance.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Automated scan is not full conformance. Preserve keyboard/manual checks.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [ACCESSIBILITY.md](references/ACCESSIBILITY.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
