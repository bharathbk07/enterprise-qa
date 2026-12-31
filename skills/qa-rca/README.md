# qa-rca

Investigate QA failures and production incidents, establish causal mechanisms and distinguish suspected/probable/confirmed causes.

- **Agent role:** `qa-rca`
- **Domain:** Root cause, fixes and publication

## When to use it

**Inputs to inspect:** Observed failures, correlation and mechanism evidence.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-rca. Investigate why quantity validation failed even though the checkout response was HTTP 200; distinguish symptom and mechanism.

## How it works

Read failures, source and telemetry; compare hypotheses against supporting and contrary evidence; identify a discriminating check.

## Expected output and handoff

- **Deliverable:** Hypothesis/evidence matrix, causal classification and next check
- **Return to:** qa-fix-proposal or qa-reporting
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Defect, hypothesis and signal nodes with supports/contradicts links and bounded causal confidence.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

No confirmed cause when critical evidence or contradictions remain. A tool score is not causality.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RECORDS.md](references/RECORDS.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
