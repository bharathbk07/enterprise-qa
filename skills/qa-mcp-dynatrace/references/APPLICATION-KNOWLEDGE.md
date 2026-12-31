# Shared application knowledge graph

One existing application registry, one optional graph (`qa/<application-id>/knowledge-graph.json`), many specialist domains. This is a local knowledge index, not a new agent runtime, vector service, database server or replacement for `knowledge.md` and native evidence. It captures what is known, where it was observed, which revision it applies to and what remains uncertain. Installation and read-only queries never create a graph. Keep all sensitive payloads, credentials and raw customer data out of proposals. File contents are not embedded; source paths are relative to the application root and fingerprints detect changed/missing evidence. Redact before submitting; a fingerprint is not proof of authenticity.

## Discover → link → reuse

1. Resolve the existing `application.json` identity; inspect current repository, confirmed environment, relevant artifacts and existing graph first. Never merge applications merely because they share a service name.
2. Query the relevant node and exact environment/revision. A graph entry is not current merely because it exists. Treat candidate/assumed/changed evidence or conflicting claims as uncertain; recheck only what affects the task. Do not convert an old approval into authority.
3. Select only the matching specialist group(s). Role-specific outputs remain the authoritative records. Specialists return redacted node/claim proposals with source references; qa-knowledge owns the single graph writer. Use stable internal IDs, not URL paths or credentials, and reuse nodes. Do not ask about discoverable facts. A node's label is descriptive, not evidence.
4. Preview a batch then explicitly apply the same batch. Supply the preview result graph_digest when applying; a changed proposal or evidence requires a new preview. The base graph digest prevents stale cooperating writers; claims are append-only, including contradicted results. Retest on another revision adds claims, never turns a failure into a pass. The lock prevents cooperating concurrent writes (if a crash leaves it, inspect the writer before manually clearing it).
5. Report what is known, source scope, missing evidence and one next useful step. Keep human summaries and native run records unchanged. No real test/remote calls are performed by the graph.

## Node and claim format

Node types include application, environment, role, journey, step, screen, endpoint, service, dependency, data-entity, business-rule, requirement, test-case, test-run, metric, signal, defect, hypothesis, fix, decision, artifact. A node has `id`, `type`, `label`. A claim has `subject`, `predicate`, exactly one `object` node or bounded `value` text, `environment`, `revision`, `state` (observed, user-confirmed, validated, assumed, suspected), `source_role`, UTC `observed_at`, and `evidence` (relative paths; up to eight). Observed/validated/user-confirmed claims require nonempty evidence; assumed/suspected may lack evidence. Typed edges include `contains`, `calls`, `depends-on`, `covers`, `exercises`, `observed-in`, `affects`, `addresses`, `retests`, `supports`, `contradicts`. Literal predicates are stable identifiers. Multiple literal values in identical scope are flagged for review, not silently resolved. Distinct revisions/environments are not conflicts. Neither a relation nor a text claim certifies a business assertion.

```sh
python3 scripts/application_knowledge.py --application-root qa/<application-id> status
python3 scripts/application_knowledge.py --application-root qa/<application-id> query --node checkout --environment test --revision <revision> --depth 2
python3 scripts/application_knowledge.py --application-root qa/<application-id> update --batch proposed.json
python3 scripts/application_knowledge.py --application-root qa/<application-id> update --batch proposed.json --apply --expected-preview-digest <graph_digest-from-preview>
```

Batch: `application_id`, `expected_graph_digest` (status output), `nodes`, `claims`. Read-only query reports evidence freshness and possible conflicts. Only the selected scope is reusable; omitting scope is an inventory across history, not a current truth view. The graph has finite limits, and exact source file integrity is checked on query. No secret detector or cryptographic signing is claimed. Use scoped agents' evidence checks and normal approval boundaries. See package `docs/APPLICATION-KNOWLEDGE.md` for runnable fixture.
