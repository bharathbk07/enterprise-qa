# Stronger agent coordination

Enterprise QA's 37 roles remain focused specialists, not 37 mandatory sequential agents. Operational briefs describe each role's actual inputs, measurable deliverable, decision boundary and handoff. The coordinator discovers existing tools and artifacts, chooses only the requested workflow, and uses the role brief rather than asking the user a fixed intake list.

## How it works

```mermaid
flowchart LR
    A[User request and existing context] --> B[Select explicit intent and scope]
    B --> C[Coordinator plans selected roles]
    C --> D[Ready specialist checks scope and acts]
    D --> E[Observed handoff with source artifacts]
    E --> F{Evidence and stage consistency}
    F -->|Valid| C
    F -->|Blocked or failed| G[Preserve reason and unaffected work]
    G --> C
    C --> H[Evidence-linked decision report]
```

The deterministic helper **does not invoke an LLM or execute external operations**. Existing host agents choose the intent and use their available approved tools. It verifies role/dependency consistency, selected scope, version, evidence paths and bounded output digests. It does not grant permission or prove a source report was truthful. The current host still owns real approval checks and execution.

| User request | Selected workflow | What does not happen |
|---|---|---|
| Review a repository | framework inspection → architecture plan → report | no recording, app load or automatic installation |
| Run selected native tests | discover existing runner → execute → analyze → report | no manual-flow prerequisites |
| Prepare a JMeter plan | inspect → workload estimate → JMX preview → report | no native plan open/edit or load launch |
| Run approved workload | workload → preflight → run → telemetry → analysis → report | blocked preflight never triggers load |
| Investigate a failed test | result analysis + bounded telemetry → RCA → report | missing telemetry does not halt available evidence |
| Assess selected quality areas | discovery → selected domains → scoped plan | no automatic scans or all-domain requirement |
| Fix and retest | proposal → approved change → separate revised retest plan | no overwriting the original failed execution |

## Use from the application workspace

Prepare a request JSON with application_id, environment, revision, work_id, objective, supported intent, scope, capability statuses from actual discovery, and domains/destination when relevant. Safe scopes are offline-artifact, local-fixture, authorized-test, production-readonly. Unknown capabilities are discovered, not converted into questions. No production-readonly/offline scope can claim an active execute/modify/publish step.

```json
{
  "application_id": "synthetic-cart",
  "environment": "isolated-local-fixture",
  "revision": "fixture-revision",
  "work_id": "WORK-101",
  "objective": "Run the existing selected local pricing tests",
  "intent": "native-tests",
  "scope": "local-fixture",
  "capabilities": {"workspace": "available", "runner": "unknown"}
}
```

With your installed package or source checkout:

```sh
python scripts/agent_workflow.py plan --request request.json --output state-001.json
python scripts/agent_workflow.py next --state state-001.json --application-root qa/synthetic-cart
python scripts/agent_workflow.py record --state state-001.json --handoff stage-receipt.json \
  --application-root qa/synthetic-cart --output state-002.json
python scripts/workflow_report.py --state state-002.json --application-root qa/synthetic-cart \
  --output report.html
```

The handoff fields are in [workflow handoff contract](../contracts/WORKFLOW-HANDOFF.md). Use the exact role/activity/objective and work identity returned by next. A required approval is a request to verify existing scoped human authorization, not permission to prompt on every call. For native runner receipts include output kind native-run; the actual record is normalized and validated against its evidence, scope and result. The tool validates source-linked output fingerprints (bounded to 64 MiB per receipt; use a summary with source link for larger raw data), rejects stale or inconsistent results and preserves failures. A blocked item can resume only with new evidence/reconciliation; a changed application revision or retest is a separate linked work. Output uses exclusive new files rather than overwriting prior workflow state. If any stage fails, dependent stages are visibly blocked; other ready/after-only analysis can continue.

## Tested local example

Run the isolated fixture (requires only Python 3.11+):

```sh
python examples/agent_workflow_smoke.py --output-dir "/existing-parent/new-demo-directory"
```

The fixture creates a new toy cart, runs two real unittest cases on a deliberately faulty quantity formula, records the actual failing result, applies a one-line fix within only the fixture, then runs the identical tests on the new revision. Baseline and retest are both preserved. Observed first run: **1 passed, 1 failed**; observed retest: **2 passed, 0 failed**. This validates workflow evidence and regression plumbing, not an actual proprietary application's quality or an LLM's reasoning.

- [Baseline HTML](agent-workflow-baseline.html) · [Retest HTML](agent-workflow-retest.html) · [Actual synthetic result summary](agent-workflow-demo-evidence.json).
- Screenshot of the failing baseline (rendered from actual fixture output):

![Failed synthetic baseline with actual native outcomes](media/agent-workflow-baseline.png)

- Screenshot of the passing revised retest (original failure preserved):

![Passing synthetic retest with separate revision and observed result](media/agent-workflow-retest.png)

The rendered reports distinguish completed coordination stages from actual test outcomes. They show test denominators, failure reason, evidence paths and fingerprints. Final release decisions and cross-tool causal conclusions require applicable validated criteria beyond workflow completion.

## First-launch planning intent

Use intent first-launch when the application has no NFRs/business documentation or prior production history. Stages discover, establish knowledge, draft functional and workload plans, assess release risk, assemble readiness and report. Each remains inspect/analyze/plan only; blocked discovery does not invalidate safe independent work. See [first-launch guide](FIRST-LAUNCH.md) and [contract](../contracts/FIRST-LAUNCH.md).
