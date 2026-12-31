# qa-telemetry-correlation

Align test/incident runs with bounded logs, traces and metrics across products while reporting missing links and clock uncertainty.

- **Agent role:** `qa-telemetry-correlation`
- **Domain:** Observability

## When to use it

**Inputs to inspect:** Run/time/trace IDs, known provider and source limits.
Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.

## Example prompt

> Use qa-telemetry-correlation. Correlate checkout test window and trace IDs with known service metrics; explain missing links.

## How it works

Resolve run, identifiers, time zones and resolution; map service evidence; reconcile matched and unmatched data.

## Expected output and handoff

- **Deliverable:** Mapped timeline, entity/service/trace evidence and gaps
- **Return to:** qa-bottleneck-analysis or qa-rca
- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.

## What it contributes to application knowledge

Test-run, service, dependency and signal nodes with observed-in/supports links and explicit coverage.
Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.

## Boundaries and verification

Bound queries and preserve missing/partial coverage. Do not join by time alone as causal proof.
The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.

## Instructions and references

- [Skill instructions](SKILL.md)
- [APPLICATION-KNOWLEDGE.md](references/APPLICATION-KNOWLEDGE.md)
- [CONTRACT.md](references/CONTRACT.md)
- [ENGINEERING.md](references/ENGINEERING.md)
- [EVIDENCE.md](references/EVIDENCE.md)
- [FIRST-LAUNCH.md](references/FIRST-LAUNCH.md)
- [INTERACTION.md](references/INTERACTION.md)
- [ROLE.md](references/ROLE.md)
- [WORKFLOW-HANDOFF.md](references/WORKFLOW-HANDOFF.md)
- [License](LICENSE)
