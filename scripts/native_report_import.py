#!/usr/bin/env python3
"""Normalize a selected native Playwright JSON report; never run tests or follow attachments."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from application_knowledge import scope, read_json, fingerprint, fields, identifier, label
from native_run_checks import check_native, KINDS

STATUSES={"passed":"passed","failed":"failed","timedOut":"failed","skipped":"not-executed","interrupted":"blocked"}
SUMMARY={"expected","unexpected","flaky","skipped"}

def import_playwright(root, report_ref, metadata):
    root, app = scope(Path(root))
    fields(metadata, ("application_id","environment","revision","run_id","working_directory","command","execution_kind","started_at","ended_at","runner_exit_code"))
    if metadata["application_id"] != app or metadata["execution_kind"] not in KINDS:
        raise ValueError("Import metadata application or execution kind mismatch")
    identifier(metadata["run_id"]); identifier(metadata["environment"]); label(metadata["revision"],128)
    if type(metadata["runner_exit_code"]) is not int:
        raise ValueError("Actual runner exit code required")
    original_hash=fingerprint(root,report_ref)
    report=read_json(root/report_ref)
    if not isinstance(report,dict) or not isinstance(report.get("suites"),list) or not isinstance(report.get("stats"),dict) or not isinstance(report.get("errors"),list):
        raise ValueError("Not a supported Playwright JSON report")
    results=[]; names=set(); aggregate=Counter(); details=[]; stack=[(s,0) for s in reversed(report["suites"])]
    if len(stack)>5000: raise ValueError("Report suite limit exceeded")
    while stack:
        suite, depth=stack.pop()
        if depth>30 or not isinstance(suite,dict) or not isinstance(suite.get("specs"),list) or not isinstance(suite.get("suites",[]),list):
            raise ValueError("Malformed or deeply nested Playwright suite")
        stack.extend((s,depth+1) for s in reversed(suite.get("suites",[])))
        if len(stack)>5000: raise ValueError("Report suite limit exceeded")
        for spec in suite["specs"]:
            if not isinstance(spec,dict) or not isinstance(spec.get("tests"),list): raise ValueError("Malformed Playwright spec")
            spec_id=identifier(spec.get("id"))
            for test in spec["tests"]:
                if len(results)>=5000: raise ValueError("Report test limit exceeded")
                project=label(test.get("projectId"),160); ident=json.dumps([project,spec_id],separators=(",",":"),ensure_ascii=False)
                if ident in names: raise ValueError("Duplicate native test identity; repeated tests need separate import scope")
                names.add(ident)
                expected=test.get("expectedStatus"); outcome=test.get("status")
                if outcome not in SUMMARY or expected not in STATUSES or not isinstance(test.get("results"),list) or len(test["results"])>20:
                    raise ValueError("Malformed or unsupported Playwright test outcome")
                aggregate[outcome]+=1; attempts=[]; raw=[]
                for i, attempt in enumerate(test["results"]):
                    native=attempt.get("status")
                    if native not in STATUSES or type(attempt.get("retry")) is not int or attempt["retry"]!=i:
                        raise ValueError("Missing/unknown attempt outcome or retry sequence")
                    normalized=STATUSES[native]
                    # Expected-failure cases must not inflate passing product coverage.
                    if native=="passed" and (expected!="passed" or outcome=="unexpected"): normalized="failed"
                    attempts.append({"status":normalized,"evidence_references":[report_ref]})
                    raw.append({"retry":i,"native_status":native,"assessed_status":normalized})
                states={a["status"] for a in attempts}
                if outcome=="skipped" and states & {"passed","failed"}: raise ValueError("Skipped test contradicts executed attempts")
                if outcome=="flaky" and not ({"failed","passed"} <= states): raise ValueError("Flaky summary without failure/pass attempts")
                if outcome=="unexpected" and "failed" not in states and "blocked" not in states: raise ValueError("Unexpected status without failing/interrupted attempt")
                if outcome=="expected" and not attempts: raise ValueError("Expected test without attempts")
                status=next((s for s in ("failed","passed","blocked","not-executed") if s in states),"not-executed")
                results.append({"test_id":ident,"status":status,"attempts":attempts})
                details.append({"test_id":ident,"project":label(test.get("projectName") or project,160),
                                "title":label(spec.get("title"),400),"reporter_outcome":outcome,"expected_status":expected,"attempts":raw})
    for key in SUMMARY:
        count=report["stats"].get(key)
        if type(count) is not int or count<0 or aggregate[key]!=count:
            raise ValueError("Reporter statistics do not match included test rows; partial/filtered report not supported")
    exit_code=metadata["runner_exit_code"]
    statuses={t["status"] for t in results}
    # Native exit may be zero after retry or expected failure: retain assessed failure.
    status="failed" if ("failed" in statuses or exit_code!=0) else ("not-executed" if not statuses or statuses=={"not-executed"} else ("passed" if statuses=={"passed"} else "blocked"))
    if report["errors"] and status!="failed":
        raise ValueError("Global reporter errors without a failed execution")
    limitations=["Selected complete Playwright report only; runner metadata supplied by caller; no proof of application-wide success.",
                 "Expected failures and flaky retries retain failing assessed outcomes. Attachments, stderr, stdout and raw errors are not traversed or copied."]
    if report["errors"]: limitations.append("Global reporter errors present; inspect the selected raw report.")
    if not results: limitations.append("Empty test collection.")
    if statuses & {"blocked","not-executed"}: limitations.append("Skipped/interrupted outcomes are not passing coverage.")
    normalized={"schema_version":"1.0",**metadata,"runner":"playwright-test","status":status,"report_references":[report_ref],
                "limitations":limitations,"tests":results}
    checked=check_native(normalized,root)
    if not checked["valid"]: raise ValueError("Normalized report invalid: "+"; ".join(checked["errors"]))
    if fingerprint(root,report_ref)!=original_hash: raise ValueError("Report changed during import")
    return {"native_run":normalized,"source_receipt":{"path":report_ref,"sha256":original_hash},"counts":checked["counts"],
            "test_inventory":details,"reporter_summary":dict(aggregate),"manual_gate_eligible":False}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--application-root",type=Path,required=True)
    p.add_argument("--report",required=True);p.add_argument("--metadata",required=True)
    p.add_argument("--format",choices=("playwright-json","junit-xml"),default="playwright-json")
    args=p.parse_args()
    try:
        root,_=scope(args.application_root);fingerprint(root,args.metadata)
        metadata=read_json(root/args.metadata)
        if args.format=="junit-xml":
            from junit_import import normalize_junit
            result=normalize_junit(root,args.report,metadata)
        else:result=import_playwright(root,args.report,metadata)
        print(json.dumps(result,indent=2))
        return 0
    except (ValueError,OSError,TypeError,KeyError,AttributeError) as exc:
        print("Native report import rejected: "+str(exc),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
