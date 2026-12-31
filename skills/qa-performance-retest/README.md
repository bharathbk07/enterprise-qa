# qa-performance-retest

Plan and evaluate regression/performance retests of approved fixes against comparable baselines and stability criteria.

- **Agent role:** `qa-performance-retest`
- **Domain:** Performance engineering

## When to use it

**Inputs to inspect:** Original evidence, scoped fix, approved comparable profile.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-performance-retest. Compare the checkout fix retest with the original run, checking workload mix and test environment before reporting deltas.

## How it works

Verify comparable profiles and revisions; use approved execution only if needed; compare native results and flag confounders.

## Expected output and handoff

- **Deliverable:** Before/after delta with same mix/window/units and limitations
- **Return to:** qa-rca and qa-reporting
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

New test-run node and retests link to the original; preserve separate outcomes and metric denominators.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Preserve original run; stop if environment or workload is incompatible.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
