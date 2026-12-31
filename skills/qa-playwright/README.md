# qa-playwright

Operate browser/API tests using dedicated spawned Playwright browsers and inspect API traffic.

- **Agent role:** `qa-browser`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Approved QA URL or selected dedicated spawned browser, scope, known scenario or candidate journey; expected behavior if available.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-playwright. Check the approved checkout fixture using a dedicated browser; capture business assertions and failure evidence.

## How it works

Verify browser ownership; use stable locators and explicit assertions; capture actual screenshots and traces; report blocked steps.

## Expected output and handoff

- **Deliverable:** Actual step/assertion results, trace, screenshot or explicit gaps
- **Return to:** qa-recording or qa-test-execution
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Screen, step, endpoint and test-run nodes linked to observed evidence, not inferred from successful clicks.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Use dedicated QA browser; distinguish UI action completion from business assertion success.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [BROWSER.md](references/BROWSER.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [PLAYWRIGHT-AGENTS.md](references/PLAYWRIGHT-AGENTS.md)
- [ROLE.md](references/ROLE.md)
- [SCHEMA-TEST-DESIGN.md](references/SCHEMA-TEST-DESIGN.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
