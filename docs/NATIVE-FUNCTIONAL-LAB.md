# Native functional automation: from bug to verified regression

Enterprise QA now imports actual Playwright Test JSON reports into the existing normalized native-run contract and application coverage graph. No new hosted service, language model or dependency is needed. Use the framework you already have. This importer is intentionally limited to Playwright JSON; other native formats remain supported through the existing validated result handoff, not by pretending they share a schema.

## See a real working example

[Native evidence report (HTML)](native-functional-demo.html) · [Measured result data](native-functional-demo-evidence.json)

The isolated checkout fixture has a unit price of ₹100. The original service returns ₹100 for quantity two, despite returning HTTP 200. The native API assertion and browser UI assertion both fail. The fixed fixture returns ₹200. The negative quantity, unauthorized role and zero-item cases pass at both revisions. An unresolved tax scenario is skipped, not reported as passed.

| Result | Original | Revised |
|---|---:|---:|
| Passed native tests | 3 | 5 |
| Failed native tests | 2 | 0 |
| Skipped/not executed | 1 | 1 |
| Requirements with all selected automation cases passed | 3 / 5 | 4 / 5 |
| Manual tests executed | 0 | 0 |

Actual browser screenshots from the local tests:

| Baseline | Revised |
|---|---|
| ![Original browser checkout: total ₹100 for quantity two](media/native-checkout-baseline.png) | ![Revised browser checkout: total ₹200 for quantity two](media/native-checkout-retest.png) |

The fixture's intentional defect is a synthetic demonstration, not a finding in a real customer application. The two revisions, source records and screenshots are independent.

## Run it yourself (Windows, Linux, macOS)

From the repository root after approved setup of Node.js, Python and Chromium:
```sh
npm --prefix recorder ci --ignore-scripts
cd recorder
npx --no-install playwright install chromium
cd ..
python3 examples/native_functional_lab.py --output-dir ../eq-native-lab
```

Use a new directory outside the repository. The test server only listens on an ephemeral loopback address and no public site is accessed. The package uses pinned Playwright 1.64.0; the native configuration selects API and UI projects separately and uses dedicated Chromium contexts. The script runs the same six tests on the baseline and fixed fixture; it retains both artifacts and observed failures. Read the generated native-functional-demo.html, evidence.json, baseline/retest directories and coverage.json files. The source fixture lives under recorder/examples/.

## Import an existing report

Configure the existing Playwright Test runner's [JSON reporter](https://playwright.dev/docs/test-reporters) and retain the actual result file locally. Select the exact approved run; do not execute it again just to import results. Inspect and redact sensitive report content and case names before retaining or sharing. Store it under the selected application artifact root with a separate metadata JSON carrying application_id, environment, revision, run_id, working_directory, actual argv (no secret values), execution_kind, started_at, ended_at and actual runner_exit_code. Use the observed run metadata, not inferred exit codes or dates.

```sh
python3 scripts/native_report_import.py --application-root /path/to/qa/app --report native-runs/assets/RUN-1/playwright.json --metadata native-runs/assets/RUN-1/metadata.json
```

The preview returns a native_run object, raw report hash receipt, native/assessed attempt statuses, actual project/spec identity, counts and limitations. Save the reviewed native_run object as the normalized native-runs/RUN-ID.json record, preserving the raw report and receipt. The importer does not write, run commands, follow any attachment paths, or emit raw errors/stdio. It validates actual selected report rows and rejects unsupported/mismatched statistics or duplicate retry identities rather than guessing missing tests. A report filtered before collection may still be incomplete; verify the configured selection separately. Source paths must stay within the application artifact root; copied metadata and report fingerprints do not prove authenticity or grant permission.

Stable IDs are JSON arrays of native project ID and spec ID, e.g. `["chromium","actual-spec-id"]`. Repeated test identities and unsupported statuses require an explicit separate import scope. The existing graph's automation-binding uses the exact imported test_id and runner `playwright-test`, with the appropriate execution_kind (e.g. automated-contract for API, automated-e2e for browser). Only use inspected mappings. Failed/timed-out attempts stay failed even when a retry passes or an expected failure causes runner exit zero. Skipped/interrupted tests do not pass. The analyzer accepts the reviewed normalized records; [functional testing](FUNCTIONAL-TESTING.md) describes scoped coverage and regression selection.

The format is checked against the pinned installed Playwright reporter types and actual emitted JSON. Other report formats, incomplete/filtered reports, repeat-each and multi-shard merge behavior are not newly qualified. The importer is not an autonomous agent runner or permission boundary.

For JUnit XML output and native Node unit tests see [JUnit integration](JUNIT-INTEGRATION.md). API and UI JSON import remains the preferred format when detailed Playwright retry attempts are available.
