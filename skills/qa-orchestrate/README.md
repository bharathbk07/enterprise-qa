# qa-orchestrate

Coordinate a requested QA workflow across recording, knowledge, tests, automation, performance and reporting without loading unrelated stages.

- **Agent role:** `qa-orchestrate`
- **Domain:** Coordination and application knowledge

## When to use it

**Inputs to inspect:** Selected objective, existing workflow and work ID.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-orchestrate. Coordinate checkout quality work using the existing application records. Resume only incomplete stages; do not execute load.

## How it works

Resolve application identity and objective; inventory existing work; route only ready stages; collect scoped handoffs and reconcile blocked steps.

## Expected output and handoff

- **Deliverable:** Scoped stage graph, ready/blocked handoffs and final status
- **Return to:** qa-architect or selected specialist
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Decision and artifact nodes linking the selected journey, scope and handoffs. Keep completed attempts and unresolved blockers visible.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Do not run unrelated stages; retain one coordinator and completed evidence.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [KNOWLEDGE.md](references/KNOWLEDGE.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
