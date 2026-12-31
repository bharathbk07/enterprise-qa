# Application discovery without Git or requirements

The framework's own repository is a distribution channel. Your **application** does not need a Git repository, source access, a business document or an approved NFR. Start from what you have.

| Available input | Evidence produced | Boundary |
| --- | --- | --- |
| Approved application URL | Masked, selected browser journey and observed API statuses | No unrestricted crawl, personal profile, or unauthorized state change |
| Reviewed OpenAPI 3.0/3.1 JSON | Declared methods, route templates and response codes | No ref resolution, runtime proof, or confirmed business rule |
| Local source folder | Targeted source inspection; helper recognizes known package.json dependency names | No package install, code execution or claim of running topology |
| Existing Git checkout | Optional exact-commit impact analysis in addition to discovery | Unknown changes require broader review |
| No usable evidence | Explicit gaps and draft validation plan | Never claim discovery, coverage or readiness |

## Example prompt

> Use qa-architect. I have an application URL, no Git repository and no business or NFR document. Discover available evidence, map observed behavior, propose functional/API and non-functional test cases, and surface only the decisions you cannot resolve. Do not assume business acceptance, access unapproved environments, execute load or approve deployment.

## URL-only capture

Install the full framework and its recorder prerequisites. Use a fresh dedicated browser with the allowed test URL and a separate writable QA workspace (can be an empty folder).

```sh
npm --prefix recorder run build
npm --prefix recorder run record -- --workspace /path/to/qa-workspace --app demo --url https://approved-test.example --privacy mask --no-screenshots
```

Perform only the selected authorized journey, then close every spawned window. The completed recording is under `qa/demo/recordings/REC-...`. Masked recordings omit many details; the discovery helper uses only finalized session metadata and the masked event stream. It does not read screenshots, captured bodies or credentials. Routes use session-local aliases; do not join aliases across recordings.

Create or reuse `qa/demo/application.json` with `{"application_id":"demo"}`. Use a known build label rather than inventing a Git SHA.

## Preview and review

Copy only explicitly reviewed/redacted API contracts and manifests into the application artifact folder, if available. Contract path templates are retained in graph labels; remove sensitive literal path segments first. The helper never reads remote URLs, scans arbitrary paths, resolves external refs, opens symlinks, or runs application scripts. Limit each input file to 8 MiB, one batch to 100 nodes and 200 claims. Select smaller evidence when needed; no silently truncated inventory.

```sh
python3 scripts/application_discovery.py --application-root /path/to/qa-workspace/qa/demo --environment test --revision build-1 --observed-at 2026-12-31T18:00:00Z --recording recordings/REC-EXAMPLE --contract openapi.json --manifest package.json
```

Use any one or combination of the three optional source flags. Supply actual observation time and build label; omit unavailable sources. The output includes `batch`, `preview.graph_digest`, counts, evidence hashes and limitations. Inspect it before saving just the batch to a local JSON file. Review against the selected evidence and use the existing [single-writer workflow](APPLICATION-KNOWLEDGE.md): run `application_knowledge.py update --batch ...` to preview and use its exact digest with `--apply --expected-preview-digest ...` only after review. Changed sources invalidate the preview. The discovery helper itself never writes the graph.

The result describes **observations**, not business approval: HTTP 200 does not prove a transaction succeeded. Manifest dependencies are declarations; contract and recorded endpoints are not automatically matched. No role permissions, SLA numbers, confirmed business rules or test passes are invented. Agents can propose case/requirement candidates for review, then use actual native test evidence and the [first-launch readiness plan](FIRST-LAUNCH.md).

## Actual isolated example

```sh
python3 examples/application_discovery_lab.py --output-dir ../eq-discovery-demo
```

A synthetic local HTTP fixture and real dedicated Chromium session provide masked screens and API observations; a selected OpenAPI file and local package manifest supply declaration evidence. No Git repository, real customer environment or external model. The example previews and applies the local synthetic knowledge batch, checks source fingerprints, and retains zero confirmed business rules and no release authorization. [Measured evidence](application-discovery-demo-evidence.json). This does not establish autonomous discovery of every user journey, real business rules, production topology, or arbitrary language parsing.

For skills-only users, the 37 skills provide the same discovery guidance, but the executable helper and recorder require full setup. [Install guide](INSTALLATION.md).
