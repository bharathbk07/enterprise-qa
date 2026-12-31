---
name: qa-knowledge
description: "Maintain reusable application/work knowledge with few questions, resume the same work in place, and document recorded flows with confirmed names and screenshots."
license: MIT
---

# qa-knowledge

Read `references/CONTRACT.md` and choose the requested mode. For reusable application facts or ongoing architecture/testing/performance/RCA work, read `references/KNOWLEDGE.md`: reuse the same application's canonical knowledge and the same work's existing note; create a separate note only for distinct work that benefits from continuity. Skip redundant/one-off notes. Use current IDs, confirmed context and relevant existing artifacts before asking; ask one concise question only when identity/scope or an essential fact still blocks work after inspecting existing artifacts. This mode does not require recording, flow naming, screenshots or a manual case index; return the updated/created path, reusable delta and unresolved essentials without starting another stage.

## Recorded-flow documentation

For a recorded-flow documentation request, follow the existing workflow below. Read `references/CONTRACT.md` and `references/FLOWS.md`. Resolve stable application identity using URL/environment mappings. Read confirmed preferences, existing knowledge and recording evidence first. Produce the flow draft immediately from evidence and confirmed information. Present one combined review only for materially unresolved name, steps or completion; otherwise report the finished result and preserve minor uncertainties. Do not review every recorded step as a separate question. Do not ask additional questions unless missing facts block a business assertion, scope or approval; complete all independent work first. Continue from stored review state and do not repeat answered questions.
Update `knowledge.md` sections in place and `application.json`. Record domain vocabulary, roles, permissions, entities, lifecycle transitions, business invariants, integrations, side effects, error rules and unresolved questions. Distinguish observed/user-confirmed/assumed rules. On conflicts preserve old rule and ask before replacing.
Write versioned `flows/FLOW-NNN.vN.json` and `flows/FLOW-NNN.vN.md` manual instructions (preconditions, data, numbered actions, expected results, alternatives, evidence). Partial flows retain incomplete status. Preserve current index in `flows/index.json`; changed steps/rules increment version and invalidate affected test mappings. Do not duplicate application knowledge per session.

Before finalizing a flow, use its user-supplied name or include one suggested business name (with optional alternatives/custom input) in the combined review. A confirmation of that displayed review confirms the proposed name; do not ask a second naming question. Ask directly only if the name/purpose remains essentially ambiguous. Never silently accept an inferred name. Resolve new vs existing flow and preserve ID/number, name aliases and prior evidence. A name-only edit does not invalidate execution history or increment business flow version.

Always create the named manual flow document with numbered steps and embedded actual screenshots using `references/FLOW-DOCUMENT.md`. Copy images into versioned flow-owned assets; retain source recording/step provenance in JSON. Verify each copied image exists and every embed resolves. Distinguish expected behavior from observed behavior and label missing screenshots explicitly. Return the Markdown document path, assets directory and readiness/gap summary.

Read `references/INTERACTION.md` for summary review, preference reuse and approval boundaries. Minor uncertainties belong in the combined review; if deferred, retain them as unresolved rather than fabricating expected behavior.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. Record missing requirements and observed facts separately from confirmed product expectations. Keep candidate rules and NFR decisions explicitly unresolved.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
