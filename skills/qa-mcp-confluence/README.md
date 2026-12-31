# qa-mcp-confluence

Prepare application knowledge, performance/RCA documents and runbooks, then publish version-aware Confluence changes after explicit approval.

- **Agent role:** `qa-mcp-confluence`
- **Domain:** Root cause, fixes and publication

## When to use it

**Inputs to inspect:** Selected site/space/page/version and source content.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-confluence. Draft the checkout test summary for the selected Confluence page; preserve existing content and visibility.

## How it works

Resolve site, space, page and version; prepare redacted draft; check version and audience; publish only approved content.

## Expected output and handoff

- **Deliverable:** Draft or verified versioned publication receipt
- **Return to:** qa-reporting
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Artifact and decision nodes linking actual page/version receipts; no implied publication from a draft.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Preserve existing content/visibility; redaction and version checks before approved writes.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONNECTOR.md](references/CONNECTOR.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
