# Change-aware regression testing from Git

Use the application's knowledge to choose relevant regression tests when source changes, rather than guessing from filenames or running every test by default. This is a read-only, evidence-based candidate plan, not a certification that omitted tests are unnecessary.

## Actual demonstration

[Measured Git and native test evidence](git-regression-demo-evidence.json). A disposable local Git repository contains a pricing component and an independent authorization component.

```mermaid
flowchart LR
  C[Git: pricing.mjs modified] --> F[Mapped source artifact]
  F --> P[Pricing service]
  P --> Q[Quantity rule]
  P --> Z[Zero quantity rule]
  Q --> T[Quantity test]
  Z --> U[Zero quantity test]
  A[Authorization component] --> N[Authorization test not rerun]
  X[Unmapped new config] --> B[Broad review: all known cases plus coverage gaps]
```

- Original revision: pricing quantity assertion fails, zero quantity and authorization pass.
- Real committed fix: selected affected pricing cases only (two of three known tests). Both pass on the revised snapshot. The authorization test was **not rerun** on the new revision; its current outcome remains incomplete.
- Another committed change adds an unknown configuration file. The preview recommends broad review of all three known cases plus any missing coverage, rather than silently assuming the change is harmless.

Run after approved local Git, Python and Node setup, with a new directory outside the toolkit repository:

```sh
python3 examples/git_regression_lab.py --output-dir ../eq-git-demo
```

The example makes local synthetic commits with a fixture identity; it never pushes or opens a real app. It imports actual native Node JUnit results, records baseline/fixed scope, and runs the selected two pricing tests only.

## Connect to your existing repository

1. Inspect the existing application and repository. As part of qa-stack-discovery or qa-framework, propose a sourced `source-path` literal on each source artifact or component at the exact baseline Git commit. Values are exact case-sensitive repository-relative POSIX paths, not glob patterns or local absolute paths. Use one artifact node per path and link larger services to multiple artifacts with existing `uses` / dependency edges. Example: source artifact `price-file` has source-path `src/pricing.mjs`; component `pricing` uses price-file. Retain baseline discovery evidence and apply graph proposals through qa-knowledge.
2. Map confirmed requirements and existing test cases; use actual native runner identities from validated imports. Graph edges such as `covers`, `exercises`, `uses`, `requires` and `depends-on` identify related rules, services and tests. Where one shared business rule is tested at multiple layers, include all verified linked cases in the regression preview.
3. Select the exact baseline and candidate full commit IDs in an authorized existing worktree root. The baseline must be an ancestor of the candidate. The baseline graph revision must match the base commit exactly. The tool compares committed snapshots (not unstaged or untracked files).

```sh
python3 scripts/git_regression.py --repository /path/to/source --application-root /path/to/qa/app --environment test --base FULL_BASE_COMMIT --head FULL_HEAD_COMMIT
```

It reads Git change status, rename paths and modes only; it never examines source file contents from the candidate, checks out a branch, executes tests, follows a changed symlink, or modifies the repository.

## Interpret the preview

- `targeted-review`: all changed paths have usable baseline relationships and selected linked cases. Inspect the actual candidate source and risk before deciding if other regression cases are needed. Test identities are previous-revision bindings, not evidence they are valid at HEAD.
- `broad-review`: added/deleted/renamed paths, mode changes, unmapped or stale relationships, a mapped source with no known test, missing baseline scope or incomplete knowledge. The candidate list includes all known cases; identify missing requirements and new scenarios as well. This is not automatic full application coverage.
- A blank committed diff does not permit skipping tests. A non-ancestor commit pair or unsupported path rejects analysis; use an appropriate baseline and manual impact review.
- The plan is read-only and `head_evidence_status` is not-assessed. Verify exact current commands, fixtures, target, expected outcomes and actual approval scope before execution. Record actual current-revision results by the existing [native result import](JUNIT-INTEGRATION.md) and [functional coverage workflow](FUNCTIONAL-TESTING.md).

Any file-to-component mapping is a scoped knowledge claim, not a proof of complete dependency analysis. Existing tests, changed configuration, dynamic dependencies, client changes, external systems and security/availability risks deserve independent review. Do not infer that the application's current quality is green from a known case list.
