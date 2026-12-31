# qa-test-design

Create evidence-linked, risk-based versioned manual UI/API test scenarios for selected business flows and schema constraints.

- **Agent role:** `qa-test-design`
- **Domain:** Functional testing

## When to use it

**Inputs to inspect:** Confirmed rules, available journeys, reviewed API contract or other evidence, and safe test data.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-test-design. Design meaningful checkout cases from a reviewed API contract and any available business rules. Include missing fields and boundaries; keep actual response expectations unconfirmed.

## How it works

Select current scope; derive documented constraint recipes and verified evidence pointers, review a valid baseline and expected runtime behavior; map only confirmed requirements and approved versions.

## Expected output and handoff

- **Deliverable:** Risk-ranked draft cases, declared-constraint recipes, evidence pointers, confirmed-versus-pending requirement mapping
- **Return to:** qa-test-execution
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Test-case nodes covering business-rule and requirement nodes; not-yet-run cases stay separate from results.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Prioritize negative/boundary/idempotency cases; never invent expected business rules.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FLOWS.md](references/FLOWS.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
