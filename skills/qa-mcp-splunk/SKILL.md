---
name: qa-mcp-splunk
description: "Discover approved Splunk MCP capabilities and retrieve bounded environment-scoped log/search evidence for performance or RCA."
license: MIT
---

# qa-mcp-splunk

Read `references/CONTRACT.md`, `references/ENGINEERING.md` and `references/CONNECTOR.md`. Confirm product edition/MCP version, deployment, tenant, endpoint, auth reference, allowed indexes/sourcetypes, environment and field mappings. Discover actual tools/nested schemas; do not assume every Splunk product shares an MCP server.
Construct read-oriented SPL/search with explicit start/end, index/environment/service/run/trace filters and bounded result/page/scan/time/call limits supported by the connector. Do not include data-writing/administrative commands in investigation queries. Prefer aggregates and source links; redact safe excerpts before saving. Record query, tool/source reference, timestamps, pagination and missing/late events. Search execution can consume resources; stay inside approved budget. Mutations require exact approval. Return evidence to correlation/RCA; do not independently declare root cause.

For official product-specific setup and query/export handoffs read `references/CONNECTOR.md`. On missing capabilities, connection failure or pasted results read `references/EVIDENCE.md`; follow MCP → permitted official API/export → scoped user query and pasted results. Preserve permission boundaries and label user-supplied evidence.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.
