# qa-framework

Inspect an entire existing automation framework and document architecture, data flow and CI without changing implementation.

- **Agent role:** `qa-framework`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Available local test configuration or native results, optional repository and explicit missing capability.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-framework. Inspect the current checkout tests, fixtures, native runner and pipeline without migrating the framework.

## How it works

Read framework manifests, data setup and runner scripts; identify execution paths and coverage gaps; preserve existing conventions.

## Expected output and handoff

- **Deliverable:** Runner commands, data/fixture and pipeline map, gaps
- **Return to:** qa-automation or qa-test-execution
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Artifact, test-case, data-entity and environment nodes describing the existing framework and verified runner commands.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Review current framework; no unsolicited migration or CI edits.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
