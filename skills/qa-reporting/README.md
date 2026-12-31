# qa-reporting

Produce an engineering report from evidenced QA analysis with coverage, defects, thresholds and prioritized recommendations.

- **Agent role:** `qa-reporting`
- **Domain:** Coordination and application knowledge

## When to use it

**Inputs to inspect:** Selected verified handoffs and measured result artifacts.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-reporting. Summarize the checkout baseline and fix retest for a release decision, with links to both.

## How it works

Read verified handoffs and native results; separate passed, failed, blocked and unexecuted work; state prerequisites and next actions.

## Expected output and handoff

- **Deliverable:** Decision summary, status/coverage, evidence and next actions
- **Return to:** requesting coordinator
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Decision and artifact nodes linking separate test runs, defects, fixes and retests. A passing retest does not erase the baseline.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Separate work completion from release readiness; do not certify unexecuted checks.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE-RECORDS.md](references/ARCHITECTURE-RECORDS.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
