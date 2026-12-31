# Functional and automation lifecycle

Use existing application identity, business journeys, acceptance evidence and test framework before asking the user. The functional lead selects only needed roles. Preserve existing manual gate, native execution boundaries, current instructions and tool approvals; this contract does not authorize new effects or tests.

## Build a functional model

- Read requirements/story acceptance, actual code/contracts and existing tests. Discover actors, permissions, state transitions, validation, data ownership and dependency failures. Requirements must have confirmed expectations; recording proves observations, not the intended rule. Classify uncertainty explicitly.
- Design positive, negative, boundary, state-transition, permission/isolation, error/recovery, idempotency/concurrency and compatibility scenarios where applicable. Prioritize critical business behavior, use equivalence classes and decision tables for combinations, and choose distinct meaningful assertions. Avoid case padding or duplicated tests across every layer.
- Prefer unit/component for business logic, contract/API for service semantics including status and payload assertions, integration for dependencies and side effects, UI E2E for critical user journeys. Keep test data deterministic, unique where needed, synthetic/redacted and cleaned up only when owned. Keep traceability to actual application/test versions.
- Inspect the current framework before creating anything: language/runner, BDD features/steps, page or component objects, API clients, fixtures, mocks, data factories, tags and CI. Add to its existing style, not a new framework by default. Prefer semantic locators, explicit assertions and automatic condition-based waits; no arbitrary sleeps, broad retry loops, weaker expectations or skipped failures to get green. Keep setup/teardown independent; check parallel isolation.
- A failed assertion may be product defect, test-code failure, test-data issue, environment failure or unresolved expectation; preserve first/later attempts and minimal reproduction. For locator failures compare selector and intended DOM contract; only repair the test if the behavior is unchanged. Proposed product fixes need their own review and independent retest.
- Use the existing manual two-case gate only when creating/updating selected flow automation, not executing existing native tests. Keep manual and automated evidence separate. Do not ask a user to repeat known setup or manually confirm every assertion; escalate missing expectations, access or material side effects once through the coordinator.

## Application knowledge and coverage

For a specific application/environment/revision, qa-functional-architecture and qa-test-design propose graph nodes of type requirement or business-rule and test-case. Attach a confirmed acceptance claim to each rule; coverage is a sourced link, not proof that the test ran. Use qa-framework/qa-automation to map inspected native tests, and qa-test-execution to produce actual result records. qa-knowledge owns graph updates; do not duplicate native results in the graph or grant permissions from claims.

Graph conventions (all scoped, redacted and sourced):
- literal `acceptance` on requirement or business-rule, state `user-confirmed` or `validated`; observed is not enough to establish expected behavior.
- literal `priority` on rule, value critical/high/medium/low as established; otherwise unknown.
- test-case `covers` → requirement/business-rule; test-case `exercises` → screen/endpoint/service/journey/data entity.
- current test-case literal `automation-binding` is a JSON string with exactly runner, kind, test_id, e.g. `{"runner":"unittest","kind":"automated-unit","test_id":"test_pricing.CartTests.test_two_items"}`. Use real native runner IDs, not invented IDs or file-name guesses.
- test-case literal `manual-binding` is a JSON string with exactly flow_id, flow_version, case_id, case_version, resolved against active indexes.
- use the existing dependency edges (uses, calls, depends-on, requires, reads, writes, contains) to indicate impact; source evidence distinguishes static inference from runtime observations.

From the package root, read-only:
```sh
python3 scripts/functional_coverage.py --application-root /path/to/qa/app --environment test --revision rev-123 --native-run native-runs/RUN-001.json --changed-node pricing
```
Repeat --native-run and/or --manual-run for selected same-environment, same-revision records. For manual records include the actual source revision when executed; legacy records without it cannot prove current-revision functional coverage, though the separate manual automation gate is unchanged. No record is selected by default; this permits design-only assessment with no result attribution. The analyzer checks native record semantics, actual evidence paths, active manual versions, evidence freshness of graph claims, exact runner identity, conflicts and selected scope. It returns the selected known requirement inventory with manual/automation mapping, execution and selected-case status, unknown expectations and unscoped requirements. When a failure exists in a selected same-scope attempt, it remains visible even after a pass. Never interpret the summary as total application coverage or release certification.

Changed nodes are explicitly selected stable graph IDs, not inferred Git file names. The tool walks verified reverse dependency links, selects mapped cases and sorts by known business priority. It is a candidate regression plan, not a coverage guarantee or permission to execute. Unknown/stale evidence and incomplete mappings require review; route unlinked impacted paths to test-design, and add independent risk/regression cases as necessary. Do not silently exclude tests based only on this graph. No runner, browser, agent or external connector is launched by the tool.

## Git-aware regression

When reviewing committed changes, qa-stack-discovery/qa-framework may propose one exact repo-relative source-path literal per artifact or node, tied to an observed baseline commit with source evidence. qa-knowledge owns graph writes. Use git_regression.py with explicit authorized repository root, application root, environment and full base/head commit IDs. It compares committed snapshots and traverses verified source/dependency/rule/case links. Include all verified cases linked to an impacted business rule. Unknown, stale, unmapped, structural or untested changed paths require broad review, including missing coverage; never assume all known cases represent all necessary tests. The baseline mapping is not current validation or execution approval. Inspect changed code and exact runner/fixture/target at head; preserve independent native results and separately mark unexecuted outcomes. See docs/GIT-REGRESSION.md.
