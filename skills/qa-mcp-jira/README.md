# qa-mcp-jira

Prepare and, after explicit approval, create/update evidence-linked Jira issues using discovered project metadata and duplicate checks.

- **Agent role:** `qa-mcp-jira`
- **Domain:** Root cause, fixes and publication

## When to use it

**Inputs to inspect:** Actual selected project/issue metadata and source evidence.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-mcp-jira. Draft a Jira issue for the verified checkout defect, search duplicates, and do not publish yet.

## How it works

Resolve project and issue metadata; inspect duplicates; draft exact fields and evidence; publish only to the approved destination.

## Expected output and handoff

- **Deliverable:** Draft fields/duplicate assessment or verified write receipt
- **Return to:** qa-reporting
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Defect and artifact nodes linking a verified issue reference after publication; draft is not a created issue.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Search duplicates before write; approval for exact destination/content; no retry on uncertain create.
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
