# Enterprise QA — Application-aware Quality Engineering

[MIT license](LICENSE) · [Getting started](docs/GETTING-STARTED.md) · [Example walkthrough](docs/EXAMPLE-WALKTHROUGH.md) · [37 skill guides](docs/SKILLS.md) · [Application knowledge](docs/APPLICATION-KNOWLEDGE.md) · [Contributing](CONTRIBUTING.md) · [Acknowledgements](ACKNOWLEDGEMENTS.md) · [Support](SUPPORT.md)

A modular, open-source full-stack functional and nonfunctional quality architect for web applications and APIs. It assesses frontend, services, data, integrations and infrastructure; helps test behavior, find bugs, investigate root causes and propose enterprise solutions with measurable acceptance. Existing recording, application knowledge, manual cases, automation, performance and engineering reports remain integrated.

The kit contains **37 focused skills and 37 agent roles**, platform adapters and a TypeScript Playwright recorder. The skills describe agent workflows; the recorder is executable capture software. It is not an unattended runtime for every QA stage. See [verification](verification.md) for what has actually been tested.

## How it works

```mermaid
flowchart TB
  subgraph Inputs["1 · Start with what is available"]
    U["Application URL"] --> B["Dedicated QA browser / masked recorder"]
    API["Reviewed API contract"] --> O["OpenAPI discovery"]
    LOCAL["Local source and manifest"] --> M["Targeted inspection"]
    GIT["Optional Git checkout"] --> H["Exact commit impact"]
    DOC["Existing tests, NFRs, business docs, telemetry"] --> V["Evidence review"]
  end
  B --> CO["qa-architect / qa-orchestrate<br/>Choose scope and relevant specialists"]
  O --> CO
  M --> CO
  H --> CO
  V --> CO
  CO --> D["qa-stack-discovery<br/>Bounded observation preview"]
  D --> P{"Evidence scope and digest valid?"}
  P -->|No| X["Explicit gaps; continue safe independent work"]
  P -->|Yes| K["qa-knowledge · single writer<br/>Application ID + environment + revision + evidence hash"]
  X --> PLAN
  subgraph Memory["2 · Local application knowledge"]
    K --> N["Screens, endpoints, roles, journeys, services and data"]
    K --> R["Requirements, cases, defects, risks and decisions"]
    K --> T["Actual execution and telemetry receipts"]
  end
  N --> F
  R --> F
  T --> F
  subgraph Specialists["3 · Select only relevant specialties"]
    F["Scope-based routing"]
    F --> FT["Functional: manual, API, UI, automation"]
    F --> PT["Performance: workloads, pacing, JMeter / NeoLoad"]
    F --> OT["Observability: telemetry, logs, traces"]
    F --> RT["Security, accessibility, resilience, data"]
    F --> CT["RCA, change impact, fix and retest"]
  end
  FT --> AP{"Explicit approval and capability for active effects?"}
  PT --> AP
  OT --> AP
  RT --> AP
  CT --> AP
  AP -->|No| PLAN["Draft tests and risks; mark unexecuted"]
  AP -->|Yes| RUN["Existing native runners and permitted tools"]
  RUN --> E["Results, assertions, failure history, evidence receipts"]
  E --> K
  E --> DEC["First-launch / regression readiness<br/>Known vs provisional vs unknown"]
  PLAN --> DEC
  DEC --> OWNER["Accountable owner decision<br/>No automatic release authorization"]
```

```mermaid
sequenceDiagram
  actor User
  participant Coordinator as QA architect / coordinator
  participant Discovery as Discovery specialist
  participant Graph as Local evidence knowledge
  participant Tester as Focused test specialist
  participant Native as Native runner
  User->>Coordinator: URL, API contract, local files or optional Git
  Coordinator->>Discovery: Selected scope and available sources
  Discovery->>Discovery: Inspect sources and masked observations
  Discovery-->>Coordinator: Evidence-linked candidate inventory and gaps
  Coordinator->>Graph: Review preview and source fingerprints
  Graph-->>Tester: Scoped nodes, known rules and unresolved expectations
  Tester-->>Coordinator: Proposed cases, workload, risks and required approvals
  alt Authorized and runnable
    Coordinator->>Native: Execute exact approved scope
    Native-->>Coordinator: Actual results and preserved failures
    Coordinator->>Graph: Single-writer evidence handoff
  else Not authorized or unavailable
    Coordinator-->>Graph: Record unexecuted work and evidence gaps
  end
  Coordinator-->>User: Readiness evidence, risks and grouped owner decisions
```

Git is optional for the application. [Repository-optional discovery](docs/APPLICATION-DISCOVERY.md) explains URL-only, API-only, local-source and Git-backed modes and the executable evidence preview.

The same application knowledge is reused across seven specialist domains: coordination, discovery, functional quality, performance, observability, risk and failure/change. Facts are scoped to the application, environment and revision; stale or contradictory evidence is visible. The assistant selects relevant skills rather than loading all 37. The graph is stored locally; no new server or model is included.

| I want to… | Start here |
|---|---|
| Understand an application | [qa-architect](skills/qa-architect/README.md), [qa-stack-discovery](skills/qa-stack-discovery/README.md) |
| Record and validate a journey | [qa-recording](skills/qa-recording/README.md), [qa-test-design](skills/qa-test-design/README.md), [qa-test-execution](skills/qa-test-execution/README.md) |
| Plan performance and investigate issues | [qa-workload-model](skills/qa-workload-model/README.md), [qa-jmeter](skills/qa-jmeter/README.md), [qa-telemetry-correlation](skills/qa-telemetry-correlation/README.md) |
| Review risks or fix a defect | [qa-security](skills/qa-security/README.md), [qa-rca](skills/qa-rca/README.md), [qa-fix-proposal](skills/qa-fix-proposal/README.md) |
| Resume prior work | [qa-knowledge](skills/qa-knowledge/README.md), [qa-orchestrate](skills/qa-orchestrate/README.md) |

[Browse every skill and its matching agent role](docs/SKILLS.md).

## Functional testing and automation focus

Start with [the functional lifecycle guide](docs/FUNCTIONAL-TESTING.md). Use confirmed application rules and existing UI/API/framework evidence to design risk-based cases, map stable native test IDs, distinguish manual and automated results, and preview impacted regression cases. Examine the actual synthetic baseline/retest with `python3 examples/functional_coverage_smoke.py --output-dir ../eq-functional-demo`. The read-only analyzer does not launch tests or certify complete coverage.

### See native functional automation working

[Live-test fixture walkthrough](docs/NATIVE-FUNCTIONAL-LAB.md) · [Measured evidence](docs/native-functional-demo-evidence.json) · [Visual HTML report](docs/native-functional-demo.html).

Native Playwright tests exposed a business defect in both the API (HTTP 200 with wrong total) and the browser, then passed on a separate revised fixture. The remaining tax rule is explicitly unresolved/skipped. The new read-only importer consumes actual native JSON reports with failure and retry provenance; no new hosted service.

### Reuse existing frameworks and CI reports

[JUnit XML integration and actual cross-runner test pyramid](docs/JUNIT-INTEGRATION.md) shows Node unit, Playwright API and Chromium UI tests exercising one pricing implementation. Native report ingestion supports both Playwright JSON and a bounded JUnit XML subset; selected execution evidence is normalized without requiring a new test runner. Unknown retry history is not certified as green.

### Change-aware regression from Git

[Git regression guide](docs/GIT-REGRESSION.md) maps committed changes to baseline knowledge and affected business rules/tests, with broad review for unknown paths or stale evidence. The included local demonstration identifies two of three known tests for a pricing fix, executes only the scoped pricing group, and leaves the unrelated authorization result unassessed at HEAD. No automatic test omission or execution is authorized.

### First go-live with no business document or NFR

[First-launch discovery and readiness guide](docs/FIRST-LAUNCH.md) starts from available source and existing tests, drafts business rules and measurable NFRs without inventing targets, groups accountable owner decisions, and checks operational readiness. The offline preview explicitly blocks unconfirmed criteria; it never authorizes deployment. Run the isolated fixture with `python3 examples/first_launch_lab.py --output-dir ../eq-first-launch-demo`.

### Schema-driven API functional test design

[Schema test-design guide](docs/SCHEMA-TEST-DESIGN.md) derives focused required-field, type, boundary and additional-property recipes from reviewed OpenAPI JSON. Cases remain drafts with no invented HTTP status, business expectation, automation binding or execution authority. An actual isolated API lab found a missing-required-field defect (HTTP 200 when the synthetic fixture explicitly required 400). [Measured evidence](docs/schema-test-design-demo-evidence.json).

## What it does

- Provides 37 role-specific operational contracts, an optional deterministic [workflow coordinator](docs/AGENT-COORDINATION.md), immutable evidence-linked handoffs and a self-contained HTML status report. It continues safe independent stages even when a dependency is blocked; it is not an unattended agent scheduler or permission gateway.

- Uses qa-architect as the full-stack entry point, with focused stack discovery, functional architecture, security, accessibility, resilience, data quality and solution design specialists. Existing qa-orchestrate remains available for QA stages.
- Assesses the existing architecture first, prioritizes compatible improvements and asks for project strategy only when it affects the decision. Redesign needs an evidence-backed cost/risk justification and a smaller alternative.

- Records human demonstrations in dedicated spawned Chromium browsers, including step screenshots, console errors and bounded API/file evidence.
- Reviews a suggested flow name, inferred steps, completion status and minor uncertainties in one question. Agents discover context first, reuse confirmed application/workspace preferences, and proceed with safe reversible assumptions. Only genuinely blocking decisions or required action approvals reach the user; specialists return blockers to one coordinator.
- Maintains one application knowledge document and versioned manual flow documents with actual screenshots embedded per step. Ongoing work can reuse a compact note across sessions; distinct work gets a separate note only when useful, with no compulsory per-request diary.
- Designs meaningful manual cases, aiming for 20 per flow where business rules support them, executes selected cases and preserves evidence. Missing rules remain unresolved rather than invented.
- Inspects an existing automation framework, including feature files, data wiring and pipelines. Automation updates require two distinct current-version manual executions per flow or an explicit scoped override.
- Supports performance engineering, workload modeling, telemetry correlation, bottleneck analysis, evidence-based RCA, reviewable fix proposals and approved implementation/retesting.
- Provides separate Splunk, Dynatrace, AppDynamics, Datadog, NeoLoad, Jira and Confluence specialists plus a dedicated JMeter skill/agent. The local [JMeter MCP read adapter](docs/JMETER-MCP.md) has real native GUI v0.16.0 qualification; vendor templates do not establish live connections.

## Platform support

Native skill/agent adapters are provided for Cursor, Claude Code and VS Code GitHub Copilot. Codex and Google Antigravity use discoverable skills with portable role instructions; ChatGPT can analyze uploaded artifacts and provide local recording commands when it lacks local execution access. Available tools and native discovery depend on the client/version. Cross-platform/client acceptance remains incomplete; see [installation](docs/INSTALLATION.md) and [verification](verification.md).

## Install via Skills.sh

All 37 skills are now publicly listed at [skills.sh/bharathbk07/enterprise-qa](https://www.skills.sh/bharathbk07/enterprise-qa). The [official Skills CLI](https://github.com/vercel-labs/skills) is distributed through npm; Enterprise QA's skills themselves are sourced from this GitHub repository.

From the application workspace, preview the inventory or install a focused skill or the bundle:

```sh
npx skills add bharathbk07/enterprise-qa --list
npx skills add bharathbk07/enterprise-qa --skill qa-architect -a codex
npx skills add bharathbk07/enterprise-qa --skill '*' -a codex
```

Replace codex with the supported agent ID of your choice. Review the selected skills and permissions. This project-scoped route installs instructions, guides and bundled references only; it does not copy the executable recorder, Python helpers, portable agent definitions, or set up MCP providers. For the complete application-aware framework, follow the full setup below. Use the same checked-out release when combining both methods; conflicting custom edits are protected.

## Quick start

**Application knowledge graph:** [Seven specialist domains share one application graph](docs/APPLICATION-KNOWLEDGE.md), with scoped, evidence-linked claims and reuse across tasks.

**Start with a read-only readiness check:** `python3 scripts/doctor.py`. It distinguishes missing tools, recorder build/browser availability and unverified MCP/client discovery; it never installs components.

Prerequisites for this toolkit distribution: Git (or a downloaded source archive), Python 3.11+, Node.js 22+, npm and an approved application/test environment. Chromium and recorder dependencies are needed for browser recording, not merely for reading the skills.

```sh
git clone https://github.com/bharathbk07/enterprise-qa.git
cd enterprise-qa
python3 scripts/install.py --workspace "/path/to/application" --platforms cursor
```

The command previews the workspace files. Review the plan, then repeat with `--apply` to install approved definitions. Select only the platforms you need; `--platforms all` is also available. Installation copies owned files and refuses unapproved overwrites. It does not install npm packages or change global IDE settings. Without --playwright-loop it is the toolkit-definition phase and reports official Playwright setup pending. Include official planner/generator/healer initialization in the approved setup; --playwright-loop can additionally merge the reviewed local Playwright MCP configuration. See [Playwright agent setup](docs/PLAYWRIGHT-AGENTS.md).

To prepare and use the recorder, run from this repository:

```sh
cd recorder
npm ci --ignore-scripts
npx --no-install playwright install chromium
npm run build
npm run doctor
npm run record -- --workspace "/path/to/application" --app customer-portal --url "https://test.example.com" --privacy mask
```

Ask the user before missing-component installation/configuration when an agent executes these setup actions. Use a permitted test environment. Close every window in the launched session to finish. See [recorder guidance](docs/RECORDER.md) for plaintext evidence, opt-in saved profiles, resource budgets, resume and cleanup. Python may be named `python` or `py` on your system; use a Python 3.11+ interpreter.

### Try the knowledge graph before connecting a real application

From the toolkit root, choose a new empty output directory:

```sh
python3 examples/application_knowledge_smoke.py --output-dir ../eq-knowledge-demo
python3 scripts/application_knowledge.py --application-root ../eq-knowledge-demo query --node checkout --depth 2
```

This local synthetic exercise preserves a failed baseline and passing retest as independent records. It does not call an AI or external environment. Choose an output directory outside the repository when keeping evidence; never commit real application data.

## Typical agent requests

- Use qa-architect to assess this application and produce a scoped functional/nonfunctional quality plan.
- Use qa-stack-discovery to trace a critical request through frontend, API, data and infrastructure.
- Use qa-test-execution in native-runner mode to run selected existing unit/component/contract/integration tests; no manual flow index is required.
- Use qa-security, qa-accessibility or qa-resilience for a selected domain assessment.
- Use qa-solution-architecture to propose compatible remedies for these findings, with tradeoffs and validation.

- Use qa-orchestrate to record and document the checkout flow.
- Use qa-knowledge to summarize recording REC-ID for one combined review and create the illustrated flow document.
- Use qa-test-design to create cases for Checkout, FLOW-003.
- Use qa-test-execution to execute Checkout, 3 against the approved sandbox.
- Use qa-framework to inspect the entire framework and test-data wiring.
- Use qa-performance-engineering to plan a workload, correlate telemetry and investigate bottlenecks.
- Use qa-rca to investigate RUN-ID and prepare a fix proposal for approval.
- Use qa-mcp-appdynamics or qa-mcp-datadog for scoped monitoring evidence.
- Use qa-jmeter to inspect an existing JMX plan or analyze a selected JTL report.
- If tool/API access is unavailable, ask for a scoped query/command to run and paste the redacted results.

## Project structure

`skill-definition.json` catalogs the skills; `agent-manifest.json` maps roles to those skills. Both are portable catalogs, not native host runtime configuration. `skills/` and `agents/` contain focused definitions; `adapters/` contains client-specific exports; `contracts/` defines shared rules and data records; `recorder/` contains executable capture code; `integrations/` contains MCP setup guidance; `scripts/` contains install, synchronization and validation helpers.

Application artifacts belong in the tested workspace under `qa/<application-id>/`, not in the toolkit source. Keep credentials, raw production data and browser profiles out of Git and public issues. Recording's 25 MB budget applies to stored resource payloads, separately from screenshots/profile storage. Screenshot redaction and event coverage have documented limits.

## Development and verification

Use the [role handoff contract](contracts/WORKFLOW-HANDOFF.md) to keep selected stages, evidence and blockers consistent. The local handoff checker is not an execution engine or a host permission boundary. The repository CI runs the source, Python and real Chromium regression suites on macOS, Windows and Linux. CI status is reported separately from local verification.

After preparing recorder dependencies, run from the repository root:

```sh
python3 scripts/validate.py
python3 scripts/doctor.py
# For a real assessment artifact: python3 scripts/architecture_checks.py --record quality-plan.json
npm --prefix recorder run build
python3 -m unittest discover -s scripts -p 'test_*.py'
npm --prefix recorder test
```

The browser tests launch Chromium against a loopback-only fixture. Environments that disallow local sockets or process launch cannot run them without an appropriate execution environment. Keep generated references/adapters and owned checksums synchronized with `python3 scripts/sync_package.py` after intentional source changes. Review the diff before regenerating checksums; they are not publisher signatures or a security boundary.

## Documentation

- [Getting started](docs/GETTING-STARTED.md), [installation and updates](docs/INSTALLATION.md), [official Playwright agents](docs/PLAYWRIGHT-AGENTS.md), [recorder](docs/RECORDER.md)
- [Skills and agent index](docs/SKILLS.md), [application knowledge graph](docs/APPLICATION-KNOWLEDGE.md), [coordinator](docs/AGENT-COORDINATION.md)
- [Flow documents](docs/FLOW-DOCUMENT.md), [fewer-question interaction](docs/INTERACTION.md), [data model](contracts/DATA-MODEL.md)
- [Full-stack architect](docs/FULLSTACK-ARCHITECT.md), [architecture](docs/ARCHITECTURE.md), [engineering rules](contracts/ENGINEERING.md), [MCP setup](integrations/SETUP.md), [evidence fallback](contracts/EVIDENCE.md), [native execution](contracts/NATIVE-EXECUTION.md), [JMeter](docs/JMETER.md), [JMeter MCP integration](docs/JMETER-MCP.md)
- [Gap review](docs/GAP-REVIEW.md), [verification](verification.md), [changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md), [security reporting](SECURITY.md), [support](SUPPORT.md), [community conduct](CODE_OF_CONDUCT.md)

## Acknowledgements and license

See [credits](ACKNOWLEDGEMENTS.md) for the people, projects and documentation teams behind the integrations, including NaveenKumar Namachivayam and Feather Wand, Apache JMeter and the Playwright contributors.


MIT License. Copyright (c) 2026 Bharath Kumar M. See [LICENSE](LICENSE). License copies accompany independently installable skill/agent bundles. Third-party packages, browser binaries and hosted services retain their respective notices/terms; see [third-party notices](THIRD_PARTY_NOTICES.md).
