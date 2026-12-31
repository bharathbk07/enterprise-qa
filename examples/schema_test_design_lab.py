"""Actual owned loopback fixture verifies selected schema recipes; no external app access."""
import argparse
import json
import threading
import sys
import http.client
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from schema_test_design import preview
from application_discovery import preview as discover
from application_knowledge import apply

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output-dir",type=Path,required=True);root=p.parse_args().output_dir.resolve();root.mkdir(exist_ok=False)
    def save(name,obj):(root/name).write_text(json.dumps(obj,indent=2)+"\n",encoding="utf-8")
    save("application.json",{"application_id":"synthetic-cart"})
    schema={"openapi":"3.1.0","paths":{"/cart":{"post":{"requestBody":{"required":True,"content":{"application/json":{"schema":{"type":"object","required":["quantity"],"properties":{"quantity":{"type":"integer","minimum":1,"maximum":5},"nickname":{"type":"string","minLength":2,"maxLength":8}},"additionalProperties":False}}}},"responses":{"200":{},"400":{}}}}}}
    save("openapi.json",schema)
    d=discover(root,"local","fixture-1","2026-12-31T19:00:00Z",contract="openapi.json")
    apply(root,"synthetic-cart",d["batch"],d["preview"]["graph_digest"])
    r=preview(root,"local","fixture-1","openapi.json");save("draft-cases.json",r)
    by={x["category"]:x for x in r["cases"] if x["field"]=="quantity"}
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            data=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            # Deliberate defect: absent required quantity incorrectly defaults to 1.
            q=data.get("quantity",1)
            code=200 if type(q) is int and 1<=q<=5 else 400
            self.send_response(code);self.end_headers()
        def log_message(self,*args):pass
    srv=ThreadingHTTPServer(("127.0.0.1",0),Handler);worker=threading.Thread(target=srv.serve_forever,daemon=True);worker.start()
    results=[]
    try:
        for category,expected in (("at-minimum",200),("below-minimum",400),("required-omission",400)):
            case=by[category];payload={"quantity":2,"nickname":"QA"}
            if case["mutation"]["action"]=="omit-field":payload.pop("quantity")
            else:payload["quantity"]=case["mutation"]["value"]
            conn=http.client.HTTPConnection("127.0.0.1",srv.server_port,timeout=3)
            try:
                conn.request("POST","/cart",json.dumps(payload),{"Content-Type":"application/json"});resp=conn.getresponse();actual=resp.status;resp.read()
            finally:conn.close()
            # The synthetic fixture owner explicitly defines expected status in this lab only;
            # the generated draft itself has no expected HTTP status and remains unexecuted.
            results.append({"case_id":case["case_id"],"category":category,"fixture_expectation":expected,"actual_status":actual,"status":"passed" if actual==expected else "failed"})
    finally:srv.shutdown();srv.server_close();worker.join(timeout=3)
    out={"scope":"synthetic owned loopback API, reviewed fixture-specific assertions, no real customer data or Git","draft_cases":r["summary"]["draft_cases"],"graph_linked_cases":r["summary"]["graph_linked_cases"],"actual_tests":len(results),"passed":sum(x["status"]=="passed" for x in results),"failed":sum(x["status"]=="failed" for x in results),"confirmed_business_expectations":0,"draft_case_execution_status_unchanged":all(x["execution_status"]=="not-executed" for x in r["cases"]),"actual_fixture_results":results,"release_authorized":False}
    assert out["passed"]==2 and out["failed"]==1
    save("fixture-evidence.json",out);print(json.dumps(out,indent=2))
if __name__=="__main__":main()
