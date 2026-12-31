#!/usr/bin/env python3
"""Read-only requirement/case coverage and regression selection from scoped application knowledge."""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from application_knowledge import scope, load, query, fingerprint, read_json, identifier, label
from native_run_checks import check_native, KINDS, OUTCOMES
from engineering_checks import instant

TRUSTED = {"validated", "user-confirmed", "observed"}
RISK = {"critical": 0, "high": 1, "medium": 2, "low": 3, "unknown": 4}
DEPENDENCIES = {"uses", "calls", "depends-on", "requires", "reads", "writes", "contains"}

def scoped_record(root, ref, app, environment, revision):
    receipt = fingerprint(root, ref)
    record = read_json(root / ref)
    if not isinstance(record, dict) or record.get("schema_version") != "1.0":
        raise ValueError("Invalid result record")
    if (record.get("application_id"), record.get("environment"), record.get("revision")) != (app, environment, revision):
        raise ValueError("Result record is outside selected application/environment/revision: " + ref)
    return record, {"path": ref, "sha256": receipt}

def manual_key(case):
    for key in ("case_id", "flow_id"):
        identifier(case.get(key))
    for key in ("case_version", "flow_version"):
        if type(case.get(key)) is not int or case[key] <= 0:
            raise ValueError("Invalid manual case/flow version")
    return (case["flow_id"], case["flow_version"], case["case_id"], case["case_version"])

def manual_current(root):
    for ref in ("flows/index.json", "cases/index.json"):
        fingerprint(root, ref)
    flows = read_json(root / "flows/index.json")["flows"]
    cases = read_json(root / "cases/index.json")["cases"]
    flow_versions = {}
    for flow in flows:
        if flow["id"] in flow_versions or type(flow["version"]) is not int or flow["version"] <= 0:
            raise ValueError("Invalid or duplicate flow index")
        flow_versions[flow["id"]] = flow["version"]
    current = set()
    seen = set()
    for case in cases:
        key = manual_key(case)
        identity = (key[0], key[2])
        if identity in seen:
            raise ValueError("Duplicate case index")
        seen.add(identity)
        if case.get("status") == "active" and flow_versions.get(key[0]) == key[1]:
            current.add(key)
    return current

def manual_outcome(root, case):
    attempts = case.get("attempts")
    if not isinstance(attempts, list):
        raise ValueError("Manual case attempts missing")
    statuses = []
    evidence = []
    for a in attempts:
        status = a.get("status")
        begin, end = instant(a.get("started_at")), instant(a.get("ended_at"))
        if status not in OUTCOMES or not begin or not end or end < begin:
            raise ValueError("Malformed manual attempt")
        refs = a.get("evidence")
        if not isinstance(refs, list) or (status in ("passed", "failed") and not refs):
            raise ValueError("Executed manual attempt requires evidence")
        evidence.extend({"path": ref, "sha256": fingerprint(root, ref)} for ref in refs)
        statuses.append(status)
    return worst(statuses), evidence

def worst(statuses):
    return next((s for s in ("failed", "blocked", "not-executed", "passed") if s in statuses), "not-executed")

def analyze(root, environment, revision, native_refs=(), manual_refs=(), changed=()):
    root, app = scope(Path(root))
    identifier(environment); label(revision, 128)
    if len(native_refs) + len(manual_refs) > 60 or len(changed) > 100:
        raise ValueError("Selection exceeds analysis limits")
    graph = load(root, app)
    scoped = query(root, graph, environment=environment, revision=revision)
    nodes = {n["id"]: n for n in scoped["nodes"]}
    claims = scoped["claims"]
    seen_nodes = {c["subject"] for c in claims} | {c["object"] for c in claims if "object" in c}
    usable = [c for c in claims if c["state"] in TRUSTED and c["evidence_status"] == "verified" and not c["conflicting_values"]]
    trusted_ids = {c["id"] for c in usable}
    unusable = [c["id"] for c in claims if c["id"] not in trusted_ids]
    by = defaultdict(list)
    for c in usable: by[(c["subject"], c["predicate"])].append(c)
    requirements = sorted(n for n in seen_nodes if nodes[n]["type"] in ("requirement", "business-rule"))
    cases = sorted(n for n in seen_nodes if nodes[n]["type"] == "test-case")
    covers = defaultdict(set)
    exercised = defaultdict(set)
    for c in usable:
        if c.get("object") in requirements and c["subject"] in cases and c["predicate"] == "covers":
            covers[c["object"]].add(c["subject"])
        if c["subject"] in cases and c["predicate"] == "exercises" and "object" in c:
            exercised[c["subject"]].add(c["object"])
    native = defaultdict(list); manual = defaultdict(list); receipts = []
    names = set()
    for ref in native_refs:
        rec, receipt = scoped_record(root, ref, app, environment, revision)
        checked = check_native(rec, root)
        if not checked["valid"]: raise ValueError("Invalid native run: " + ref + ": " + "; ".join(checked["errors"]))
        if rec["run_id"] in names: raise ValueError("Duplicate selected run ID")
        names.add(rec["run_id"])
        receipts.append({**receipt, "run_id": rec["run_id"], "kind": rec["execution_kind"], "status": rec["status"]})
        for test in rec["tests"]:
            key = (rec["runner"], rec["execution_kind"], test["test_id"])
            refs = sorted({ev for a in test["attempts"] for ev in a["evidence_references"]})
            native[key].append({"run_id": rec["run_id"], "status": test["status"], "evidence": [
                {"path": ev, "sha256": fingerprint(root, ev)} for ev in refs]})
    has_manual_index = all((root / ref).is_file() for ref in ("flows/index.json", "cases/index.json"))
    current = manual_current(root) if manual_refs or (has_manual_index and any(by[(n, "manual-binding")] for n in cases)) else set()
    for ref in manual_refs:
        rec, receipt = scoped_record(root, ref, app, environment, revision)
        identifier(rec.get("run_id"))
        if rec["run_id"] in names: raise ValueError("Duplicate selected run ID")
        names.add(rec["run_id"])
        if not isinstance(rec.get("cases"), list): raise ValueError("Missing manual cases")
        receipts.append({**receipt, "run_id": rec["run_id"], "kind": "manual"})
        selected = set()
        for case in rec["cases"]:
            if case.get("execution_kind") not in ("manual-browser", "manual-api"): continue
            key = manual_key(case)
            if key in selected: raise ValueError("Duplicate manual case in run")
            selected.add(key)
            status, evidence = manual_outcome(root, case)
            if key in current:
                manual[key].append({"run_id": rec["run_id"], "status": status, "evidence": evidence})
    def binding(node, predicate, mode):
        records = by[(node, predicate)]
        if not records: return None, "missing-or-unverified"
        values = {c.get("value") for c in records}
        if len(values) != 1 or None in values: return None, "ambiguous"
        try:
            v = json.loads(next(iter(values)))
            if mode == "automation":
                if not isinstance(v, dict) or set(v) != {"runner", "kind", "test_id"} or v["kind"] not in KINDS:
                    raise ValueError("invalid native binding")
                return (label(v["runner"]), v["kind"], label(v["test_id"])), "mapped"
            if not isinstance(v, dict) or set(v) != {"flow_id", "flow_version", "case_id", "case_version"}:
                raise ValueError("invalid manual binding")
            k = manual_key(v)
            return (k, "mapped") if k in current else (None, "stale-case-version")
        except (ValueError, TypeError, KeyError):
            return None, "invalid"
    case_rows = {}
    keys = {"automation": {}, "manual": {}}
    for node in cases:
        modes = {}
        for mode, predicate, results in (("automation", "automation-binding", native), ("manual", "manual-binding", manual)):
            key, mapping = binding(node, predicate, mode)
            if key is not None:
                if key in keys[mode]:
                    raise ValueError("Same execution ID mapped to multiple graph cases: " + mode)
                keys[mode][key] = node
            observed = results.get(key, []) if key is not None else []
            modes[mode] = {"binding": mapping, "identity": key, "status": worst([r["status"] for r in observed]), "runs": observed}
        case_rows[node] = {"id": node, "label": nodes[node]["label"], **modes}
    def scalar(node, predicate, allowed=None):
        vals = {c.get("value") for c in by[(node, predicate)]}
        if len(vals) != 1 or None in vals: return None
        val = next(iter(vals))
        return val if allowed is None or val in allowed else None
    rows = []
    for rid in requirements:
        # Observed behavior alone is not a confirmed expectation.
        acceptance = [c for c in by[(rid, "acceptance")] if c["state"] in ("user-confirmed", "validated") and "value" in c]
        confirmed = len({c["value"] for c in acceptance}) == 1
        linked = sorted(covers[rid])
        row = {"id": rid, "label": nodes[rid]["label"], "acceptance": "confirmed" if confirmed else "unresolved",
               "case_ids": linked, "priority": scalar(rid, "priority", RISK) or "unknown"}
        for mode in ("manual", "automation"):
            mappings = [case_rows[n][mode] for n in linked]
            statuses = [m["status"] for m in mappings]
            row[mode] = {"mapped_cases": sum(m["binding"] == "mapped" for m in mappings),
                         "executed_cases": sum(s in ("passed", "failed") for s in statuses),
                         "status": "failed" if "failed" in statuses else (
                             "passed-selected-cases" if confirmed and statuses and all(s == "passed" for s in statuses)
                             else "incomplete")}
        rows.append(row)
    changed_set = set(changed)
    if changed_set - nodes.keys(): raise ValueError("Unknown changed node")
    impacted = set(changed_set)
    # Reverse dependency graph: a changed dependency can affect its callers/parents.
    for _ in range(len(nodes)):
        growth = {c["subject"] for c in usable if c["predicate"] in DEPENDENCIES and c.get("object") in impacted}
        if growth <= impacted: break
        impacted |= growth
    selected = set(cases) if not changed_set else {c for c in cases if c in impacted or exercised[c] & impacted}
    # Propagate through shared business rules to every linked case, not just
    # the first layer that exposed the changed component.
    for _ in range(len(nodes)+1):
        previous=(len(selected),len(impacted))
        for row in rows:
            if row["id"] in impacted or set(row["case_ids"]) & selected:
                impacted.add(row["id"]);selected.update(row["case_ids"])
        if previous==(len(selected),len(impacted)):break
    def case_priority(cid):
        return min((RISK[r["priority"]] for r in rows if cid in r["case_ids"]), default=4)
    return {"application_id": app, "environment": environment, "revision": revision, "graph_digest": scoped["graph_digest"],
            "requirements": rows, "cases": list(case_rows.values()), "selected_runs": receipts,
            "summary": {"scoped_requirement_inventory": len(rows), "unresolved_acceptance": sum(r["acceptance"] != "confirmed" for r in rows),
                        "no_verified_case_links": sum(not r["case_ids"] for r in rows),
                        "manual_passed_selected_cases": sum(r["manual"]["status"] == "passed-selected-cases" for r in rows),
                        "automation_passed_selected_cases": sum(r["automation"]["status"] == "passed-selected-cases" for r in rows)},
            "regression_preview": {"changed_nodes": sorted(changed_set), "impacted_nodes": sorted(impacted),
                                   "case_ids": sorted(selected, key=lambda c: (case_priority(c), c)),
                                   "review_required": bool(unusable or any(r["acceptance"] != "confirmed" or not r["case_ids"] for r in rows) or (changed_set and not selected))},
            "unusable_claim_ids": unusable,
            "unscoped_requirement_ids": sorted(n for n in nodes if nodes[n]["type"] in ("requirement", "business-rule") and n not in seen_nodes),
            "limitations": ["Only explicitly scoped graph inventory and selected records; not complete app coverage.",
                            "Selected-case pass is not a release decision. Unconfirmed expectations and stale mappings remain gaps.",
                            "Regression selection is a candidate, not permission to execute or omit other tests.",
                            "Run receipt fingerprints are current file fingerprints, not signatures or independent proof of execution."]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--application-root", type=Path, required=True)
    p.add_argument("--environment", required=True); p.add_argument("--revision", required=True)
    p.add_argument("--native-run", action="append", default=[]); p.add_argument("--manual-run", action="append", default=[])
    p.add_argument("--changed-node", action="append", default=[])
    a = p.parse_args()
    try:
        print(json.dumps(analyze(a.application_root, a.environment, a.revision, a.native_run, a.manual_run, a.changed_node), indent=2))
        return 0
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        print("Coverage analysis rejected: " + str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
