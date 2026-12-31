# qa-setup

Inspect QA prerequisites and install approved missing skill, agent, browser and recorder components in the selected workspace.

- **Agent role:** `qa-setup`
- **Domain:** Coordination and application knowledge

## When to use it

**Inputs to inspect:** Workspace, existing tool/runtime/configuration.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-setup. Check this workspace for existing Codex, Playwright and JMeter support; show only missing setup steps.

## How it works

Inspect tool versions and workspace definitions; use doctor; preview protected installation; verify actual discovery separately.

## Expected output and handoff

- **Deliverable:** Readiness inventory, proposed missing components, verified receipts
- **Return to:** qa-orchestrate
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Environment and artifact nodes for observed versions, setup receipts and capability gaps; never store secrets or an old approval as authority.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Inspect before setup; never confuse copied files with native discovery. No automatic connector installation.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPDYNAMICS.md](references/APPDYNAMICS.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DATADOG.md](references/DATADOG.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [DYNATRACE.md](references/DYNATRACE.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTEGRATIONS.md](references/INTEGRATIONS.md)
- [INTERACTION.md](references/INTERACTION.md)
- [JMETER-MCP.md](references/JMETER-MCP.md)
- [JMETER.md](references/JMETER.md)
- [NEOLOAD.md](references/NEOLOAD.md)
- [PLAYWRIGHT-AGENTS.md](references/PLAYWRIGHT-AGENTS.md)
- [ROLE.md](references/ROLE.md)
- [SETUP.md](references/SETUP.md)
- [SPLUNK.md](references/SPLUNK.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
