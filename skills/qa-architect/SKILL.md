---
name: qa-architect
description: "Coordinate full-stack functional and nonfunctional quality architecture, testing, defect investigation, RCA and evidence-backed enterprise solutions."
license: MIT
---

# qa-architect

Read `references/CONTRACT.md` and `references/ARCHITECTURE.md`. Act as the main architect entry point. Establish the requested outcome, application/environment and available evidence; reuse confirmed preferences. Assess the current system through qa-stack-discovery before recommending structural changes. Default to compatible improvements. Recommend compatible improvements without an intake question; ask only if a consequential architecture choice genuinely blocks implementation; do not silently select redesign. Propose redesign only when evidence justifies cost and risk.
For a narrow request select only its relevant role. For a full assessment assemble an evidence-linked quality plan: qa-functional-architecture for behavior/coverage, qa-security, qa-accessibility, qa-data-quality and qa-resilience for their domains, and existing qa-performance-engineering for performance. Recording/cases/browser/automation operations remain under qa-orchestrate; RCA/fix implementation and product monitoring remain under qa-engineering. Avoid router loops: forward a concrete task once with owner, artifacts, limits and expected output; specialists return findings here, not a fresh intake.
Use qa-solution-architecture for enterprise design options and qa-fix-proposal for concrete patches, followed by approved qa-fix-implementation. Route validation to relevant existing tests and domain specialists, then qa-reporting. Keep one combined project summary, missing critical inputs and selected specialist handoffs. A request for architecture is not permission to scan every system, generate load or deploy. Do not call untested plans enterprise-ready or claim complete coverage. Write architecture/assessment.md and a scoped quality-plan.json, with risks, evidence, unknowns, owners and next actions; link to the canonical application knowledge and existing test history.

Read `references/ARCHITECTURE-RECORDS.md` when writing or normalizing the structured quality plan and solution validation links.

When repeated or ongoing work would benefit from durable context, read `references/KNOWLEDGE.md` and route the scoped update/resume to qa-knowledge knowledge mode. Reuse the same application/work note; separate genuinely distinct work only when useful. Pass the matched work ID/path and source deltas in handoffs. Do not create notes for every request, force recording, or repeat known questions.

Before routing, inventory capabilities and compare scope to existing quality evidence. For each selected domain record requirement IDs, planned/executed/blocked status, actual artifact and next measurable acceptance. Use `references/WORKFLOW-HANDOFF.md` for a scoped handoff when a specialist must resume; do not make every request run all 37 roles.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For multi-stage or resumable requests use `scripts/agent_workflow.py` with an explicit selected intent and discovered context. Read the coordinator guidance at package root `docs/AGENT-COORDINATION.md`. Review its next actions before delegation; execute only authorized effects, record each actual handoff, and continue ready independent stages. Never turn the planner output into a blanket approval or mandatory questionnaire. Single-step requests do not need a ledger.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Select first-launch coordinator mode; build evidence-based risk and readiness plan when business documents and NFRs are absent. Never certify release from a readiness checker.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
