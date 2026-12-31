# qa-test-execution

Execute selected manual UI/API cases or existing native unit, component, contract, integration and end-to-end tests with truthful evidence and separate provenance.

- **Agent role:** `qa-test-execution`
- **Domain:** Functional testing

## When to use it

**Inputs to inspect:** Selected manual cases or native test IDs, environment, runner scope.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-test-execution. Run only the selected checkout unit tests in the authorized local fixture; preserve failures and exact revision.

## How it works

Inspect runner and selected IDs; use native execution or approved manual scope; record attempts, assertions, exit and evidence.

## Expected output and handoff

- **Deliverable:** Actual command/attempts, exit, evidence and preserved failures
- **Return to:** qa-analysis
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Test-run and artifact nodes linked to selected test cases and observed outcomes, preserving failed attempts.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Use native_run_checks for native tests; no recording prerequisite for existing native tests.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [AUTOMATION.md](references/AUTOMATION.md)
- [BROWSER.md](references/BROWSER.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FLOWS.md](references/FLOWS.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [NATIVE-EXECUTION.md](references/NATIVE-EXECUTION.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
