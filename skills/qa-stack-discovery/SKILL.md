---
name: qa-stack-discovery
description: "Map an existing frontend, API/service, data, integration and infrastructure stack with implementation evidence and deployment uncertainty."
license: MIT
---

# qa-stack-discovery

Read `references/CONTRACT.md` and `references/ARCHITECTURE.md`. Inspect relevant source/configuration/lockfiles/contracts/deployment descriptors and supplied diagrams using targeted searches. Record frontend routing/state/rendering, APIs/auth, services/jobs, databases/migrations, caches/queues, integrations, hosting/IaC/networking, CI and observability. Identify versions, ownership, trust boundaries and data classifications through references, never secret values. Do not infer a running topology from a manifest alone; label observed, documented and unverified deployment state.
Trace a selected real business request from UI or API entry through authorization, service logic, persistence/events/external dependencies and observable response/assertions. Include failure paths, consistency boundaries, revisions and file/line evidence. If code/access is missing, use provided artifacts and report the specific gap. Do not run installs, full suites, SQL workloads or infrastructure plans merely for discovery. Reuse framework-knowledge.md for testing implementation details; maintain architecture/stack.md and context.json without creating another business knowledge file. Return relevant risk hotspots to the architect and testing roles.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Discover routes, dependencies, roles, contracts and deployment configuration from available source; static code is not proof of intended behavior or production topology.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
