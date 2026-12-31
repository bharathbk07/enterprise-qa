# qa-security

Review full-stack threat boundaries and security controls, plan scoped verification and report reproducible vulnerabilities with remediation evidence.

- **Agent role:** `qa-security`
- **Domain:** Security, accessibility, resilience and data quality

## When to use it

**Inputs to inspect:** Scoped code/config, authorization and selected standards.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-security. Passively review checkout authorization and input validation in the existing source; suggest scoped regression cases.

## How it works

Review code, boundaries and selected standard; distinguish observed issue from suspected risk; plan tests without active probing unless approved.

## Expected output and handoff

- **Deliverable:** Evidence-linked security findings, suggested negative and legitimate-access regression
- **Return to:** qa-fix-proposal
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Requirement, defect and hypothesis nodes tied to affected endpoints and access rules. Do not retain credentials or sensitive payloads.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Passive inspection unless authorized active testing; no scoped finding becomes certification.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [ARCHITECTURE.md](references/ARCHITECTURE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [SECURITY.md](references/SECURITY.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
