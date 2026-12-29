# Evidence-linked role handoff

Use for multi-stage work, execution, consequential changes, or when another role needs to resume. Do not create records for ordinary one-off explanatory answers. Keep the canonical application and work identity, selected stage, revision, environment and task objective. A plan, a successful tool call and a validated business outcome are different things.

## Make the next action concrete

- Resolve current tool availability through the host before routing. Prefer the existing approved runner/connector. If no specialist delegation exists, perform only the relevant role sequentially; never fabricate agent completion.
- Read the existing work note and artifacts first. Input scope, expected evidence, acceptance criteria, limits and permissions belong in the handoff. Agents should return the actual operation/report location, skipped and failed items, remaining uncertainties and next executable action.
- Before executing, inspect the actual selected command/tool schema and targets. Maintain first failures, do not silently retry an uncertain mutation, and distinguish read-only inspection from changing the GUI/application or starting load. Reuse real scoped approval references; this record itself cannot authorize an action.
- Stop only the affected stage on missing critical scope, unavailable capability, invalid preflight or uncertain external outcome. Continue unrelated safe work. Specialists send unresolved decisions to the coordinator, not fresh user questionnaires. On resume verify the environment, revision, artifacts and running state before any repeated operation.
- No stage becomes complete just because a plan exists or an agent claims success. A completed planning stage is not a completed run. Reference actual output and provenance.

## Local record

Store optional handoffs at `qa/<application-id>/workflows/<work-id>/<stage-id>.json`; link them from the existing work note or workflow. Fields: schema_version 1.0, application_id, environment, revision, work_id, stage_id, role, objective, updated_at (timezone-aware), activity (plan/inspect/execute/analyze/modify/publish), status (planned/in-progress/complete/failed/blocked/not-executed), inputs and outputs arrays of {path, provenance}, blockers array. Path is relative to the application artifact root; provenance observed/user-reported/synthetic/assumed/missing.

For active execute/modify/publish stages use effect_scope local-read-only/local-fixture/approved-external-effect/approved-local-mutation as appropriate; approved scopes link an actual authorization_reference. A completed execution needs observed or synthetic evidence; identify synthetic scenarios explicitly. User-run evidence may be analyzed or inspected, not presented as direct execution. Blocked, failed and not-executed stages require a reason.

```sh
python scripts/workflow_checks.py --record handoff.json --application-root qa/my-app
```

Exit 2 means structural/path errors. This is not a scheduler, a sandbox, an evidence signature or a host approval interceptor. Apply the actual authorization and runner-specific checks before any effect; use native_run_checks.py, engineering_checks.py, evidence_checks.py and check_gate.py for their respective records.

For a resumable coordination state, agent_workflow.py selects an explicit request graph and validates matching stage/role/environment/revision and dependencies. Output references may specify kind native-run for its designated native execution stage. The coordinator binds bounded output file fingerprints and verifies them on resume. Failed or completed receipts cannot be overwritten; blocked stages resume only with changed evidence. Use a new linked work/revision for a retest after a code change. See package-root docs/AGENT-COORDINATION.md.
