# qa-recording

Record human flows in a dedicated spawned Chromium browser with step screenshots, console/network evidence and bounded file resources until the last window closes.

- **Agent role:** `qa-recording`
- **Domain:** Application discovery and architecture

## When to use it

**Inputs to inspect:** Authorized demonstration URL, privacy and session choices.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-recording. Record my checkout demonstration in a dedicated masked browser session; do not replay or infer success.

## How it works

Review capture scope and privacy; start the dedicated recorder; capture user steps; close the session and inspect omissions.

## Expected output and handoff

- **Deliverable:** Session receipt, steps, omitted resource/image counts
- **Return to:** qa-knowledge
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Artifact, journey and step candidates sourced from the recording. A captured action does not establish a business rule.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Keep recording distinct from replay/expected behavior; no implied completion from closing a window.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [BROWSER.md](references/BROWSER.md)
- [CONTRACT.md](references/CONTRACT.md)
- [DISCOVERY.md](references/DISCOVERY.md)
- [FUNCTIONAL-QUALITY.md](references/FUNCTIONAL-QUALITY.md)
- [INTERACTION.md](references/INTERACTION.md)
- [RECORDER.md](references/RECORDER.md)
- [RECORDING.md](references/RECORDING.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
