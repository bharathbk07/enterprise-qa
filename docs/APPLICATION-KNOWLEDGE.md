# Application knowledge: what the agents know

The 37 existing agents and skills are grouped into seven domains, all linked to the same application identity and evidence. They do not each maintain separate copies of the application. `contracts/knowledge-domains.json` is the role/skill grouping; `contracts/APPLICATION-KNOWLEDGE.md` defines the node and evidence contract.

| Domain | What it learns |
|---|---|
| Coordination | Application identity, scope, decisions and unresolved work |
| Application discovery | Architecture, journeys, endpoints, services, entities, dependencies |
| Functional quality | Requirements, test coverage, assertions and native test outcomes |
| Performance engineering | Workload, latency, throughput, bottlenecks and retests |
| Observability | Telemetry sources, metrics, dependencies and correlated signals |
| Risk and assurance | Security, accessibility, resilience and data-quality findings |
| Failure and change | Defects, hypotheses, fixes, separate retests and issue references |

Example: `checkout → calls → pricing-service → observed-in → baseline-run`, with separate test, defect and fix nodes and a retest on its new revision. A later agent starts with the relevant graph neighborhood rather than re-running discovery. The original failed run is still a failure. An uncertain cause stays a hypothesis. The graph is an evidence index; native reports and application knowledge.md remain authoritative.

## Try it locally

```sh
python3 examples/application_knowledge_smoke.py --output-dir /tmp/eq-knowledge-demo
python3 scripts/application_knowledge.py --application-root /tmp/eq-knowledge-demo query --node checkout --depth 2
```

The smoke runs the existing synthetic cart fixture and indexes its actual evidence. It does not connect to external services, an AI model or production. To use with your own app, create or reuse its normal `application.json`, run `status`, propose only sourced redacted information, preview, and apply with the current digest. Query by environment/revision before reuse. The grouping does not register native subagents or demonstrate live LLM adherence. See [contract](../contracts/APPLICATION-KNOWLEDGE.md) for fields, bounds and CLI.

## Verified synthetic evidence

[Actual smoke output](application-knowledge-demo-evidence.json): 8 nodes and 10 evidence-linked claims. The baseline failed 1 of 2 selected real unit tests, while the changed revision passed both. Scoped retrieval preserved both outcomes and verified the file fingerprints.

```mermaid
flowchart LR
  C[Checkout journey] --> P[Pricing service]
  T[Quantity test] --> R[Quantity business rule]
  P --> B[Baseline: 1 pass / 1 fail]
  D[Quantity defect] --> P
  F[Fix] --> D
  P --> N[Retest: 2 pass / 0 fail]
  N -. separate revised retest .-> B
```

The diagram illustrates the actual fixture relationships, not a claim of production discovery or a new live test.

For functional regression selection and manual/automation coverage, see [functional lifecycle](FUNCTIONAL-TESTING.md). Apply requires the exact preview result digest; any changed proposal or evidence requires a new preview.
