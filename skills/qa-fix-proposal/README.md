# qa-fix-proposal

Prepare an evidence-backed code/configuration fix or tuning proposal with reviewable patch, rollback and validation before implementation approval.

- **Agent role:** `qa-fix-proposal`
- **Domain:** Root cause, fixes and publication

## When to use it

**Inputs to inspect:** Reproduced finding, exact base revision and relevant code/config.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-fix-proposal. Propose a minimal quantity-validation fix on the exact checkout revision; include regression and rollback, without applying.

## How it works

Reproduce the finding; inspect relevant code; draft a scoped digest-bound patch and comparable alternatives.

## Expected output and handoff

- **Deliverable:** Digest-bound proposal, alternatives, regression and rollback
- **Return to:** qa-fix-implementation
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Fix, decision and requirement nodes linking the proposed change to the reproduced defect; proposal is not implementation.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Prepare a reviewable patch without applying an unapproved effect.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RECORDS.md](references/RECORDS.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
