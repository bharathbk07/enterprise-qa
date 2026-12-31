"""Run Node unit plus Playwright API/UI tests; correlate JUnit reports across layers."""
import argparse, json, hashlib, subprocess, os, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from junit_import import normalize_junit
from functional_coverage import analyze
from application_knowledge import scope,load,digest,propose,apply
from native_functional_lab import RULES,MAPPING,PACKAGE,now,write

UNIT={"unit quantity multiplies price":("unit-price","quantity"),"unit empty cart totals zero":("unit-zero","zero"),"unit negative quantity rejected":("unit-negative","negative")}
ALL={**MAPPING,**UNIT}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--output-dir",type=Path,required=True)
    root=parser.parse_args().output_dir.resolve();root.mkdir(exist_ok=False)
    application="multi-runner-checkout";environment="isolated-local-fixture"
    write(root,"application.json",{"application_id":application,"name":"Synthetic checkout, shared pricing implementation"})
    examples=PACKAGE/"recorder/examples"
    fixture=examples/"checkout.spec.mjs";pricing=examples/"pricing.mjs";unit=examples/"pricing.test.mjs"
    config=examples/"playwright.config.mjs";cli=PACKAGE/"recorder/node_modules/playwright/cli.js"
    nodes=[{"id":"price-service","type":"service","label":"Pricing service"}]+[{"id":k,"type":"business-rule","label":v[0]} for k,v in RULES.items()]+[{"id":case,"type":"test-case","label":title} for title,(case,_) in ALL.items()]
    claims=[];scopes={};summaries={}
    for name,fixed in (("baseline",False),("retest",True)):
        revision=hashlib.sha256(pricing.read_bytes()+fixture.read_bytes()+unit.read_bytes()+b"|fixed="+str(fixed).encode()).hexdigest()
        rules=write(root,name+"/rules.json",{"revision":revision,"synthetic_fixture":True,"rules":RULES})
        def claim(n,p,v,source,edge=False,state="validated",role="qa-test-design"):
            return {"subject":n,"predicate":p,("object" if edge else "value"):v,"environment":environment,"revision":revision,"state":state,"source_role":role,"observed_at":now(),"evidence":[source]}
        for rid,(acceptance,priority) in RULES.items():
            claims.append(claim(rid,"acceptance",acceptance,rules,state="suspected" if rid=="tax" else "validated"))
            if priority!="unknown":claims.append(claim(rid,"priority",priority,rules))
        scopes[name]=(revision,[]);summaries[name]={}
        plans=[("unit","node:test","automated-unit",["node","--test","--test-reporter=junit",str(unit)]),
               ("api","playwright-test","automated-contract",["node",str(cli),"test","--config",str(config),"--project=api","--reporter=junit"]),
               ("ui","playwright-test","automated-e2e",["node",str(cli),"test","--config",str(config),"--project=ui","--reporter=junit"])]
        for layer,runner,kind,argv in plans:
            begin=now();proc=subprocess.run(argv,cwd=PACKAGE/"recorder",capture_output=True,encoding="utf-8",timeout=60,env={**os.environ,"EQ_LAB_FIXED":"1" if fixed else "0","EQ_LAB_ARTIFACT_DIR":str(root/name/(layer+"-artifacts"))});end=now()
            ref=name+"/"+layer+".xml";path=root/ref;path.parent.mkdir(exist_ok=True);path.write_text(proc.stdout,encoding="utf-8")
            policy=write(root,name+"/"+layer+"-policy.json",{"synthetic_fixture":True,"selected_count":3,"actual_command":argv,"history":"known Node invocation has no retries; selected Playwright config retries: 0","config_sha256":hashlib.sha256(config.read_bytes()).hexdigest() if layer!="unit" else None})
            metadata={"application_id":application,"environment":environment,"revision":revision,"run_id":name+"-"+layer,"working_directory":str(PACKAGE/"recorder"),"command":argv,"execution_kind":kind,"started_at":begin,"ended_at":end,"runner_exit_code":proc.returncode,"runner":runner,"suite_scope":layer,"expected_test_count":3,"history_mode":"single-attempt-confirmed","retry_policy_reference":policy}
            result=normalize_junit(root,ref,metadata);summaries[name][layer]=result["counts"]
            scopes[name][1].append(write(root,name+"/"+layer+"-native.json",result["native_run"]))
            inventory=write(root,name+"/"+layer+"-inventory.json",result["test_inventory"])
            for t in result["test_inventory"]:
                case,rule=ALL[t["name"]]
                claims += [claim(case,"covers",rule,rules,True),claim(case,"exercises","price-service",rules,True),
                           claim(case,"automation-binding",json.dumps({"runner":runner,"kind":kind,"test_id":t["test_id"]}),inventory,role="qa-framework")]
    root,app=scope(root);b={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":nodes,"claims":claims}
    apply(root,app,b,propose(root,app,load(root,app),b)[1]["graph_digest"])
    assessments={}
    for name,(revision,refs) in scopes.items():
        coverage=analyze(root,environment,revision,refs,changed=["price-service"])
        write(root,name+"/coverage.json",coverage)
        assessments[name]={"summary":coverage["summary"],"requirements":coverage["requirements"],"regression_preview":coverage["regression_preview"]}
    assert sum(v["failed"] for v in summaries["baseline"].values())==3,summaries
    assert sum(v["passed"] for v in summaries["baseline"].values())==5
    assert sum(v["failed"] for v in summaries["retest"].values())==0
    assert sum(v["passed"] for v in summaries["retest"].values())==8
    assert all(v["ui"]["not-executed"]==1 for v in summaries.values())
    assert assessments["baseline"]["summary"]["automation_passed_selected_cases"]==3
    assert assessments["retest"]["summary"]["automation_passed_selected_cases"]==4
    report={"synthetic_fixture":True,"runner_counts":summaries,**assessments,"limitations":"Actual Node unit plus Playwright API/Chromium tests using the same pricing implementation. No live targets, manual execution or real LLM behavior qualification."}
    write(root,"junit-evidence.json",report)
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
