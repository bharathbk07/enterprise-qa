# JMeter MCP: use the existing JMeter engine

Enterprise QA orchestrates quality work; [JMeter MCP](https://github.com/bharathbk07/jmeter-mcp) exposes the installed JMeter application's capabilities. No second server, proxy, test engine, token entry or installer is added. Existing JMeter CLI workflows remain valid. JMeter MCP is built on Feather Wand; see that repository's acknowledgements and license.

## Connect once; inspect before changing anything

1. If the existing client already exposes JMeter MCP, use that connection; call `get_runtime_info` and discover actual tools. Do not reconnect or start a second session just to rediscover known information.
2. For the JMeter MCP JAR install process use its [JAR release](https://github.com/bharathbk07/jmeter-mcp/releases/tag/v0.16.0) and [connection guide](https://github.com/bharathbk07/jmeter-mcp/blob/main/docs/setup/CLIENT_CONNECTION.md). Open original JMeter, click its MCP icon, and approve the local pairing once for the initiated client session. Do not paste a token. Do not change another running server or existing configuration.
3. If the host cannot call MCP but can run Python locally, use the optional read-only adapter:

```sh
python scripts/jmeter_mcp.py --url http://127.0.0.1:7397/mcp
```

Use the actual URL shown in the JMeter toolbar. This checks standard MCP initialization, session header, advertised inventory, actual runtime version and owner mode. It does not open a JMX, run a test, start the server or alter client settings. The regular client only supports IPv4 loopback, standard HTTP /mcp, native session pairing, and JMeter 5.6.3/Java 21 with declared compatible bridge versions 0.14.1, 0.15.0 and 0.16.0. Native behavior is physically verified for the exact v0.16.0 JAR; older versions are compatibility-filtered, not newly tested. A cloud-only assistant cannot reach the owner's loopback; use authorized local execution or read-only artifact fallback.

The CLI closes the temporary session after one batch, so combine related reads in one invocation; use the already-connected native host for longer interactive work. Server denial/unavailable capability produces a blocked result, not a retry loop or an automatic standalone fallback. The advanced developer standalone mode explicitly uses a private POSIX token file provided by an already-running trusted standalone process; do not ask a normal GUI user to create or paste a token.

## Batch related read operations

Prepare a request file (see example request at package root `examples/jmeter-mcp-read.json`) with only the selected work. For file-based operations, pass the actual local artifact root matching the server's configured JMeter MCP workspace. A file must be within that root; there is no automatic path guessing, arbitrary filesystem transfer or external HTTP target. The server independently enforces its workspace, so a successful local path check does not prove the server is using the same root. Obtain the workspace path from existing configuration or the actual plugin UI before asking.

```sh
python scripts/jmeter_mcp.py --url http://127.0.0.1:7397/mcp \
  --artifact-root "/approved/JMeter-MCP-Workspace" \
  --request examples/jmeter-mcp-read.json
```

The example uses fixture names; select the real authorized artifact before invoking it. A single batch may include up to 12 allowlisted read operations. Every selected tool must advertise readOnlyHint and match its discovered schema; unknown operations, invalid arguments, outside paths or wrong owner/runtime block before effects. No remote hosts, redirects, environment proxies, arbitrary mutations, session/token output or retries are supported. Keep potentially sensitive result names scoped to the local workspace; review before sharing.

Read-only tools include runtime/tree, saved-plan validation, variable dependencies, closed-workload sizing, population/maintenance previews, CSV validation, preflight, execution/recording status, JTL analysis/baseline and SLA evaluation. Partial batches retain previously observed results and indicate the first blocked operation. Static correlation hints are not proof of dynamic correctness; use fresh-session replay and business assertions when approved.

## Use the native MCP for edits and execution

Do not duplicate JMeter's capabilities in Enterprise QA. Where available, the host's native MCP can use the actual tools (discover first):

- Script creation/maintenance: validate/preview, import trusted plan, add/rename/move/modify elements, save. For native open/edit inspect the live tree/instance/revision; preserve unsaved work. For offline changes prefer digest-bound preview and a new output JMX. Existing JMeter native approval remains in place.
- Recording/correlation/data: isolated browser recording or HAR conversion, fresh-session comparison, variable extraction and CSV validation. Keep transaction-parent hierarchy and request-level assertion/extractor scope. Never imply a file parsed from disk is open in the GUI.
- Workload and testing: use calculation/population preview, then approved run preflight and runner-specific stop controls. Native approved run tools or non-GUI CLI execute the exact requested profile only. A planned load is not a launched run.
- Reporting and cluster: use observed result/worker inventory, JTL analysis, explicit parent labels vs HTTP labels, baseline/SLA and dashboard generation. Central cluster controls require qualified topology, data/plugin parity and approved workload; independent remote workers remain unqualified.

The read adapter intentionally refuses mutation/execute tools, even if a server advertises an incorrect read hint. Native write/run operations require the actual host connection and concrete existing approval, not a local token or fabricated approval receipt. If the native host cannot execute the validated operation, prepare the permitted CLI or draft and report the blocker instead of opening another approval loop.

## Common user requests

- Review a current JMeter script: use the current connected tree snapshot and/or saved-plan validation as selected; do not reopen the plan unless asked.
- Prepare two journeys with a 70/30 load: use existing flow evidence, parent transaction controllers and request-specific assertions/extractors, preview the population split against the selected plan. Prepare a draft without asking for every sampler; exact live load needs its own approved profile.
- Investigate failures: locate the selected JTL and separate parent transaction samples from HTTP requests before evaluating the SLA or baseline. Only ask for a missing essential artifact if no authorized evidence exists.
- Master/worker setup: discover existing cluster tools and inventory, prepare an exact offline configuration and review plugin/data/clock parity. Do not claim independent host reachability or launch a load from a template.

## Actual evidence

The optional developer smoke fixture at package root `examples/jmeter_mcp_smoke.py` runs a disposable stock JMeter GUI and two bounded synthetic local CLI runs; it requires an explicitly selected trusted source checkout of JMeter MCP, clean JMeter/JDK and exact released outer JAR (no downloads). Its guarded Java fixture makes a synthetic consent choice only in that disposable GUI. Do not use this test fixture with a real user plan or active application.

```sh
python examples/jmeter_mcp_smoke.py \
  --jmeter-mcp-source "/path/to/jmeter-mcp" \
  --jmeter-home "/path/to/clean/apache-jmeter-5.6.3" \
  --java-home "/path/to/jdk21/Contents/Home" \
  --plugin-jar "/path/to/jmeter-mcp-0.16.0.jar" \
  --evidence "/new/path/jmeter-mcp-smoke.json"
```

On Apple Silicon macOS the exact released v0.16.0 JAR exposed 85 tools and paired using one native session without a token. Nine read operations passed, before/after GUI tree and revision were identical, and session deletion succeeded. Two one-user, one-iteration CLI tests generated exactly two local HTTP requests: one passing response assertion and one deliberate failed assertion on HTTP 200. Explicit labels isolated one HTTP sample per run and one business parent transaction per SLA check. The first SLA passed and the second failed. The workload calculation returned 50 VUs for 10 TPS at five seconds per cycle. These are tiny synthetic correctness cases, not a performance benchmark.

See qualification evidence at package root `docs/jmeter-mcp-v04-evidence.json` and `verification.md` in the package root. Native mutation/run controls are existing JMeter MCP capabilities, not newly qualified via this optional adapter. Live production telemetry, remote workers and non-Mac physical GUI pairing remain untested for this integration.
