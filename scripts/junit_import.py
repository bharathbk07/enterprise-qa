"""Bounded JUnit XML normalization with conservative attempt-history semantics."""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from application_knowledge import scope, fingerprint, fields, identifier, label, MAX_JSON
from native_run_checks import check_native, KINDS

COMMON={"failure","error","skipped","system-out","system-err","properties"}
RETRIES={"flakyFailure","flakyError","rerunFailure","rerunError"}
BASE=("application_id","environment","revision","run_id","working_directory","command","execution_kind","started_at","ended_at","runner_exit_code")

def normalize_junit(root,ref,metadata):
    root,app=scope(Path(root))
    fields(metadata,BASE+("runner","suite_scope","expected_test_count","history_mode"),("retry_policy_reference","dialect"))
    if metadata["application_id"]!=app or metadata["execution_kind"] not in KINDS:
        raise ValueError("Application or execution kind mismatch")
    identifier(metadata["run_id"]);identifier(metadata["environment"]);label(metadata["revision"],128)
    runner=label(metadata["runner"],100); suite_scope=identifier(metadata["suite_scope"])
    expected=metadata["expected_test_count"]
    if type(expected) is not int or not 0<=expected<=5000 or type(metadata["runner_exit_code"]) is not int:
        raise ValueError("Bounded independently selected test count and actual runner exit code required")
    mode=metadata["history_mode"];dialect=metadata.get("dialect","generic")
    if mode not in ("single-attempt-confirmed","final-only") or dialect not in ("generic","surefire"):
        raise ValueError("Unsupported JUnit attempt history mode or dialect")
    receipts=[]
    if mode=="single-attempt-confirmed":
        policy=metadata.get("retry_policy_reference")
        if not policy:raise ValueError("Single attempt mode needs inspected no-retry policy evidence")
        receipts.append({"path":policy,"sha256":fingerprint(root,policy)})
    elif "retry_policy_reference" in metadata:
        raise ValueError("Do not supply no-retry proof for final-only mode")
    original=fingerprint(root,ref)
    source=root/ref
    if source.stat().st_size>MAX_JSON:raise ValueError("XML exceeds size bound")
    raw=source.read_bytes()
    if len(raw)>MAX_JSON:raise ValueError("XML exceeds size bound")
    text=raw.decode("utf-8-sig")
    declaration=re.match(r"^\s*<\?xml[^>]*?encoding=['\"]([^'\"]+)['\"]",text,re.I)
    if (declaration and declaration.group(1).lower() not in {"utf-8","utf8"}) or re.search(r"<!\s*(DOCTYPE|ENTITY)\b",text,re.I) or "\x00" in text:
        raise ValueError("Only UTF-8 JUnit XML without DTD/entities is accepted")
    try:tree=ET.fromstring(text)
    except ET.ParseError as exc:raise ValueError("Malformed JUnit XML") from exc
    if tree.tag not in ("testsuites","testsuite"):raise ValueError("Unsupported JUnit root")
    # Never follow file, attachment, property, stderr or stdout content.
    cases=[];details=[];identities=set();all_counts=Counter()
    def parse_case(element):
        if len(cases)>=5000:raise ValueError("JUnit testcase limit exceeded")
        classname=label(element.get("classname"),160);name=label(element.get("name"),400)
        ident=json.dumps([suite_scope,classname,name],ensure_ascii=False,separators=(",",":"))
        if len(ident)>500 or ident in identities:raise ValueError("Duplicate or overlong JUnit testcase identity; choose distinct report scopes")
        identities.add(ident)
        children=[e.tag for e in element];counts=Counter(children);unknown=set(children)-COMMON-RETRIES
        if unknown:raise ValueError("Unsupported JUnit testcase element; review reporter dialect")
        if any(counts[k]>1 for k in ("failure","error","skipped")) or sum(counts[k] for k in ("failure","error","skipped"))>1:
            raise ValueError("Contradictory JUnit testcase outcomes")
        if element.get("failure") and not counts["failure"]:raise ValueError("Failure attribute without corresponding failure element")
        # Unknown outcome attributes must not silently look like passed cases.
        if any(element.get(k) not in (None,"","run","passed","success") for k in ("status","result")):
            raise ValueError("Unsupported JUnit outcome attribute")
        retries=[tag for tag in children if tag in RETRIES]
        if len(retries)>20:raise ValueError("JUnit retry limit exceeded")
        if retries and (dialect!="surefire" or mode=="single-attempt-confirmed"):
            raise ValueError("Retry markers require explicit Surefire final-only dialect; conflict with no-retry mode")
        reported="failure" if counts["failure"] else ("error" if counts["error"] else ("skipped" if counts["skipped"] else "passed"))
        attempts=[];markers=[]
        if retries:
            flaky=all(t in ("flakyFailure","flakyError") for t in retries)
            rerun=all(t in ("rerunFailure","rerunError") for t in retries)
            if flaky and reported=="passed":
                markers=retries+["final-pass"];statuses=["failed"]*len(retries)+["passed"]
            elif rerun and reported in ("failure","error"):
                markers=[reported]+retries;statuses=["failed"]*len(markers)
            else:raise ValueError("Contradictory Surefire retry markers")
            history="explicit-surefire-markers"
        elif reported in ("failure","error"):
            statuses=["failed"];markers=[reported];history="single-attempt-attested" if mode=="single-attempt-confirmed" else "final-only"
        elif reported=="skipped":
            statuses=["not-executed"];markers=[reported];history="skipped"
        elif mode=="single-attempt-confirmed":
            statuses=["passed"];markers=["reported-pass"];history="single-attempt-attested"
        else:
            # XML generally hides retry history. Do not certify an unknown prior outcome.
            statuses=["blocked"];markers=["reported-pass-unknown-history"];history="final-only"
        for status in statuses:attempts.append({"status":status,"evidence_references":[ref]})
        assessed=next(s for s in ("failed","passed","blocked","not-executed") if s in statuses)
        cases.append({"test_id":ident,"status":assessed,"attempts":attempts})
        details.append({"test_id":ident,"classname":classname,"name":name,"reported_outcome":reported,
                        "assessed_status":assessed,"attempt_history":history,"markers":markers})
        return Counter({reported:1})
    def walk(node,depth=0):
        if depth>30:raise ValueError("JUnit suite nesting limit exceeded")
        totals=Counter()
        for child in node:
            if child.tag in ("testsuites","testsuite"):totals.update(walk(child,depth+1))
            elif child.tag=="testcase":totals.update(parse_case(child))
            elif child.tag not in ("properties","system-out","system-err"):
                raise ValueError("Unsupported JUnit suite element")
        for attr,count in (("tests",sum(totals.values())),("failures",totals["failure"]),("errors",totals["error"]),("skipped",totals["skipped"])):
            value=node.get(attr)
            if value is not None and (not re.fullmatch(r"[0-9]{1,8}",value) or int(value)!=count):
                raise ValueError("JUnit aggregate mismatch: "+attr)
        return totals
    all_counts=walk(tree)
    if len(cases)!=expected:raise ValueError("Selected testcase count mismatch; incomplete or extra rows")
    states={t["status"] for t in cases};exit_code=metadata["runner_exit_code"]
    status="failed" if "failed" in states or exit_code!=0 else ("not-executed" if not states or states=={"not-executed"} else ("passed" if states=={"passed"} else "blocked"))
    limits=["Selected JUnit XML rows only; actual command, selection and retry policy supplied by caller; no application-wide success claim.",
            "No attachment, source path, properties, stdout or stderr content copied or followed.",
            "Single-attempt policy is caller-attested with source fingerprint, not enforced by this importer."]
    if mode=="final-only":limits.append("Ordinary reported passes without first-attempt evidence are blocked; explicit Surefire retry failures remain failed.")
    if not cases:limits.append("No selected test results.")
    if states & {"blocked","not-executed"}:limits.append("Blocked or skipped outcomes are not passing coverage.")
    run={"schema_version":"1.0",**{k:metadata[k] for k in BASE},"runner":runner,"status":status,
         "report_references":[ref],"limitations":limits,"tests":cases}
    checked=check_native(run,root)
    if not checked["valid"]:raise ValueError("Normalized JUnit record invalid: "+"; ".join(checked["errors"]))
    if fingerprint(root,ref)!=original or any(fingerprint(root,r["path"])!=r["sha256"] for r in receipts):
        raise ValueError("Report or retry-policy evidence changed during import")
    return {"native_run":run,"source_receipt":{"path":ref,"sha256":original},"retry_policy_receipts":receipts,
            "counts":checked["counts"],"test_inventory":details,"reporter_summary":dict(all_counts),"manual_gate_eligible":False}
