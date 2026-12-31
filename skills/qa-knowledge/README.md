# qa-knowledge

Maintain reusable application/work knowledge with few questions, resume the same work in place, and document recorded flows with confirmed names and screenshots.

- **Agent role:** `qa-knowledge`
- **Domain:** Coordination and application knowledge

## When to use it

**Inputs to inspect:** Current work/application record, source artifacts.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-knowledge. Reuse the checkout recording and confirmed rules; show new facts and contradictions before updating the knowledge graph.

## How it works

Identify the application and relevant revision; query current graph; reconcile source artifacts; preview and apply a digest-bound redacted batch.

## Expected output and handoff

- **Deliverable:** Versioned durable facts, conflicts and reusable flow/work note
- **Return to:** qa-test-design or requested coordinator
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Journey, step, screen, rule and decision nodes with source fingerprints. This role is the sole graph writer; keep earlier conflicting claims.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Reuse matched work ID; observed actions are not business expectations.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [FLOW-DOCUMENT.md](references/FLOW-DOCUMENT.md)
- [FLOWS.md](references/FLOWS.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [KNOWLEDGE.md](references/KNOWLEDGE.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
