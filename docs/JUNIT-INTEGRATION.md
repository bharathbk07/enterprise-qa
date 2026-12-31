# Integrate existing automation frameworks and CI reports

You do not need to migrate to Playwright to use Enterprise QA. Keep the existing runner and the native report output. The tested importer now supports a bounded **JUnit XML subset** as well as Playwright JSON, and normalizes both into the existing native-run / functional coverage contract. This is result ingestion, not an execution adapter for every framework.

## See the test pyramid in action

The local lab deliberately uses the *same pricing implementation* across Node unit tests, Playwright API tests and Playwright Chromium UI tests. All three layers catch the same incorrect quantity-price calculation on the original variant. The API returns HTTP 200 and a wrong total; only the business assertions determine success.

| Layer | Original P / F / NE | Revised P / F / NE |
|---|---:|---:|
| Node native unit runner | 2 / 1 / 0 | 3 / 0 / 0 |
| Playwright API | 2 / 1 / 0 | 3 / 0 / 0 |
| Playwright UI | 1 / 1 / 1 | 2 / 0 / 1 |
| **Total** | **5 / 3 / 1** | **8 / 0 / 1** |

P = passed, F = failed, NE = not executed. The nine selected tests map to five business rules, so three failures across three layers do not create three separate business defects. Confirmed rules with all linked selected automated cases passing improve from 3/5 to 4/5. The tax expectation stays unresolved; zero manual tests were executed. [Actual result evidence](junit-functional-demo-evidence.json). [Browser screenshots and native JSON lab](NATIVE-FUNCTIONAL-LAB.md) use the earlier independent demonstration.

Run from the repository root after approved recorder dependency setup and Chromium installation:

```sh
python3 examples/junit_functional_lab.py --output-dir ../eq-junit-demo
```

Each original/fixed revision contains native XML, no-retry/selection evidence, normalized unit/API/UI records and coverage.json. The isolated server uses loopback only, and the Node runner needs no extra dependency. The source checkout has one pricing implementation, an intentional defect switch, and a native Node test alongside the browser/API spec.

## Select the existing runner

- Node native test reporter: `node --test --test-reporter=junit`. Actual native output tested.
- Playwright: `npx playwright test --reporter=junit`. Actual API and Chromium outputs tested; use [JSON](NATIVE-FUNCTIONAL-LAB.md) when retry detail is available.
- Python pytest: [JUnit output](https://docs.pytest.org/en/stable/how-to/output.html) via `pytest --junitxml=results.xml`.
- Java Maven Surefire: [rerun / flaky output](https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html). The documented explicit Surefire markers are checked with synthetic contract fixtures; no live Maven/TestNG/pytest installation or test qualification is claimed.

Other CI tools that export compatible XML may work after inspecting actual emitted data. Frameworks and versions vary in identifiers, retry information and report schema; the importer rejects unsupported structures instead of silently guessing. Do not assume complete coverage from XML.

## Import a selected native CI result

Add the existing run's XML and a separate redacted metadata JSON beneath the correct application root. The metadata supplies actual application_id, environment, revision, run_id, working_directory, command argv, execution_kind, started_at, ended_at, runner_exit_code and runner. Add:
- suite_scope: stable distinct identifier of the selected suite/runner partition, e.g. backend-unit.
- expected_test_count: independently inspected test selection count (not merely copied from the report).
- history_mode: `single-attempt-confirmed` only if the actual runner command/config establishes no retries; include retry_policy_reference pointing to the inspected, nonempty source evidence inside the application root. The source hash is retained but its interpretation remains caller-attested.
- Otherwise `final-only`: a bare reported pass is assessed as blocked, because first-attempt history may have been hidden. An actual reported failure/error stays failed and a skip is not executed. For documented Maven Surefire explicit flaky/rerun markers, set dialect to `surefire` with final-only; earlier failures are retained even when reported final outcome is pass. Unknown retry markers or contradictory counts fail closed.

```sh
python3 scripts/native_report_import.py --format junit-xml --application-root /path/to/qa/app --report native-runs/assets/RUN-1/report.xml --metadata native-runs/assets/RUN-1/metadata.json
```

The command only reads selected local artifacts. It bounds XML size, depth and test counts, rejects DTD/entity declarations, mismatched advertised aggregates, duplicate IDs and ambiguous result markers, and never follows file/attachment paths or emits raw failure messages/stdio. Selected counts help detect missing rows, but they do not independently establish which tests were supposed to run. Review the preview; retain the raw report/receipt and save native_run as a separate normalized record. Stable test ID is the JSON array [suite_scope, classname, name]; use this exact ID and the actual runner/layer in the graph automation-binding. Distinguish XML and JSON import ID conventions; don't merge identities by display name. Reconcile separate modules/projects using distinct explicit scopes and avoid counting the same execution imported twice.

Use [functional coverage analysis](FUNCTIONAL-TESTING.md) to join the separate unit, contract/integration, browser and manual results against confirmed application rules. No framework installation, runner launch, CI change, release approval or credential request occurs inside the importer.
