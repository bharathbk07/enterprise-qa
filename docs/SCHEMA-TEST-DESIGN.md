# Functional API test design without complete business documentation

Start with evidence, not a fixed number of cases. A reviewed API schema can reveal valuable negative and boundary **candidate** cases even before business rules are available. It cannot establish the application's intended runtime behavior or the authorization to send requests.

```mermaid
flowchart TD
  A[Reviewed local OpenAPI JSON] --> B[Select application, environment, revision and operation]
  B --> C[Inspect declared supported constraints]
  C --> D[One-variable draft recipes]
  C --> G[Unresolved unsupported constraints]
  D --> E[Review valid baseline, effects, actual expected outcome]
  G --> E
  E --> F[Versioned approved manual or automated case]
  F --> H[Authorized native execution and preserved outcomes]
  H --> K[Scope-bound evidence and requirement coverage]
```

## Example prompt

> Use qa-test-design and qa-functional-architecture. Review the supplied API contract with no business documentation. Propose meaningful boundary, missing-field and type-validation cases. Preserve actual source pointers, show unknown expected status and safe data prerequisites, and identify the few decisions needed before executing or automating. Do not automatically send requests.

## Local preview

From the full toolkit, prepare or reuse a registered scoped application artifact folder containing `application.json` with actual application_id and explicitly reviewed/redacted `openapi.json`.

```sh
python3 scripts/schema_test_design.py --application-root /path/to/qa/app --environment test --revision build-1 --contract openapi.json --operation 'POST /cart'
```

Omit the operation filter for a small reviewed contract; repeat the filter to select multiple exact method/route templates. JSON only, no external references, servers, raw examples or descriptions. Bounded input and 100 operations/300 candidate limit: select fewer operations when needed; no silent truncation.

| Candidate | Meaning |
| --- | --- |
| Required field/body omitted | Contract declares a presence requirement; runtime response still needs review |
| JSON type mismatch | One field replaced with an incompatible JSON type, using a reviewed valid baseline |
| Invalid integer/boolean parameter representation | Candidate wire encoding recipe; server coercion or behavior unknown |
| Inclusive integer bounds | Below/above represent specified nonconformance; at limits is conditional on other valid inputs |
| String length bounds | Synthetic length recipe, not actual customer data |
| Additional property | If explicitly disallowed and no pattern properties complicate it; choose an unused synthetic name |

Path omission is not treated as the same request because the route itself changes. Header/cookie, composition, references, nested or unknown scalar types, enums, formats, regex patterns, exclusive bounds and other complex constraints require review; raw enum literal/example values are not emitted. Integer and string-length limits are deliberately bounded. This is not a full OpenAPI validator. A positive boundary is conditional, not proof that the full request schema is valid.

Draft case IDs are stable for the app/operation/field/category; each recipe has a source path, fingerprint and JSON pointer. Verified current graph endpoints are optionally linked only when the same contract source supports them. Source changes require re-review and new versioned real cases. Declared response codes provide context only; the helper sets expected HTTP status to null. It never certifies a business rule, creates real case records, launches requests, modifies the application or authorizes execution.

## From draft to actual testing

Confirm the baseline, expected behavior, legitimate user/role and test data with available evidence or accountable owner. Use **one** focused clarification only when those facts cannot be discovered. Review side effects and owned cleanup, especially for POST/PUT/PATCH/DELETE. Then hand off to qa-test-execution or qa-automation under the existing manual/automation and authorization gates. Store actual native results separately, including business assertion failures even when HTTP 200. Do not count draft recipes as executed cases or as confirmed requirements.

## Actual synthetic fixture

```sh
python3 examples/schema_test_design_lab.py --output-dir ../eq-schema-design-demo
```

The local fixture first registered selected OpenAPI declarations in the scoped graph, then generated **14 linked draft cases**. Three candidate recipes were independently selected using explicit synthetic fixture-specific expectations, and actual HTTP requests sent only to an owned loopback server:

| Recipe | Fixture expectation | Actual HTTP | Result |
| --- | ---: | ---: | --- |
| Minimum quantity 1 | 200 | 200 | Pass |
| Below minimum quantity 0 | 400 | 400 | Pass |
| Omit required quantity | 400 | 200 | Fail |

[Actual measured fixture evidence](schema-test-design-demo-evidence.json). The intentionally defective fixture silently defaulted a missing value to 1. This is a real local demonstration, not a customer's API or an independent model evaluation. The generated case candidates retain their unexecuted/pending status; fixture-specific evidence is separate and no actual business expectations were promoted. No external target, model, credentials, or Git repository required.
