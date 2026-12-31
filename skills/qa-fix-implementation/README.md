# qa-fix-implementation

Apply only an explicitly approved RCA/tuning proposal, validate the change and prepare a comparable retest without automatic deployment.

- **Agent role:** `qa-fix-implementation`
- **Domain:** Root cause, fixes and publication

## When to use it

**Inputs to inspect:** Actual approved proposal/patch digest, exact target and revision.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-fix-implementation. Apply only the approved quantity-validation patch on the reviewed revision and run the selected regressions.

## How it works

Recheck approval, scope, revision and user work; apply reviewed change; record actual changed files and test attempts.

## Expected output and handoff

- **Deliverable:** Changed paths, actual tests, residual findings and rollback
- **Return to:** qa-performance-retest or qa-test-execution
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Fix, artifact and test-run nodes tied to the exact revised source, plus remaining defects and rollback evidence.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Recheck scope and preserve user work; no deployment or unrelated writes.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [AUTOMATION.md](references/AUTOMATION.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RECORDS.md](references/RECORDS.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
