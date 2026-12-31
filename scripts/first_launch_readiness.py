#!/usr/bin/env python3
"""First-release discovery and readiness preview. No NFR invention or deployment authority."""
import argparse
import json
import math
import sys
from pathlib import Path
from application_knowledge import scope, load, query, fields, fingerprint, label, identifier, read_json, SHA
from functional_coverage import analyze

# Stable baseline checklist; controls need application-specific criteria, not universal targets.
CHECKS={
 "critical-journeys":("functional","qa-functional-architecture",False,True,"Find critical actors/journeys, expected business outcomes and data rules; trace to selected tests."),
 "access-controls":("security","qa-security",False,True,"Inspect identity, role boundaries, authorization, sensitive data handling and dependency access; verify approved negative tests."),
 "data-integrity":("data","qa-data-quality",False,True,"Identify persistent data, validation, consistency, idempotency, isolation and cleanup obligations."),
 "test-data":("data","qa-test-design",False,True,"Identify synthetic or approved test data, ownership, environment boundaries and cleanup."),
 "latency":("performance","qa-performance-engineering",True,True,"Propose journey-specific latency percentile, measurement window, representative workload and observation method."),
 "transaction-rate":("performance","qa-workload-model",True,True,"Estimate launch traffic ranges from channels and business assumptions; agree transaction unit and peak arrival target before load."),
 "error-rate":("performance","qa-performance",True,True,"Separate system and business failures; agree acceptable error definition, denominator, workload and window."),
 "recovery":("resilience","qa-resilience",True,True,"Identify likely dependency failures; agree recovery objective, data loss tolerance and safe experiment."),
 "observability":("operations","qa-telemetry-correlation",False,True,"Verify redacted logs, traceability, key signals, alerts and operational response ownership."),
 "rollback":("operations","qa-solution-architecture",False,True,"Review deployment steps, rollback feasibility, data migration recovery and decision owners; rehearse only where approved."),
 "support":("operations","qa-reporting",False,True,"Identify production owner, escalation, on-call coverage, runbook and release evidence review."),
 "release-smoke":("functional","qa-test-execution",False,True,"Define authorized candidate-environment smoke tests with explicit business assertions; preserve actual results and blockers."),
 "accessibility":("assurance","qa-accessibility",False,False,"Identify customer-facing UI, applicable criteria, keyboard/assistive technology checks or documented inapplicability."),
 "compatibility":("assurance","qa-test-design",False,False,"Identify supported devices, browser/API consumers, locales and compatibility exclusions."),
 "capacity-cost":("performance","qa-bottleneck-analysis",False,False,"Assess resource limits, scaling behavior, dependency quotas, headroom and cost assumptions without inventing forecasts."),
 "backup-restore":("resilience","qa-resilience",False,False,"Confirm persistence requirements and recovery evidence; document inapplicability for truly stateless components.")
}
METRIC_OPERATORS={"latency":"<=","transaction-rate":">=","error-rate":"<=","recovery":"<="}
STATES={"unknown","proposed","confirmed"}
RESULTS={"not-assessed","observed","failed","verified","not-applicable"}

def evidence(root,refs):
    if not isinstance(refs,list) or len(refs)>12:raise ValueError("Invalid bounded evidence receipts")
    seen=set();out=[]
    for ref in refs:
        fields(ref,("path","sha256"))
        path,sha=ref["path"],ref["sha256"]
        if not isinstance(path,str) or path in seen or not isinstance(sha,str) or not SHA.fullmatch(sha):raise ValueError("Invalid/duplicate evidence receipt")
        seen.add(path)
        try:actual=fingerprint(root,path)
        except (OSError,ValueError):actual=None
        out.append({**ref,"status":"verified" if actual==sha else "missing-or-changed"})
    return out

def quantity(row,threshold=False):
    fields(row,("metric","value","unit","window","workload")+(("operator",) if threshold else ()))
    for k in ("metric","unit","window","workload"):label(row[k],160)
    v=row["value"]
    if type(v) not in (int,float) or not math.isfinite(v) or v<0:raise ValueError("Numeric criterion/measurement must be finite and nonnegative")
    if threshold and row["operator"] not in ("<=",">="):raise ValueError("Unsupported criterion comparator")
    return row

def preview(root,environment,revision,record=None,native_refs=(),manual_refs=()):
    root,app=scope(Path(root));identifier(environment);label(revision,128)
    if record is None:record={"schema_version":"1.0","application_id":app,"environment":environment,"revision":revision,
                              "documents":{"business_requirements":"unknown","nfr":"unknown"},"checks":[]}
    fields(record,("schema_version","application_id","environment","revision","documents","checks"))
    if record["schema_version"]!="1.0" or (record["application_id"],record["environment"],record["revision"])!=(app,environment,revision):
        raise ValueError("First-launch record must match exact application/environment/revision")
    docs=record["documents"];fields(docs,("business_requirements","nfr"))
    if any(v not in ("unknown","missing","partial","available") for v in docs.values()):raise ValueError("Invalid document availability")
    if not isinstance(record["checks"],list) or len(record["checks"])>len(CHECKS):raise ValueError("Invalid readiness check inventory")
    supplied={}
    for row in record["checks"]:
        fields(row,("check_id","criterion_state","assessment","evidence"),("criterion","decision","threshold","measurement","reason"))
        cid=row["check_id"]
        if cid not in CHECKS or cid in supplied:raise ValueError("Unknown/duplicate check")
        if row["criterion_state"] not in STATES or row["assessment"] not in RESULTS:raise ValueError("Invalid readiness state")
        supplied[cid]=row
    g=load(root,app);view=query(root,g,environment=environment,revision=revision)
    coverage=analyze(root,environment,revision,native_refs=native_refs,manual_refs=manual_refs)
    if coverage["graph_digest"]!=view["graph_digest"]:raise ValueError("Application graph changed; re-preview")
    results=[];blockers=[];review=[]
    for cid,(domain,role,numeric,mandatory,discovery) in CHECKS.items():
        row=supplied.get(cid,{"criterion_state":"unknown","assessment":"not-assessed","evidence":[]})
        state,assessment=row["criterion_state"],row["assessment"]
        criterion=row.get("criterion")
        if criterion is not None:label(criterion,500)
        if state!="unknown" and not criterion:raise ValueError("Proposed/confirmed criterion needs explicit wording")
        refs=evidence(root,row["evidence"]);current=bool(refs) and all(e["status"]=="verified" for e in refs)
        decision=row.get("decision");decision_refs=[];decision_current=False
        if decision is not None:
            fields(decision,("owner_role","evidence","summary"))
            label(decision["owner_role"],160);label(decision["summary"],500)
            decision_refs=evidence(root,decision["evidence"])
            decision_current=bool(decision_refs) and all(e["status"]=="verified" for e in decision_refs)
        if state=="confirmed" and not decision:raise ValueError("Confirmed criterion requires an accountable decision reference")
        if assessment in ("observed","verified","failed") and not refs:raise ValueError("Claimed assessment needs actual evidence receipts")
        threshold=quantity(row["threshold"],True) if "threshold" in row else None
        measurement=quantity(row["measurement"]) if "measurement" in row else None
        if threshold and state=="unknown":raise ValueError("Unknown criterion cannot carry an invented threshold")
        if measurement and (not refs or assessment not in ("observed","verified","failed")):raise ValueError("Measurement requires actual observation evidence")
        if threshold and (not numeric or threshold["operator"]!=METRIC_OPERATORS[cid]):raise ValueError("Metric gate comparator/type mismatch")
        if measurement and not numeric:raise ValueError("Metric reading on qualitative check")
        if numeric and state=="confirmed" and not threshold:raise ValueError("Confirmed numeric criterion requires exact threshold, unit, window and workload")
        comparison="not-assessed"
        if threshold and measurement:
            comparable=all(threshold[k]==measurement[k] for k in ("metric","unit","window","workload"))
            if not comparable:comparison="incomparable"
            elif state!="confirmed" or not decision_current:comparison="provisional-only"
            elif not current:comparison="missing-or-changed"
            else:
                passed=measurement["value"]<=threshold["value"] if threshold["operator"]=="<=" else measurement["value"]>=threshold["value"]
                comparison="within-confirmed-target" if passed else "outside-confirmed-target"
        if assessment=="not-applicable":
            if mandatory:raise ValueError("Mandatory first-launch check cannot be excluded")
            if not row.get("reason") or not decision:raise ValueError("Inapplicability needs rationale and accountable decision")
            label(row["reason"],500)
            status="not-applicable" if decision_current else "unresolved"
        elif assessment=="failed":
            status="failed" if current else "stale-evidence"
        elif not current and refs:status="stale-evidence"
        elif state!="confirmed" or not decision_current:status="criterion-unconfirmed"
        elif comparison=="outside-confirmed-target":status="failed"
        elif assessment=="verified" and current and (not numeric or comparison=="within-confirmed-target"):status="evidence-ready"
        elif assessment=="verified" and numeric:status="measurement-unverified"
        else:status="not-verified"
        if status not in ("evidence-ready","not-applicable"):
            (blockers if mandatory or status=="failed" else review).append({"check_id":cid,"status":status,"next_step":discovery})
        results.append({"check_id":cid,"domain":domain,"role":role,"mandatory":mandatory,"criterion_state":state,"criterion":criterion,
                        "assessment":assessment,"result":status,"threshold":threshold,"measurement":measurement,
                        "comparison":comparison,"source_evidence":refs,"decision_evidence":decision_refs,"next_step":discovery})
    native_failed=[{"run_id":r["run_id"],"kind":r["kind"]} for r in coverage["selected_runs"] if r.get("status")=="failed"]
    if native_failed:blockers.append({"check_id":"native-regression","status":"failed","next_step":"Investigate original functional failure; retain a separate verified retest."})
    if coverage["summary"]["unresolved_acceptance"] or coverage["summary"]["no_verified_case_links"] or not coverage["requirements"]:
        blockers.append({"check_id":"requirement-coverage","status":"unresolved","next_step":"Confirm critical acceptance and link known cases; a recording or passing test is not sign-off."})
    elif any(r["automation"]["status"]=="failed" or r["manual"]["status"]=="failed" for r in coverage["requirements"]):
        blockers.append({"check_id":"requirement-coverage","status":"failed","next_step":"Resolve functional failure evidence before readiness review."})
    elif any(not any(r[m]["status"]=="passed-selected-cases" for m in ("manual","automation")) for r in coverage["requirements"]):
        blockers.append({"check_id":"requirement-coverage","status":"not-verified","next_step":"Run only approved applicable critical cases; do not treat test design or mappings as passing evidence."})
    question_groups=[]
    if any(x["check_id"] in ("critical-journeys","requirement-coverage","data-integrity","access-controls","test-data") for x in blockers):
        question_groups.append("Who can confirm the critical user outcomes, access scope and data obligations? Present a concise sourced draft rather than a long intake form.")
    if any(x["check_id"] in ("latency","transaction-rate","error-rate","recovery") for x in blockers):
        question_groups.append("What launch traffic range, response/error objectives and recovery tolerance can the accountable owner approve? Show proposed ranges and evidence, not invented NFRs.")
    if any(x["check_id"] in ("observability","rollback","support","release-smoke") for x in blockers):
        question_groups.append("Who owns the candidate environment, monitoring, rollback and release decision, and what bounded smoke/verification effects are authorized?")
    return {"application_id":app,"environment":environment,"revision":revision,"document_availability":docs,
            "first_launch_status":"blocked-or-unverified" if blockers else ("review-required" if review else "evidence-ready-for-owner-review"),
            "release_authorized":False,"selected_functional_coverage":coverage["summary"],"native_failed_runs":native_failed,
            "checks":results,"blocking_gaps":blockers,"review_gaps":review,
            "owner_decision_groups":question_groups,
            "safe_next_actions":["Inspect available source, architecture, API contracts, config and existing tests read-only.","Propose candidate business rules and draft NFRs with provenance; capture observed behavior only in an authorized isolated sandbox.","Prepare a small bounded measurement plan and release-readiness checklist; obtain exact authorization before active tests or changes."],
            "limitations":["No approved NFR is inferred from observed values or generic industry examples.","Evidence/check receipts and owner decisions are caller-provided local records, not independently authenticated signatures.","No deployment, real load, fault injection, security scanning, go-live approval or production certification is performed by this preview."]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--application-root",type=Path,required=True)
    p.add_argument("--environment",required=True);p.add_argument("--revision",required=True)
    p.add_argument("--record");p.add_argument("--native-run",action="append",default=[]);p.add_argument("--manual-run",action="append",default=[])
    a=p.parse_args()
    try:
        root,_=scope(a.application_root)
        profile=None
        if a.record:
            before=fingerprint(root,a.record);profile=read_json(root/a.record)
            if fingerprint(root,a.record)!=before:raise ValueError("Readiness record changed during read")
        print(json.dumps(preview(root,a.environment,a.revision,profile,a.native_run,a.manual_run),indent=2))
        return 0
    except (ValueError,OSError,KeyError,TypeError,AttributeError,OverflowError) as exc:
        print("First-launch preview rejected: "+str(exc),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
