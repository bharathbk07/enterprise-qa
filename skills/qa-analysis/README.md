# qa-analysis

Analyze functional and performance test evidence and score likely failure causes independently from severity.

- **Agent role:** `qa-analysis`
- **Domain:** Functional testing

## When to use it

**Inputs to inspect:** Selected source reports, revision/target/window, actual attempts.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-analysis. Analyze the selected checkout result files; separate HTTP samples from business transactions and identify failure evidence.

## How it works

Validate provenance, revision, window and denominators; inspect errors and missing coverage; calculate comparable metrics.

## Expected output and handoff

- **Deliverable:** Evidence-linked findings, denominators and confounders
- **Return to:** qa-rca or qa-reporting
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Metric, signal, test-run and defect candidates sourced to native reports. Distinguish symptoms from proposed causes.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Preserve failures and partial outcomes; distinguish parent samples from HTTP requests and do not average percentiles.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [NATIVE-EXECUTION.md](references/NATIVE-EXECUTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
