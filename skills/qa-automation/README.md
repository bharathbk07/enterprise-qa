# qa-automation

Create or update a local automation framework for selected flows after manual execution evidence or an explicit prerequisite override.

- **Agent role:** `qa-automation`
- **Domain:** Functional testing

## When to use it

**Inputs to inspect:** Current framework, approved implementation scope, applicable manual gate.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-automation. Automate the approved checkout cases in the existing framework after checking the manual evidence gate.

## How it works

Identify existing automation and test data; verify applicable two-case manual gate or scoped override; make focused edits; execute regression.

## Expected output and handoff

- **Deliverable:** Reviewable diff, changed tests and executed regression evidence
- **Return to:** qa-test-execution
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Test-case, artifact, fix and test-run nodes; link actual changes and regression evidence, not merely generated scripts.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Do not weaken assertions or skip failing cases to get green. Check manual prerequisite only for flow automation.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [AUTOMATION.md](references/AUTOMATION.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [PLAYWRIGHT-AGENTS.md](references/PLAYWRIGHT-AGENTS.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
