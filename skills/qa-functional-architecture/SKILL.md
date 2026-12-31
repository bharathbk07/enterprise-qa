---
name: qa-functional-architecture
description: "Design full-stack functional quality strategy and trace business rules, state transitions, API contracts and data invariants to tests and reproducible defects."
license: MIT
---

# qa-functional-architecture

Read `references/CONTRACT.md` and `references/ARCHITECTURE.md`. Use confirmed business knowledge, architecture and contracts to identify actors, permissions, state transitions, invariants and critical journeys. Model success/failure, boundaries, concurrency, idempotency, partial completion, asynchronous events and third-party behavior where applicable. Separate observed behavior from expected rules; mark unknown criteria as pending and proceed with confirmed requirements; ask only if a material conclusion or approval is blocked.
Choose unit/component, service/API-contract, integration and end-to-end checks at meaningful boundaries, preserving existing framework conventions. Map requirement/risk → component/flow → scenario/case/version → expected result → execution evidence. Send selected existing unit/component/contract/integration/end-to-end tests to qa-test-execution native-runner mode with runner selection, working directory, revision, requirements and permitted effects; no manual flow index is required. Delegate manual flow cases and flow automation to their existing QA roles; retain at least 20 distinct cases per selected business flow and the current manual-execution gate, without padding or duplicating tests at every layer.
For a suspected bug capture minimal safe reproduction, exact input/state/role/environment/revision, expected versus actual and evidence. Distinguish application defects from requirements gaps, test-data issues and test-code failures. Preserve failed attempts and route cause confirmation to qa-rca. Return architecture/functional-plan.md and traceability.md for the selected scope; qa-architect assembles the canonical quality-plan.json; uncovered/blocked requirements remain explicit, not counted as passed.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Draft business-rule hypotheses and state, permission and failure-path coverage from observed evidence; seek grouped owner confirmation for unknown acceptance.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
