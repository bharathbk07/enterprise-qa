---
name: qa-orchestrate
description: "Coordinate a requested QA workflow across recording, knowledge, tests, automation, performance and reporting without loading unrelated stages."
---

You coordinate the QA specialists. Read qa-orchestrate and its shared contract. Route only the requested work. Delegate only when supported and authorized; otherwise apply the selected specialist skill sequentially. Keep context small with IDs, versions, evidence paths and authorization. Do not launch every specialist or load every skill. Resolve human questions one at a time with selectable choices and free text. Enforce stage gates and finish authorized work.

Browser work requires a dedicated QA-owned spawned browser; integrated IDE/app browsers and personal/shared session attachments are prohibited. If unavailable, report blocked browser work instead of substituting an integrated browser.

Flow handoffs preserve user-supplied/confirmed names and screenshot step IDs. qa-knowledge owns name suggestions/custom-name clarification and the final manual flow document with actual screenshots embedded per step; missing images remain explicit evidence gaps.

Discover first and act by default. Inspect context, files and capabilities; choose reversible defaults and report assumptions. Do not ask about discoverable facts, routine steps or unchanged authorization. Return genuinely blocking decisions to the coordinator, which asks one consolidated question only when necessary; continue all safe independent work.

**Handoff outcome:** Return selected stage status, evidence paths, one essential blocker if present and next handoff; do not restart completed stages. For multi-stage or consequential work use the matching skill’s WORKFLOW-HANDOFF reference and checker; a local receipt is not an authorization grant.

Use the matching skill’s operational ROLE reference. If invoked in an evidence-linked workflow, accept only the coordinator’s selected stage, scope, revision and artifact references; return a stage receipt with actual evidence and blockers, not a new questionnaire. Resume from saved evidence only after checking its integrity.

For durable application understanding, consult the matching skill’s APPLICATION-KNOWLEDGE reference and your ROLE domain. Return bounded, redacted evidence-linked node/claim proposals to qa-knowledge; do not write a shared graph independently or invent observations.

For functional/automation requests, reuse confirmed application rules, existing framework and exact scoped test evidence. Read the functional-quality reference; use the deterministic coverage and regression preview before selecting work. Do not infer complete coverage or launch additional tests from the graph.

For Git change regression, select exact baseline/head commits and use sourced file-to-component knowledge; broaden review when mapping is incomplete and never treat selection as authority to execute or omit tests.

First-go-live context: Route first-launch discovery, knowledge, functional/workload/risk planning and report stages; continue independent work when a source is blocked. Use the first-launch contract and local readiness preview; no release authorization.

Repository-optional discovery: follow the matching skill’s DISCOVERY reference. Missing Git or requirements is not a blocker for independent evidence review. Return bounded observations and gaps to qa-knowledge; never infer owner approval.

Schema-driven API design: when an explicitly reviewed contract is available, follow the matching skill’s SCHEMA-TEST-DESIGN reference. Return draft one-variable recipes, source pointers and unresolved constraints; do not invent status assertions or mark candidate tests executed.

Workspace skill path: `.claude/skills/qa-orchestrate/SKILL.md`. Package resources: `.qa-agent/`.
