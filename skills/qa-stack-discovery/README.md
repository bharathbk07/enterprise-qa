# qa-stack-discovery

Map an existing frontend, API/service, data, integration and infrastructure stack with implementation evidence and deployment uncertainty.

- **Agent role:** `qa-stack-discovery`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Existing repository/config and known entry flow.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-stack-discovery. Trace the checkout pricing request through source and deployment configuration; mark runtime links not yet verified.

## How it works

Locate entry routes and config; trace call sites, data access and dependencies; reconcile static findings with available traces.

## Expected output and handoff

- **Deliverable:** Source-linked component/request/dependency map
- **Return to:** qa-architect
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Screen, endpoint, service, dependency and data-entity nodes. Distinguish source-derived claims from observed runtime calls.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Distinguish static topology and observed traces; preserve unknown external dependencies.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
