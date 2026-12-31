"""Local first-release fixture with no business/NFR documents: observe, don't certify."""
import argparse,json,math,subprocess,sys,threading,time,urllib.request
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from first_launch_readiness import preview
from junit_import import normalize_junit
from application_knowledge import scope,load,digest,propose,apply,fingerprint
from native_functional_lab import now,write

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output-dir",type=Path,required=True)
    root=p.parse_args().output_dir.resolve();root.mkdir(exist_ok=False)
    app="first-launch-shop";env="isolated-local-fixture";revision="synthetic-first-release-1"
    write(root,"application.json",{"application_id":app,"name":"Synthetic shop first launch"})
    # Source and pre-existing developer tests are observations, not signed business requirements.
    (root/"pricing.mjs").write_text("export const total=q=>q?100:0;\n",encoding="utf-8")
    (root/"pricing.test.mjs").write_text("""import {test} from 'node:test';import assert from 'node:assert/strict';import {total} from './pricing.mjs';test('developer quantity expectation',()=>assert.equal(total(2),200));test('developer zero expectation',()=>assert.equal(total(0),0));""",encoding="utf-8")
    argv=["node","--test","--test-reporter=junit","pricing.test.mjs"];begin=now()
    proc=subprocess.run(argv,cwd=root,capture_output=True,encoding="utf-8",timeout=30);end=now()
    (root/"unit.xml").write_text(proc.stdout,encoding="utf-8")
    policy=write(root,"retry-policy.json",{"actual_command":argv,"selection_count":2,"retry_policy":"no retry option in selected Node invocation"})
    meta={"application_id":app,"environment":env,"revision":revision,"run_id":"developer-tests","runner":"node:test","working_directory":str(root),"command":argv,"execution_kind":"automated-unit","started_at":begin,"ended_at":end,"runner_exit_code":proc.returncode,"suite_scope":"pricing","expected_test_count":2,"history_mode":"single-attempt-confirmed","retry_policy_reference":policy}
    native=normalize_junit(root,"unit.xml",meta)
    record=write(root,"native-run.json",native["native_run"])
    inventory=write(root,"test-inventory.json",native["test_inventory"])
    discovery=write(root,"discovery.json",{"documents":"missing","observations":["Pricing source exists","Developer tests expect quantity multiplied and zero totals zero","No product-owner acceptance or launch objectives supplied"],"source":["pricing.mjs","pricing.test.mjs"]})
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200);self.send_header("Content-Type","application/json");self.end_headers();self.wfile.write(b'{"status":"ok"}')
        def log_message(self,*args):pass
    server=ThreadingHTTPServer(("127.0.0.1",0),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    samples=[]
    try:
        # Eight sequential bounded requests to the isolated fixture, explicitly not load test.
        for _ in range(8):
            start=time.perf_counter()
            with opener.open("http://127.0.0.1:"+str(server.server_port)+"/health",timeout=2) as response:
                assert response.status==200;response.read()
            samples.append(round((time.perf_counter()-start)*1000,4))
    finally:
        server.shutdown();server.server_close();thread.join(timeout=2)
    p95=sorted(samples)[math.ceil(.95*len(samples))-1]
    metric={"metric":"p95-response-time","unit":"ms","value":p95,"window":"eight sequential observations","workload":"one local sequential client"}
    measurement_ref=write(root,"health-observation.json",{"metric":metric,"samples_ms":samples,"sample_count":len(samples),"scope":"isolated local /health only; nearest-rank p95; not workload or production evidence"})
    graph_nodes=[{"id":n,"type":t,"label":l} for n,t,l in [("quantity-rule","business-rule","Developer quantity expectation"),("zero-rule","business-rule","Developer zero expectation"),("quantity-case","test-case","Quantity developer test"),("zero-case","test-case","Zero developer test")]]
    claims=[]
    def claim(s,p,val,ref,edge=False,state="observed"):
        return {"subject":s,"predicate":p,("object" if edge else "value"):val,"environment":env,"revision":revision,"state":state,"source_role":"qa-test-design","observed_at":now(),"evidence":[ref]}
    for rule,text in [("quantity-rule","Developer expects 200 for two items"),("zero-rule","Developer expects zero for zero items")]:
        claims.append(claim(rule,"acceptance",text,discovery,state="observed"))
    for t in native["test_inventory"]:
        quantity="quantity" in t["name"];case="quantity-case" if quantity else "zero-case";rule="quantity-rule" if quantity else "zero-rule"
        claims.extend([claim(case,"covers",rule,discovery,True),claim(case,"automation-binding",json.dumps({"runner":"node:test","kind":"automated-unit","test_id":t["test_id"]}),inventory)])
    root,app=scope(root);batch={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":graph_nodes,"claims":claims}
    apply(root,app,batch,propose(root,app,load(root,app),batch)[1]["graph_digest"])
    def ev(ref):return [{"path":ref,"sha256":fingerprint(root,ref)}]
    profile={"schema_version":"1.0","application_id":app,"environment":env,"revision":revision,
             "documents":{"business_requirements":"missing","nfr":"missing"},
             "checks":[{"check_id":"critical-journeys","criterion_state":"proposed","criterion":"Confirm developer-stated pricing behavior with accountable product owner","assessment":"observed","evidence":ev(discovery)},
                       {"check_id":"latency","criterion_state":"proposed","criterion":"Agree journey-specific percentile, peak workload and window; health probe is only an observation","assessment":"observed","evidence":ev(measurement_ref),"measurement":metric},
                       {"check_id":"release-smoke","criterion_state":"proposed","criterion":"Confirm critical candidate-environment smoke scope","assessment":"failed","evidence":ev(record)}]}
    write(root,"first-launch-profile.json",profile)
    output=preview(root,env,revision,profile,[record])
    assert output["first_launch_status"]=="blocked-or-unverified" and output["release_authorized"] is False
    assert output["selected_functional_coverage"]["unresolved_acceptance"]==2 and native["counts"]["failed"]==1
    assert next(r for r in output["checks"] if r["check_id"]=="latency")["comparison"]=="not-assessed"
    evidence={"synthetic_fixture":True,"developer_test_counts":native["counts"],"observed_health_sample_count":8,
              "observed_health_metric":metric,**output,"limitation":"Actual local developer tests and eight sequential health observations; missing business/NFR documents; no load, prod or authorization."}
    write(root,"first-launch-evidence.json",evidence)
    print(json.dumps(evidence,indent=2))
if __name__=="__main__":main()
