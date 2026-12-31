# Skills and agents: choose the right specialist

37 skills and 37 roles, organized into seven application-knowledge domains. A skill is a reusable instruction set; a role is a specialist using it. Neither is a standalone service. Use the selected specialist directly for a narrow task, or qa-architect / qa-orchestrate for coordinated work.

Start with [setup](GETTING-STARTED.md), then inspect the [application knowledge graph](APPLICATION-KNOWLEDGE.md). Existing records are the inputs, not a mandatory questionnaire. Every guide has an example prompt, expected deliverable, handoff, decision boundary and proposed knowledge contribution. Examples are illustrative, not execution receipts.

## Coordination and application knowledge

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-orchestrate](../skills/qa-orchestrate/README.md) | `qa-orchestrate` | Coordinate a requested QA workflow across recording, knowledge, tests, automation, performance and reporting without loading unrelated stages. |
| [qa-setup](../skills/qa-setup/README.md) | `qa-setup` | Inspect QA prerequisites and install approved missing skill, agent, browser and recorder components in the selected workspace. |
| [qa-knowledge](../skills/qa-knowledge/README.md) | `qa-knowledge` | Maintain reusable application/work knowledge with few questions, resume the same work in place, and document recorded flows with confirmed names and screenshots. |
| [qa-reporting](../skills/qa-reporting/README.md) | `qa-reporting` | Produce an engineering report from evidenced QA analysis with coverage, defects, thresholds and prioritized recommendations. |
| [qa-architect](../skills/qa-architect/README.md) | `qa-architect` | Coordinate full-stack functional and nonfunctional quality architecture, testing, defect investigation, RCA and evidence-backed enterprise solutions. |

## Application discovery and architecture

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-stack-discovery](../skills/qa-stack-discovery/README.md) | `qa-stack-discovery` | Map an existing frontend, API/service, data, integration and infrastructure stack with implementation evidence and deployment uncertainty. |
| [qa-functional-architecture](../skills/qa-functional-architecture/README.md) | `qa-functional-architecture` | Design full-stack functional quality strategy and trace business rules, state transitions, API contracts and data invariants to tests and reproducible defects. |
| [qa-solution-architecture](../skills/qa-solution-architecture/README.md) | `qa-solution-architecture` | Propose compatible enterprise solutions and justified redesign options with measurable quality goals, tradeoffs, delivery stages and rollback plans. |
| [qa-playwright](../skills/qa-playwright/README.md) | `qa-browser` | Operate browser/API tests using dedicated spawned Playwright browsers and inspect API traffic. |
| [qa-recording](../skills/qa-recording/README.md) | `qa-recording` | Record human flows in a dedicated spawned Chromium browser with step screenshots, console/network evidence and bounded file resources until the last window closes. |
| [qa-framework](../skills/qa-framework/README.md) | `qa-framework` | Inspect an entire existing automation framework and document architecture, data flow and CI without changing implementation. |

## Functional testing

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-test-design](../skills/qa-test-design/README.md) | `qa-test-design` | Create evidence-linked, risk-based versioned manual UI/API test scenarios for selected business flows and schema constraints. |
| [qa-test-execution](../skills/qa-test-execution/README.md) | `qa-test-execution` | Execute selected manual UI/API cases or existing native unit, component, contract, integration and end-to-end tests with truthful evidence and separate provenance. |
| [qa-automation](../skills/qa-automation/README.md) | `qa-automation` | Create or update a local automation framework for selected flows after manual execution evidence or an explicit prerequisite override. |
| [qa-analysis](../skills/qa-analysis/README.md) | `qa-analysis` | Analyze functional and performance test evidence and score likely failure causes independently from severity. |

## Performance engineering

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-engineering](../skills/qa-engineering/README.md) | `qa-engineering` | Route performance engineering and RCA/fix requests to focused specialists and product-specific MCP roles. |
| [qa-performance](../skills/qa-performance/README.md) | `qa-performance` | Create or update k6/JMeter performance scripts and execute only a confirmed load profile for selected application flows. |
| [qa-performance-engineering](../skills/qa-performance-engineering/README.md) | `qa-performance-engineering` | Coordinate full performance engineering from SLO/workload design through monitoring, bottlenecks, tuning proposals and retesting. |
| [qa-workload-model](../skills/qa-workload-model/README.md) | `qa-workload-model` | Define realistic performance workloads, documented SLO targets and comparable baseline criteria before load execution. |
| [qa-bottleneck-analysis](../skills/qa-bottleneck-analysis/README.md) | `qa-bottleneck-analysis` | Diagnose latency, saturation, capacity and scalability bottlenecks using correlated workload and system evidence. |
| [qa-performance-retest](../skills/qa-performance-retest/README.md) | `qa-performance-retest` | Plan and evaluate regression/performance retests of approved fixes against comparable baselines and stability criteria. |
| [qa-jmeter](../skills/qa-jmeter/README.md) | `qa-jmeter` | Inspect, create or update JMeter JMX plans, prepare approved CLI load runs and assess JTL/dashboard evidence without migrating existing tools. |
| [qa-mcp-neoload](../skills/qa-mcp-neoload/README.md) | `qa-mcp-neoload` | Discover NeoLoad Web MCP actions and read results or execute an explicitly approved NeoLoad run profile. |

## Observability

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-telemetry-correlation](../skills/qa-telemetry-correlation/README.md) | `qa-telemetry-correlation` | Align test/incident runs with bounded logs, traces and metrics across products while reporting missing links and clock uncertainty. |
| [qa-mcp-splunk](../skills/qa-mcp-splunk/README.md) | `qa-mcp-splunk` | Discover approved Splunk MCP capabilities and retrieve bounded environment-scoped log/search evidence for performance or RCA. |
| [qa-mcp-dynatrace](../skills/qa-mcp-dynatrace/README.md) | `qa-mcp-dynatrace` | Discover Dynatrace MCP tools and retrieve bounded DQL, entity, problem, metric and trace evidence for engineering investigations. |
| [qa-mcp-appdynamics](../skills/qa-mcp-appdynamics/README.md) | `qa-mcp-appdynamics` | Investigate AppDynamics application, transaction, snapshot and metric evidence through discovered MCP tools or scoped official API/export fallbacks. |
| [qa-mcp-datadog](../skills/qa-mcp-datadog/README.md) | `qa-mcp-datadog` | Investigate Datadog APM, logs and metrics through the observability MCP server or scoped official API/export fallbacks. |

## Security, accessibility, resilience and data quality

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-security](../skills/qa-security/README.md) | `qa-security` | Review full-stack threat boundaries and security controls, plan scoped verification and report reproducible vulnerabilities with remediation evidence. |
| [qa-accessibility](../skills/qa-accessibility/README.md) | `qa-accessibility` | Assess web accessibility through scoped automated and manual checks, evidence-linked criteria and practical frontend remediation plans. |
| [qa-resilience](../skills/qa-resilience/README.md) | `qa-resilience` | Assess service and infrastructure resilience, failure handling and recoverability using measurable reliability objectives and scoped test plans. |
| [qa-data-quality](../skills/qa-data-quality/README.md) | `qa-data-quality` | Assess database, cache, queue and event correctness, consistency, isolation and migration risks with evidence-backed tests and remediation plans. |

## Root cause, fixes and publication

| Skill guide | Agent role | Purpose |
|---|---|---|
| [qa-rca](../skills/qa-rca/README.md) | `qa-rca` | Investigate QA failures and production incidents, establish causal mechanisms and distinguish suspected/probable/confirmed causes. |
| [qa-fix-proposal](../skills/qa-fix-proposal/README.md) | `qa-fix-proposal` | Prepare an evidence-backed code/configuration fix or tuning proposal with reviewable patch, rollback and validation before implementation approval. |
| [qa-fix-implementation](../skills/qa-fix-implementation/README.md) | `qa-fix-implementation` | Apply only an explicitly approved RCA/tuning proposal, validate the change and prepare a comparable retest without automatic deployment. |
| [qa-mcp-jira](../skills/qa-mcp-jira/README.md) | `qa-mcp-jira` | Prepare and, after explicit approval, create/update evidence-linked Jira issues using discovered project metadata and duplicate checks. |
| [qa-mcp-confluence](../skills/qa-mcp-confluence/README.md) | `qa-mcp-confluence` | Prepare application knowledge, performance/RCA documents and runbooks, then publish version-aware Confluence changes after explicit approval. |

## What is verified

See [repository verification](../verification.md) for executable tests, [workflow evidence](AGENT-COORDINATION.md) for the local fixture, and [JMeter MCP](JMETER-MCP.md) for exact native read-only qualification. Provider-specific guidance is not proof of a live vendor connection. Real AI behavior varies by host/model; neither file installation nor a deterministic checker proves agent adherence.
