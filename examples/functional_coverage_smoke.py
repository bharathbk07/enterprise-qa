"""Actual local synthetic cart baseline/retest; build a scoped functional coverage preview."""
import argparse, json, subprocess, sys
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from application_knowledge import scope, load, digest, propose, apply
from functional_coverage import analyze

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir", type=Path, required=True)
    args=p.parse_args()
    subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("application_knowledge_smoke.py")), "--output-dir", str(args.output_dir)], check=True, capture_output=True)
    root, app=scope(args.output_dir)
    summary=json.loads((root/"summary.json").read_text())
    base, fixed=summary["baseline_revision"], summary["retest_revision"]
    environment="isolated-local-fixture"
    rules={"quantity-rule":"Quantity multiplies unit price", "empty-rule":"Empty cart totals zero", "tax-rule":"Unconfirmed tax policy"}
    cases={"quantity-case":"Two-item price assertion","empty-case":"Empty cart assertion"}
    new_nodes=[{"id":"empty-rule","type":"business-rule","label":rules["empty-rule"]},{"id":"tax-rule","type":"requirement","label":rules["tax-rule"]},{"id":"empty-case","type":"test-case","label":cases["empty-case"]}]
    facts=[]
    for revision, run in [(base,"baseline"),(fixed,"retest")]:
        # Fixture rules are independent of observed results, and indexed separately.
        ref=run+"/functional-requirements.json"
        (root/ref).write_text(json.dumps({"synthetic_fixture":True,"confirmed_rules":{"quantity-rule":rules["quantity-rule"],"empty-rule":rules["empty-rule"]},"unresolved":["tax-rule"],"revision":revision},indent=2))
        def claim(subject,predicate,value,edge=False,state="validated"):
            return {"subject":subject,"predicate":predicate,("object" if edge else "value"):value,"environment":environment,"revision":revision,"state":state,"source_role":"qa-test-design","observed_at":datetime.now(timezone.utc).isoformat(),"evidence":[ref]}
        for rule in ("quantity-rule","empty-rule"):
            facts.append(claim(rule,"acceptance",rules[rule]))
            facts.append(claim(rule,"priority","high"))
        facts.append(claim("tax-rule","acceptance","pending",state="suspected"))
        for case,rule,test in [("quantity-case","quantity-rule","test_two_items"),("empty-case","empty-rule","test_zero_items")]:
            facts += [claim(case,"covers",rule,True),claim(case,"exercises","pricing",True),claim(case,"automation-binding",json.dumps({"runner":"unittest","kind":"automated-unit","test_id":"test_pricing.CartTests."+test}))]
    batch={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":new_nodes,"claims":facts}
    preview=propose(root,app,load(root,app),batch)[1]
    apply(root,app,batch,preview["graph_digest"])
    outputs={}
    for revision,run in [(base,"baseline"),(fixed,"retest")]:
        result=analyze(root,environment,revision,[run+"/native-run.json"],changed=["pricing"])
        (root/(run+"-functional-coverage.json")).write_text(json.dumps(result,indent=2))
        outputs[run]={"summary":result["summary"],"requirements":[{"id":r["id"],"automation":r["automation"]["status"],"manual":r["manual"]["status"]} for r in result["requirements"]],"regression_preview":result["regression_preview"]}
    assert outputs["baseline"]["summary"]["automation_passed_selected_cases"]==1
    assert outputs["retest"]["summary"]["automation_passed_selected_cases"]==2
    assert all(x["summary"]["unresolved_acceptance"]==1 and x["summary"]["manual_passed_selected_cases"]==0 for x in outputs.values())
    print(json.dumps({"synthetic_fixture":True,**outputs,"limitations":"Actual local unittest results; manual tests not executed; no live application or AI-client qualification."},indent=2))
if __name__=="__main__":main()
