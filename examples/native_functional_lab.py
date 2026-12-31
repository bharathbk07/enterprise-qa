"""Execute the isolated native Playwright API/UI lab, import reports and generate coverage."""
import argparse, base64, hashlib, html, json, os, shutil, subprocess, sys
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from native_report_import import import_playwright
from functional_coverage import analyze
from application_knowledge import scope, load, digest, propose, apply

PACKAGE=Path(__file__).resolve().parents[1]
RULES={
    "quantity":("Quantity multiplies unit price","critical"),
    "negative":("Reject negative quantity with HTTP 400","high"),
    "permission":("Reject unauthorized role with HTTP 403","critical"),
    "zero":("Zero items totals zero","high"),
    "tax":("Tax policy awaiting confirmation","unknown"),
}
MAPPING={
    "API: quantity multiplies price":("api-price","quantity"),
    "API: invalid negative quantity":("api-negative","negative"),
    "API: unauthorized role is forbidden":("api-auth","permission"),
    "UI: quantity total visible":("ui-price","quantity"),
    "UI: zero quantity is empty cart":("ui-zero","zero"),
    "UI: tax policy unresolved":("ui-tax","tax"),
}
def now():return datetime.now(timezone.utc).isoformat()
def write(root,ref,data):
    p=root/ref;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
    return ref

def render(results, counts, root):
    def esc(v):return html.escape(str(v),quote=True)
    colors={"passed-selected-cases":"ok","failed":"bad","incomplete":"pending"}
    table=[]
    for old,new in zip(results["baseline"]["requirements"],results["retest"]["requirements"]):
        table.append("<tr><td>"+esc(old["label"])+"</td><td>"+esc(old["priority"])+"</td>"+
            "".join('<td><span class="'+colors[r["automation"]["status"]]+'">'+esc(r["automation"]["status"].replace("-selected-cases"," (selected)"))+"</span></td>" for r in (old,new))+"</tr>")
    content = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Enterprise QA functional lab</title>
<style>body{font:16px system-ui;color:#172334;background:#edf2f7;margin:0;padding:32px}main{max-width:1050px;margin:auto}header{background:#17345a;color:#fff;padding:28px;border-radius:16px}header p{opacity:.85}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:20px 0}.card,section{background:white;border-radius:14px;padding:20px;border:1px solid #dce3eb}.big{font-size:38px;font-weight:800}small{color:#506176}table{width:100%;border-collapse:collapse;text-align:left}td,th{padding:12px 8px;border-bottom:1px solid #e3e9f0}.ok,.bad,.pending{padding:6px 10px;border-radius:9px;display:inline-block;white-space:nowrap}.ok{background:#def7eb;color:#0d5936}.bad{background:#fee2e2;color:#a01c1c}.pending{background:#fff1cd;color:#795004}.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:15px}img{width:100%;border-radius:10px;border:1px solid #dce3eb}.muted{font-size:14px;color:#506176}section{margin:16px 0}</style>
<main><header><h1>Functional evidence, not just a test count</h1><p>Actual native Playwright API + Chromium UI runs · isolated checkout fixture</p></header>
<div class="grid"><div class="card"><small>Baseline tests</small><div class="big">2 failed</div><small>3 passed · 1 skipped</small></div><div class="card"><small>Revised tests</small><div class="big">5 passed</div><small>0 failed · 1 skipped</small></div><div class="card"><small>Unresolved requirement</small><div class="big">1</div><small>Tax policy · not certified</small></div><div class="card"><small>Manual tests executed</small><div class="big">0</div><small>Separate from automation</small></div></div>
<section><h2>Requirement traceability</h2><table><thead><tr><th>Business rule</th><th>Risk</th><th>Original revision</th><th>Revised revision</th></tr></thead><tbody>"""+''.join(table)+"""</tbody></table><p class="muted">Each outcome is scoped to selected cases, not a claim of complete application coverage.</p></section>
<section><h2>Observed browser evidence</h2><div class="shots"><div><h3>Original · incorrect total</h3><img src="media/native-checkout-baseline.png" alt="Actual synthetic checkout UI showing total 100 for quantity two"></div><div><h3>Revised · correct total</h3><img src="media/native-checkout-retest.png" alt="Actual synthetic checkout UI showing total 200 for quantity two"></div></div></section>
<section><h2>What this proves</h2><p>API returned HTTP 200 with the wrong business value, and the UI displayed the same defect. The revised fixture passed both checks. Invalid quantity and role tests remained passing. Tax is skipped because the expectation is unresolved. No external application, load test, manual test, or model evaluation was run.</p></section></main></html>"""
    old,new=counts["baseline"],counts["retest"]
    content=content.replace("2 failed",f'{old["failed"]} failed').replace("3 passed · 1 skipped",f'{old["passed"]} passed · {old["not-executed"]} not executed').replace("5 passed",f'{new["passed"]} passed').replace("0 failed · 1 skipped",f'{new["failed"]} failed · {new["not-executed"]} not executed')
    for run in ("baseline","retest"):
        name="native-checkout-"+run+".png"
        data=base64.b64encode((root/"media"/name).read_bytes()).decode("ascii")
        content=content.replace("media/"+name,"data:image/png;base64,"+data)
    return content


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--output-dir",type=Path,required=True)
    args=parser.parse_args();root=args.output_dir.resolve();root.mkdir(exist_ok=False)
    app="native-checkout-lab";environment="isolated-local-fixture"
    write(root,"application.json",{"application_id":app,"name":"Synthetic checkout"})
    cli=PACKAGE/"recorder/node_modules/playwright/cli.js";config=PACKAGE/"recorder/examples/playwright.config.mjs"
    fixture=PACKAGE/"recorder/examples/checkout.spec.mjs"
    nodes=[{"id":"price-service","type":"service","label":"Pricing service"}]
    nodes += [{"id":k,"type":"business-rule","label":v[0]} for k,v in RULES.items()]
    nodes += [{"id":case,"type":"test-case","label":title} for title,(case,_) in MAPPING.items()]
    claims=[]; scopes={}; summaries={}
    for run,fixed in [("baseline",False),("retest",True)]:
        revision=hashlib.sha256(fixture.read_bytes()+(fixture.parent/"pricing.mjs").read_bytes()+b"|fixed="+str(fixed).encode()).hexdigest()
        rule_ref=write(root,run+"/rules.json",{"scope":"synthetic fixture acceptance","revision":revision,"rules":RULES})
        def claim(sub,pred,value,ref,edge=False,state="validated",role="qa-test-design"):
            return {"subject":sub,"predicate":pred,("object" if edge else "value"):value,"environment":environment,"revision":revision,"state":state,"source_role":role,"observed_at":now(),"evidence":[ref]}
        for rule,(acceptance,priority) in RULES.items():
            claims.append(claim(rule,"acceptance",acceptance,rule_ref,state="suspected" if rule=="tax" else "validated"))
            if priority!="unknown":claims.append(claim(rule,"priority",priority,rule_ref))
        scopes[run]=(revision,[])
        counts={"passed":0,"failed":0,"blocked":0,"not-executed":0}
        for project,kind in [("api","automated-contract"),("ui","automated-e2e")]:
            artifact_dir=root/run/(project+"-artifacts")
            command=["node",str(cli),"test","--config",str(config),"--project="+project]
            begin=now();proc=subprocess.run(command,cwd=PACKAGE/"recorder",capture_output=True,encoding="utf-8",timeout=60,env={**os.environ,"EQ_LAB_FIXED":"1" if fixed else "0","EQ_LAB_ARTIFACT_DIR":str(artifact_dir)});end=now()
            raw=root/run/(project+".json");raw.parent.mkdir(parents=True,exist_ok=True);raw.write_text(proc.stdout,encoding="utf-8")
            metadata={"application_id":app,"environment":environment,"revision":revision,"run_id":run+"-"+project,"working_directory":str(PACKAGE/"recorder"),"command":command,"execution_kind":kind,"started_at":begin,"ended_at":end,"runner_exit_code":proc.returncode}
            import_result=import_playwright(root,raw.relative_to(root).as_posix(),metadata)
            ref=write(root,run+"/"+project+"-native.json",import_result["native_run"])
            scopes[run][1].append(ref)
            inventory=write(root,run+"/"+project+"-inventory.json",import_result["test_inventory"])
            for k,v in import_result["counts"].items():counts[k]+=v
            for row in import_result["test_inventory"]:
                case,rule=MAPPING[row["title"]]
                claims += [claim(case,"covers",rule,rule_ref,True),claim(case,"exercises","price-service",rule_ref,True),
                           claim(case,"automation-binding",json.dumps({"runner":"playwright-test","kind":kind,"test_id":row["test_id"]}),inventory,role="qa-framework")]
            if project=="ui":
                screenshots=list(artifact_dir.rglob("checkout.png"))
                if len(screenshots)!=1:raise ValueError("Expected one actual browser screenshot")
                target=root/"media"/("native-checkout-"+run+".png");target.parent.mkdir(exist_ok=True);shutil.copyfile(screenshots[0],target)
        summaries[run]=counts
    root,app=scope(root)
    batch={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":nodes,"claims":claims}
    preview=propose(root,app,load(root,app),batch)[1];apply(root,app,batch,preview["graph_digest"])
    reports={}
    for run,(revision,refs) in scopes.items():
        reports[run]=analyze(root,environment,revision,refs,changed=["price-service"])
        write(root,run+"/coverage.json",reports[run])
    assert summaries["baseline"]=={"passed":3,"failed":2,"blocked":0,"not-executed":1},summaries
    assert summaries["retest"]=={"passed":5,"failed":0,"blocked":0,"not-executed":1},summaries
    assert reports["baseline"]["summary"]["automation_passed_selected_cases"]==3
    assert reports["retest"]["summary"]["automation_passed_selected_cases"]==4
    assert all(r["summary"]["unresolved_acceptance"]==1 and r["summary"]["manual_passed_selected_cases"]==0 for r in reports.values())
    report={"synthetic_fixture":True,"test_counts":summaries,**{k:{"summary":v["summary"],"requirements":v["requirements"],"regression_preview":v["regression_preview"]} for k,v in reports.items()},
            "limitations":"Actual native Playwright API and Chromium tests against loopback; no manual execution, no production or LLM-client qualification."}
    write(root,"evidence.json",report)
    (root/"native-functional-demo.html").write_text(render(reports,summaries,root),encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
