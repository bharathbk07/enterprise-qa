# qa-data-quality

Assess database, cache, queue and event correctness, consistency, isolation and migration risks with evidence-backed tests and remediation plans.

- **Agent role:** `qa-data-quality`
- **Domain:** Security, accessibility, resilience and data quality

## When to use it

**Inputs to inspect:** Data contracts, lineage, approved synthetic dataset and invariants.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-data-quality. Review synthetic checkout order data for required fields, uniqueness and reconciliation; preserve cleanup ownership.

## How it works

Inspect schema, invariants and data fixtures; map lineage; run only authorized bounded checks; report unknown expectations.

## Expected output and handoff

- **Deliverable:** Schema/reconciliation findings, test-data allocation and cleanup ownership
- **Return to:** qa-functional-architecture or qa-test-design
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Data-entity, business-rule, test-case and defect nodes linked to redacted schema and evidence, not raw customer rows.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

No customer table dumps or production mutation; missing expected data remains unknown.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DATA.md](references/DATA.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
