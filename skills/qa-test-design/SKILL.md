---
name: qa-test-design
description: "Create evidence-linked, risk-based versioned manual UI/API test scenarios for selected business flows and schema constraints."
license: MIT
---

# qa-test-design

Read `references/CONTRACT.md` and `references/FLOWS.md`. Use current confirmed flow rules, not recording guesses. Cover all selected dimensions where applicable; derive expected behavior from confirmed requirements and tests; keep uncertain assertions pending and complete the remaining cases. Aim for 20 meaningful distinct cases where supported; use fewer or more when evidence warrants. For a simple/partial flow with insufficient rules, record pending cases or seek clarification instead of fabricating assertions.
Each JSON/CSV case has application/flow ID and version, case ID/version, title, objective, category, priority, role, prerequisites, test data references, environment/browser/locale/viewport targets, actions, expected assertions, rule/evidence links, side effects, cleanup ownership and pending expectations. Encode multiline steps correctly in CSV. Case IDs are stable across revisions; version changed cases. Produce coverage mapping and excluded/not-applicable reasons. Preserve earlier versions; do not claim complete coverage without a defined rule inventory.

Prioritize cases by business risk and requirement coverage. Aim for 20 meaningful distinct cases where supported, but make rule gaps explicit rather than padding with duplicates or invented assertions. Track applicable, excluded, planned and executed status separately.

For operational work read the compact `references/ROLE.md` for this specialist’s inputs, deliverable, decision boundary and handoff. Inspect these inputs instead of asking a checklist of questions.

For functional and automation work, read `references/FUNCTIONAL-QUALITY.md`. Reuse scoped knowledge and current requirement/case/runner bindings; use the read-only functional coverage preview to identify gaps and affected cases before authoring or executing tests. Do not confuse selected-case coverage with release certification. Preserve the existing manual automation gate and actual run evidence.

For committed changes, use the scoped Git regression preview (scripts/git_regression.py) with exact baseline/head commits and source-path knowledge when available. Treat unknown/stale/mapped-but-untested changes as broad review; inspect current source, tool and effects before execution. Preserve revised test outcomes separately.

First release without NFR/business documentation: read `references/FIRST-LAUNCH.md`. When business documents are absent, derive meaningful exploratory, boundary and negative cases from observed constraints; mark expected outcome pending rather than padding cases or inventing rules.

Repository-optional discovery: read `references/DISCOVERY.md`. Use available reviewed contracts, selected local source, or masked browser recordings first; Git is optional. Preserve evidence scope and uncertainty; no inferred acceptance or execution authority.

Reviewed OpenAPI schema available? Read `references/SCHEMA-TEST-DESIGN.md` for bounded draft boundary/negative recipes and evidence links. A declared schema is not confirmed business behavior; never promote or execute draft candidates without reviewed outcomes and scope.
