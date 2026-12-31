# Verification performed

Verified on macOS ARM64 on 14 October 2026 with Node.js 25.9.0, Playwright 1.64.0 and TypeScript 5.9.3, using an existing cached Chromium installation. Only package-local npm dependencies were installed; no IDE, global tooling or application workspace was configured.

- TypeScript strict compilation: passed.
- Recorder tests: 4 passed. Concurrency-safe aggregate budget; conservative secret filtering; real Chromium action/screenshots/API/console capture across frames and popups; finalization after the last page closes; upload/download evidence in plaintext mode; profile persistence/resume with explicit opt-in.
- Python contract/installer/cleanup tests: 10 passed. Current flow and case versions, distinct cases, evidence presence, blocked/automated exclusion, scoped overrides, ambiguous selection, changed-file conflicts, workspace symlink boundary, cleanup preview/deletion scope and dependent-profile preservation.
- Package validator: passed for 12 skill definitions, 12 agent roles, JSON files and reference consistency. The bundled skill-creator quick_validate.py was attempted but could not run because PyYAML is absent in both available Python environments; the package's dependency-free validator checks the emitted scalar frontmatter, names/descriptions, placeholders and references instead. This is not a claim that the bundled validator passed.
- npm doctor: found compatible Chromium and local Node/Playwright.
- Browser integration tests ran against a loopback-only HTTP fixture. The sandbox blocked local sockets initially; the same tests passed with approved execution outside the sandbox. No live application or production performance traffic was exercised.

Not yet verified: Windows/Linux runtime behavior; native discovery/delegation in each IDE or ChatGPT/Antigravity account; third-party application edge cases; CAPTCHA/MFA; native dialogs/closed shadow roots/canvas gestures; universally complete screenshot redaction. The headless tests validate recorder mechanics; a real user demonstration uses headed Chromium and needs application-specific acceptance checks. Fast navigation/closure can produce explicit screenshot gaps. See docs/RECORDER.md.

The downstream stages are focused agent procedures, not a fully autonomous executable pipeline. Portable manifests describe routing, not native host enforcement. The two-case helper checks local evidence; explicit approval and behavior still depend on the selected host following the skill instructions.

# Extension verification — 15 October 2026

Package v0.2.0 adds 14 focused skills/roles for a total of 26: engineering routing, full performance lifecycle, workload modeling, telemetry correlation, bottleneck analysis, retesting, RCA, fix proposal, approved implementation and five product-specific MCP specialists.

Local validation after extension:

- Strict TypeScript compilation passed.
- Six recorder tests passed against real local Chromium/loopback fixtures, including all prior capture tests plus page-payload allowlisting/masked resource protection and pre-write symlink boundary. The profile/stop test now asserts explicit-stop is preserved.
- Twenty-four Python tests passed: original contract/install/cleanup coverage plus strict versions/indexes/path boundaries, confirmation evidence standard, explicit query budgets, workload unit checks, content/scope-bound approval, patch byte verification, source allowlists, managed updates/user edits and active-recorder cleanup refusal.
- Package integrity checks passed for 26 skills/roles, all three generated native agent adapter sets, MCP JSON/TOML template syntax, linked references and owned source checksums. These checks do not certify a client's runtime schema or live authentication.
- Gap-review canvas source passed TypeScript checking against the installed canvas SDK declarations. Its figures describe this source review, not performance measurements or production incidents.

No live Splunk, Dynatrace, NeoLoad, Jira or Confluence queries/writes, load launches or application fixes/deployments were performed. Official vendor/client documentation was checked for connector setup; draft templates still require target edition/version/region, tenant authentication and bounded read acceptance. The app plugin search found an Atlassian option; that discovery is not a connection receipt. No active IDE/MCP configuration was changed.

Remaining larger gaps are tracked individually in docs/GAP-REVIEW.md and docs/gap-review.json. Most important: approval enforcement outside agent instructions, application-specific screenshot redaction, hard memory/disk quotas, crash/atomic-write recovery, and cross-client/platform/live connector acceptance. The original bundled PyYAML-based skill validator remains unavailable; the dependency-free emitted-format validator is the one used, as previously disclosed.

# Dedicated browser policy update — 15 October 2026

Package v0.2.1 requires dedicated QA-owned spawned browsers for recording/UI execution across all skills, agents and generated adapters. Removed integrated-browser execution fallbacks and added explicit blocked behavior, profile ownership/consent and session evidence requirements to both core catalogs. Direct API/protocol checks and result analysis remain browser-independent. The recorder runtime is unchanged: it already uses Playwright chromium.launch/launchPersistentContext. This update changes instructions/metadata/documentation, not active IDE/MCP configuration or runtime enforcement hooks. Package integrity and existing contract/installer tests were rerun for this update; the six recorder tests reported above belong to the prior runtime validation and were not rerun for this instructions-only change.

# Flow naming and illustrated documents — 15 October 2026

Package v0.2.2 updates the shared contract, recording/knowledge/orchestration skills and agents, catalogs, generated adapters and documentation to require user-supplied/confirmed flow names and manual flow documents with actual step screenshots embedded. Added a focused flow-document reference, versioned asset-copy/provenance rules and explicit missing-image handling. Dedicated spawned-browser policy remains intact. This instructions-only change does not create a real application flow document without a user demonstration and business clarification; recorder runtime is unchanged. Package integrity validation was rerun after synchronization.

# Fewer-question interaction update — 15 October 2026

Package v0.2.3 replaces mandatory per-step questioning and separate completion/name prompts with one combined flow review. Minor uncertainties are grouped; only essential ambiguities or required approvals lead to additional questions. Added explicitly confirmed nonsecret preference reuse with scope/provenance/freshness and no implicit authorization. Updated all agent prompts and generated adapters, shared/engineering contracts, source guidance and recorder's next-step message. Recorder capture mechanics are unchanged. Package integrity checks and TypeScript compilation were rerun; no new runtime/user-acceptance tests are claimed for this guidance update.

# Open-source documentation update — 15 October 2026

Package v0.2.4 adds the user-selected MIT License with copyright holder Bharath Kumar M, public repository documentation, contribution/support/security/conduct guidance and GitHub issue/PR templates. Canonical license copies are included with independently installed skill/agent bundles and in the source allowlist. Recorder package/lockfile metadata identifies MIT without changing dependency licenses or runtime code. Local Finder metadata was removed from the worktree and ignore patterns were extended. No GitHub settings, CI pipelines, commits, tags, releases or remote content were changed by preparing these files. For this documentation/metadata update, package integrity validation and 24 existing Python tests passed. Public-document links, issue-form YAML, npm lockfile/license consistency and license propagation through a temporary three-platform installation were checked. Prior recorder browser-test results above remain historical; the browser suite was not rerun for this metadata/documentation change.


# Official Playwright agent setup — 15 October 2026

Package v0.2.5 makes the upstream planner, generator and healer a required QA setup stage. The protected initializer uses an inspected local Playwright CLI and stages generated files before a reviewed apply; the combined toolkit installer can perform both stages. Source changes do not configure this repository's IDE or start an MCP server.

- Thirty-three Python tests passed, including real Playwright 1.64.0 generation for VS Code, Claude Code and Codex; valid Codex TOML; preview without workspace writes; upstream license/notice propagation; unrelated MCP setting preservation; existing server/user-edited agent conflicts; reference-only output; workspace path boundaries; and combined installation/conflict handling.
- Package integrity validation passed for 26 skills, 26 roles, synchronized native toolkit adapters and owned distribution checksums. Git whitespace checks passed.
- Generated upstream CI workflows, application seed tests and specs are excluded from installation. No application framework or CI pipeline was changed. No dependency download, browser session, live application test, MCP server connection or native-client discovery was exercised for this update. Existing recorder browser-test results above remain historical.

Official native output is verified at generation time for the three named loops. Cursor/Antigravity use explicitly inactive reference output until their native support is verified; ChatGPT without local access receives local setup instructions. Client acceptance, dedicated-browser ownership and application fixtures/configuration must be checked before first test-agent execution. Regenerate managed upstream definitions after Playwright upgrades, preserving local edits and the QA execution boundaries.


# Reliability and product specialists — 17 October 2026

Package v0.2.6 adds AppDynamics, Datadog and JMeter specialists for a total of 29 skills/roles. Official sources for those products and Splunk, Dynatrace and NeoLoad were reviewed; product source/version dates and live acceptance limits are recorded in integrations/catalog.json and the product references. The historical 15 October gap review is retained with a dated eight-finding follow-up and implementation statuses.

- Forty-five Python tests passed: 33 existing checks plus 12 new synthetic normalized-response/readiness tests. Cases include all six selected products, missing/denied/expired access, throttling within remaining budgets, partial/empty/pasted results, malformed metadata, uncertain launch/write reconciliation, profile changes and missing/duplicate/manual control mappings. These tests exercise the local helpers, not vendor transports, login, query syntax or real stop enforcement.
- Package integrity validation passed for 29 skills/roles, generated native adapter exports, provider/runner routing, JSON/TOML templates, reference links and owned source checksums. A temporary three-platform installation verified new skill/agent propagation without active product MCP configuration. Git whitespace checks passed.
- skill-creator quick_validate.py was attempted for qa-jmeter but could not run because PyYAML is absent. The dependency-free repository validator passed; the bundled validator is not reported as passed.

No dependencies were installed, live product connections made, JMX executed, load generated or application/CI code changed for this update. Recorder runtime is unchanged and its historical browser tests were not rerun. Production/third-party data was not supplied. Native client discovery, Windows/Linux execution, tenant authentication, schema/query compatibility, runtime approvals and actual threshold/abort wiring remain live acceptance work. Declared mappings/local records cannot attest truth or enforce a client's external mutation tools. No GitHub write is part of this local update.


# Full-stack architect expansion — 17 October 2026

Package v0.3.0 adds eight focused architecture roles, bringing the catalog to 37 skills/roles, and selects qa-architect as the main entry point. qa-orchestrate and qa-engineering remain compatible focused workflow entries. The user chose full-stack functional/nonfunctional scope and assess-first, compatible improvements with consequential project-strategy clarification and justified redesign only.

- Fifty-four Python tests passed: 45 existing checks plus nine synthetic quality-plan consistency tests covering domain selection, evidence/acceptance, failed or unexecuted checks, duplicate IDs, findings/solution linkage, rollback, validation and malformed records. No app tests or security/resilience experiments were run.
- Package integrity validation passed for 37 skills/roles, generated adapters, shared references, provider/runner templates and owned checksums. Temporary three-platform installation verified all eight new skills/agents and the new catalog entry point, with no active product MCP settings. Whitespace checks passed.
- Official ASVS, WCAG 2.2/W3C evaluation and SRE SLO references were checked for scoped guidance. Their inclusion does not certify compliance or define a project's mandatory targets.
- skill-creator quick_validate.py was attempted for qa-architect but PyYAML remains absent. The dependency-free repository validator passed instead; bundled validation is not claimed.

No dependencies, active client settings, scanners or cloud infrastructure were installed, no live target tested and no application/framework/CI code changed for this expansion. Recorder runtime and browser integration test results remain as previously reported. Native discovery and any real application's functional/security/accessibility/data/resilience/performance acceptance require selected authorized resources and evidence. Architecture helpers check local record consistency, not evidence truth, approvals or runtime enforcement. Updates remain local in this phase.


# Reviewer corrections — 17 October 2026

Package v0.3.1 addresses the five reviewed findings while retaining 37 skills/roles and existing browser/approval/manual-flow policies.

- Seventy-two Python tests passed: 54 prior tests plus 18 regressions for original-requirement validation, closed user counts, late install/receipt/source edits, exclusive publication/locking, official agent/MCP late edits, native runner records and manual-gate exclusion. A real selected unittest command also ran in an isolated fixture without a flow index.
- An independent skill-creator forward test followed qa-test-execution in a separate temporary workspace and ran only tests.test_pricing.PricingTests.test_rounding. One test passed, actual CLI exit was zero, no retries occurred, source hashes stayed unchanged, and the generated native record passed its evidence-root check with manual_gate_eligible false. This single scenario is behavioral evidence for that path, not comprehensive agent/client acceptance.
- Dependency-free package validation passed for 37 skills/roles, generated adapters, linked references and reviewed distribution checksums. Temporary fresh installation and managed upgrade from the published v0.3.0 source verified the new references/helpers and unchanged active MCP settings. Whitespace checks passed.
- Default security reference loading fell from approximately 2,856 to 1,208 words. Detailed recording/browser/flow/automation/setup rules remain in linked mode references; architecture record fields are loaded by artifact writers only.
- skill-creator quick_validate.py was attempted for qa-test-execution; PyYAML is still absent. The dependency-free repository validator passed; bundled validation remains unavailable.

Guarded installation rechecks destination content/path/mode and ownership receipts, stages bytes, exclusively publishes new files, atomically replaces existing files and serializes cooperating installers. It is not a multi-file transaction or an OS-level compare-and-swap against arbitrary uncooperative editors. Interrupted/partial batches and stale locks still need inspection; existing crash/enforcement/live acceptance gaps remain open. No dependencies, scanners, browsers, live target load or active IDE/product settings were installed for this correction. Recorder runtime is unchanged; its browser tests remain historical. These checks were performed locally before publication; repository delivery is tracked by Git history.


# Example document — 17 October 2026

Added docs/EXAMPLE-WALKTHROUGH.md: a fictional checkout use case spanning architecture, 20 planned manual cases, native execution, automation prerequisites, performance, monitoring fallback, RCA, solution review and honest report states. No application was tested for the example; there are no fabricated execution results, screenshots, measurements or approvals. Its embedded JSON passed architecture consistency checks with recorded_summary incomplete, all local Markdown links resolved and the table contains 20 planned cases. The document is linked from the README and architect guide and included in the reviewed distribution. The 72-test results above apply to the included v0.3.1 implementation; adding this example changes documentation only.


# Useful knowledge continuity — 18 October 2026

Package v0.3.2 extends the existing qa-knowledge role rather than introducing another knowledge agent or runtime database. Recorded-flow documentation remains a separate mode. Knowledge is saved only when durable facts or ongoing work justify it: same application uses its canonical knowledge file; same work updates its matched note; distinct ongoing work can have a separate note; one-off answers create none. Essential identity ambiguities receive one guided question with choices/free text; unchanged context and minor details do not trigger an intake questionnaire.

- Dependency-free package validation passed for 37 skills/roles, reference links, generated adapters and 445 owned source checksums. Git whitespace checks passed.
- An isolated three-platform installation propagated the knowledge reference to the four relevant roles for Cursor, Claude Code and VS Code Copilot without creating application/work notes or active MCP configuration.
- An independent skill-creator behavioral evaluation used synthetic local artifacts: continuing QA-123 updated its existing WORK-007 note, a separate ongoing accessibility review created WORK-008, and a generic idempotency explanation created no file. The evaluator preserved uncertainty, linked sources, asked no unnecessary questions and performed no browser activity, tests or code changes. Its temporary fixture is not distributed as real application knowledge.
- skill-creator quick_validate.py was attempted for qa-knowledge but could not run because PyYAML is absent. Bundled validation is not claimed; the dependency-free repository validator passed.

This update changes guidance, catalogs and package synchronization only. No live target, connector, browser or application code was exercised. The 72 Python tests reported for v0.3.1 remain historical and were not rerun for this update. These changes are local; no GitHub publication was performed in this phase.

# v0.3.3 reliability and low-question workflow — 29 December 2026

Verified on Apple Silicon macOS in a disposable checkout using Python 3.15.3, Node 25.9.0, npm 11.12.1 and pinned Playwright 1.64.0/Chromium. These are local results, not cross-platform or live provider acceptance.

- 85 Python tests passed, zero skipped/failing, after compiling the recorder and preparing pinned dependencies. Includes reproduced contradictory native outcome/later failure cases, malformed thresholds/abort conditions, evidence-handoff path/scope semantics, question-triage and doctor regressions.
- Nine Chromium/recorder tests passed, no failures/skips, using local synthetic fixtures. New tests exercise unknown URL/JSON-key masking, modal dismissal without auto-confirm, screenshot omission and stored screenshot/metadata limits with the final persisted session receipt.
- Source validation passed for 37 skill and role definitions, generated adapters, shared references and 524 owned distribution entries. Both interaction catalogs agree. No new agent roles were added.
- Question-triage fixtures verify that existing/discoverable framework/workspace information is not a user question; safe reversible decisions proceed, an exact launch approval is deferred until safe preparation completes, and duplicate decision IDs are rejected. Actual host LLM response behavior across clients is not certified by these deterministic cases.
- The local doctor reported Python/Node/npm available, Playwright installed, and Chromium executable present. This checks availability, not an actual new connected MCP tool.
- TypeScript strict compilation and Git whitespace checks passed. A three-OS GitHub Actions workflow is included; each actual hosted run is separate evidence.
- Masked capture is intentionally more conservative than before. URL aliases and JSON field placeholders are not replayable names or a cross-session correlation proof; screenshots can still contain unknown data. Hard process memory, retained-profile/cache quotas, complete crash recovery, signed host-wide approval enforcement, client behavior tests and live provider acceptance remain open. No application/IDE settings or production data were touched.

Commands:
```sh
npm --prefix recorder ci --ignore-scripts --no-audit --no-fund
npm --prefix recorder run build
python scripts/validate.py
python -c "import sys,unittest; r=unittest.TextTestRunner().run(unittest.defaultTestLoader.discover('scripts',pattern='test_*.py')); sys.exit(0 if r.wasSuccessful() and not r.skipped else 1)"
npm --prefix recorder test
python scripts/doctor.py
git diff --check
```


# v0.4.0 candidate — JMeter MCP native integration

On Apple Silicon macOS the optional adapter connected to a disposable stock JMeter 5.6.3 / Java 21 GUI using the exact public v0.16.0 outer JAR SHA-256 9e061253f705189373008582ec6416328c8a5ec84f61edb5f8a218f8e4e11147. One native pairing without bearer token, 85 advertised tools, nine selected read operations, identical atomic GUI snapshots before/after, and successful session deletion. Two one-user, one-iteration CLI runs against an owned loopback fixture made exactly two HTTP requests; no read operation generated target traffic. Good HTTP sample passed; bad HTTP-200 response assertion failed. Each SLA used one parent transaction only and each HTTP analysis excluded the parent. Error SLA passed/failed correctly. Workload: five-second estimated cycle, target 10 TPS, 50 estimated users, 600 target transactions in 60 seconds. These are synthetic correctness cases, not measured capacity. Exact synthetic summary: docs/jmeter-mcp-v04-evidence.json; reproducible POSIX fixture: examples/jmeter_mcp_smoke.py.

Six new Python local transport fixtures cover one native session, no bearer header, rejection of mutations before pairing, dynamic read hint, partial evidence, pairing denial, redirect, wrong mode/instance, path restriction and response ID/SSE framing. They do not simulate all native server behaviors. The real qualification uses the actual release JAR and the existing guarded native fixture from Bharath's JMeter MCP source; no active JMeter, IDE or application settings modified. No production load or vendor tenant queried. Native authoring/execution are routed to the existing MCP host and must retain the real approval gates; this adapter deliberately does not issue mutation or load calls. Non-Mac physical GUI pairing and advanced standalone mode were not exercised in this qualification.

Full v0.4 local regression: 91 Python tests and 9 Chromium tests passed, no skips/failures. Package validation covers 37 skills/roles and 532 owned files. The GitHub three-platform workflow is separate qualification.

# v0.4.1 candidate — stronger agent coordination and visual reports

Actual local regression on Apple Silicon macOS: 110 Python tests and 9 Chromium tests passed, zero failures/skips. Package validation passed for 37 role contracts, all agent/skill adapters, shared references and 582 owned files. TypeScript compilation and Git whitespace checks passed.

Seventeen new deterministic workflow tests exercise selective task routing, native test mode without manual prerequisites, missing telemetry, failed preflight, explicit approval boundary, stale/changed evidence, immutable failure, wrong revision/role, production/offline scope and linked post-fix retest. A report test verifies HTML escaping and no false test outcomes. A real demo regression executes the synthetic pricing fixture: baseline one passed and one failed, one-line fixture fix, retest two passed, zero failed. Both work/revision receipts and native source evidence preserved; no external target or user application modified. The generated HTML reports were opened with real headless Chromium and rendered screenshots are linked in docs/AGENT-COORDINATION.md. Summary: docs/agent-workflow-demo-evidence.json.

This is executable coordinator/receipt and native fixture evidence, not a claim of independently tested LLM agent behavior across IDEs. Existing role prompts use explicit selected intent and validated handoff rather than spawning an automatic multi-agent runtime. The local coordinator cannot authenticate user approvals, prove external evidence truth, or substitute for native host/tool effect controls. Hosted platform CI remains separately verified from these local results.

## v0.5.0 application knowledge graph

Local synthetic cart smoke ran the existing isolated unittest fixture; 8 nodes and 10 claims, verified evidence fingerprints, preserved 1-pass/1-fail baseline and 2-pass retest on different revisions. See `docs/application-knowledge-demo-evidence.json`. Graph checks cover cross-application rejection, stale writers, conflicting values, missing/changed source artifacts, traversal/symlinks, append-only identity, uncertainty, and all 37 roles grouped once. No native AI-client validation is claimed.


## v0.5.0 knowledge graph and skill documentation — 31 December 2026

The local Apple Silicon candidate passed 124 Python checks and all 9 Chromium-suite checks, with no skips. The package validator checked all 37 skill guides and agent roles, linked guide references, generated guide consistency and 668 owned source checksums. Two new regression tests verify the complete documentation inventory and a non-mutating Codex install preview (guides and credits included in the distribution). See [skill directory](docs/SKILLS.md), [credits](ACKNOWLEDGEMENTS.md) and [actual application knowledge fixture](docs/application-knowledge-demo-evidence.json). The guide prompts illustrate intended usage; they are not evidence of an independent LLM-client session. Hosted cross-platform candidate verification is tracked separately.

## v0.6 functional and automation candidate — 31 December 2026

Apple Silicon: 132 Python tests and 9 Chromium-suite tests passed, no skips. 687 owned source checksums and all 37 role/skill guides validated. The new coverage tests exercise requirement denominators, known-risk regression selection, separate manual and automated attribution, current manual case versions, changed graph evidence, mismatched revisions, invalid failure normalization and actual synthetic pricing results. The graph preview regression rejects changed proposal/evidence before mutation. The [actual local fixture](docs/functional-coverage-demo-evidence.json) shows one selected automated rule passed and one failed before the fix; two passed on the separate revised scope, with the unresolved tax rule and no manual execution visible in both. It is not a total coverage or real client-behavior claim. Hosted matrix verification is tracked separately.

## v0.7 native automation evidence candidate — 31 December 2026

Apple Silicon: 139 Python tests and 9 Chromium-suite tests passed, no skips in the repository regression suite (148 checks total); 697 owned source checksums and 37 role/skill pairs validated. The importer is verified against actual Playwright 1.64.0 JSON from the new isolated checkout fixture and hostile/malformed synthetic inputs (duplicate IDs, invalid retry sequence, inconsistent statistics, wrong scope, attachment references, expected failure, flaky attempts and skipped tests). The fixture intentionally skips one unresolved tax scenario in both native runs; repository regression tests themselves did not skip. Native baseline: 3 passed, 2 failed, 1 not executed; revised: 5 passed, 0 failed, 1 not executed. API HTTP 200 with an incorrect total and corresponding browser assertion both failed originally; revised both passed. Manual count is zero, selected automation requirement coverage improves from 3/5 to 4/5. [Actual fixture report](docs/NATIVE-FUNCTIONAL-LAB.md), [portable HTML](docs/native-functional-demo.html) and [result evidence](docs/native-functional-demo-evidence.json). No live customer target or external model was used. Hosted cross-platform checks tracked separately.

## v0.8 JUnit CI evidence candidate — 31 December 2026

Apple Silicon: 147 Python and 9 Chromium-suite regression checks passed, no skips (156 aggregate). Validated 704 owned files and 37 agent/skill pairs. Actual native Node and Playwright JUnit XML produced from the same shared pricing implementation, with unit, API and Chromium UI test layers. Original: 5 passed, 3 failed, 1 not executed; revised: 8 passed, 0 failed, 1 not executed. The same quantity defect failed across three layers without inflating business-rule counts; selected automated rules passing 3/5 to 4/5, tax remains unresolved and manual count zero. Real Node 25.9.0 and pinned Playwright 1.64.0 locally verified, alongside synthetic XML safety, selection, duplicated IDs, explicit Surefire retry markers, unknown retry history and no-retry evidence regressions. Java/Surefire or pytest runners were not installed or executed. See [JUnit integration](docs/JUNIT-INTEGRATION.md) and [actual result evidence](docs/junit-functional-demo-evidence.json). No live target or external AI model. Hosted matrix verification tracked separately.

### Official Skills CLI / Skills.sh qualification — 31 December 2026

Public main at a18bce4c3c16021f1d81c7f167f7b0b54f17274b fast-forwarded after all three hosted candidate matrix jobs passed ([CI](https://github.com/bharathbk07/enterprise-qa/actions/runs/53008017994)). The official npm skills CLI 1.13.1 discovered all 37 skills from the public repository and installed them via project-scoped Codex copy in a disposable directory. All 400 owned skill files matched checksums, the 37 lock entries pinned the verified main commit, and the full framework install preview found zero conflicts. The skills-only installation did not contain framework runtime helpers. The [public Skills.sh repository listing](https://www.skills.sh/bharathbk07/enterprise-qa) returned HTTP 200 and contained all 37 expected skill links. Native model behavior across clients remains a separate qualification.

## v0.9 Git change-aware regression candidate — 31 December 2026 IST

Apple Silicon: 154 Python and 9 Chromium-suite checks passed, no skips (163 aggregate). 709 source checksums and all 37 skill/role pairs validated. Seven new tests exercise exact Git commit delta, cross-layer shared-rule selection, unknown/stale paths, a mapped source without a verified test relationship, rename, uncommitted exclusion, wrong/non-ancestor commit rejection, and actual isolated Git + Node execution. In the real local fixture, pricing change selected two of three known tests; those two passed on the separate fixed revision, while authorization was not rerun. An unmapped added configuration file required broad review. [Actual Git/native results](docs/git-regression-demo-evidence.json) and [guide](docs/GIT-REGRESSION.md). No live application, AI-client or production qualification. Hosted matrix verification tracked separately.

## v0.10 first-release readiness candidate — 31 December 2026 IST

Apple Silicon: 162 Python and 9 Chromium-suite checks passed, no skips (171 total); 737 owned source checksums, 37 agent/skill pairs validated. Eight new tests cover empty intake, proposed versus confirmed metric criteria, exact measurement comparability, stale evidence, mandatory non-exclusion, scope and numeric validation, unverified requirement readiness, read-only coordinator routing and the actual isolated first-launch fixture. The fixture has no approved business or NFR documents, one passed and one failed actual developer unit assertion, two observed/unconfirmed business expectations, and eight sequential measured loopback health requests. The observation does not create a target or capacity finding. The preview emits 16 readiness checks, grouped unresolved decisions and blocked-or-unverified disposition; release_authorized is false. See [first-launch documentation](docs/FIRST-LAUNCH.md) and [fixture evidence](docs/first-launch-demo-evidence.json). No real target, production workload, external AI or deployment. Hosted matrix tracked separately.

## v0.11 repository-optional application discovery candidate

Apple Silicon: 170 Python tests plus nine Chromium regression tests passed (179 total, no skips), including an actual dedicated Chromium capture with no Git checkout. The selected synthetic contract declares two operations and the selected package manifest two known dependencies; the recorded sequence observes two screen aliases and one API endpoint alias. Eight graph nodes and twelve claims passed source fingerprint verification; no confirmed business rules, test passes or release authorization are inferred. Capture incompleteness is explicitly reported. Eight additional Python tests cover deterministic preview, evidence drift, path/duplicate-key safety, masked-session isolation, ineligible recordings, missing sources, batch bounds and actual browser capture. See [discovery guide](docs/APPLICATION-DISCOVERY.md) and [fixture evidence](docs/application-discovery-demo-evidence.json). No live customer URL, external model, unrestricted crawler, arbitrary-language parser or production release qualification. Hosted cross-platform CI is tracked separately.

README visualization: both the architecture flowchart and coordination sequence were parsed and rendered to valid SVG in disposable Chromium using Mermaid 12.1.0.

## v0.12 schema-driven API functional test design candidate — 1 January 2027 IST

Apple Silicon: 178 Python and nine Chromium-suite checks passed (187 total), no skips; 769 owned source checksums and 37 agent/skill pairs validated. Eight new Python tests cover stable draft IDs, exact verified graph links and stale-contract rejection, selected operations, no invented HTTP statuses or imported raw example/enum values, references/path/header gaps, exclusive/complex/read-only/contradictory constraints, bounds and actual loopback fixture. Ten skill/agent pairs strengthened; meaningful case counts rather than padding. A scoped synthetic contract produced 14 graph-linked draft case recipes. Three independently selected fixture-specific HTTP checks ran: minimum and below-minimum passed; omission of required quantity returned 200 instead of the fixture's expected 400. The candidates themselves remain draft/not-executed and no business acceptance or release approval is inferred. [Guide](docs/SCHEMA-TEST-DESIGN.md), [actual fixture evidence](docs/schema-test-design-demo-evidence.json). The new Mermaid flowchart parsed and rendered in Chromium. No external target, model evaluation, or production qualification. Hosted cross-platform CI tracked separately.
