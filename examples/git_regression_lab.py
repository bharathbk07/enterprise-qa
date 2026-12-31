"""Actual local Git changes, scoped knowledge, native Node reports and selective retest."""
import argparse,json,os,subprocess,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from application_knowledge import scope,load,digest,propose,apply
from functional_coverage import analyze
from git_regression import preview
from junit_import import normalize_junit
from native_functional_lab import now,write

CASES={"price quantity":("price-quantity","quantity","price-service"),"price zero":("price-zero","zero","price-service"),"auth denied":("auth-case","denied","auth-service")}
RULES={"quantity":"Two items cost 200","zero":"Zero items cost zero","denied":"Unauthorized request is rejected"}
def git(repo,*args):
    env={k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0")
    command=["git","-C",str(repo),"-c","user.name=Enterprise QA Synthetic Fixture","-c","user.email=fixture@example.invalid","-c","core.autocrlf=false","-c","core.hooksPath="+os.devnull,*args]
    return subprocess.run(command,env=env,check=True,capture_output=True,encoding="utf-8",timeout=20).stdout.strip()
def commit(repo,message):
    git(repo,"add","--all");git(repo,"commit","-m",message);return git(repo,"rev-parse","HEAD")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output-dir",type=Path,required=True)
    output=p.parse_args().output_dir.resolve();output.mkdir(exist_ok=False)
    repo=output/"source";repo.mkdir();root=output/"knowledge";root.mkdir()
    git(repo,"init","-q")
    (repo/"src").mkdir();(repo/"tests").mkdir()
    pricing=repo/"src/pricing.mjs";pricing.write_text("export const total=q=>q?100:0;\n",encoding="utf-8")
    (repo/"src/auth.mjs").write_text("export const allowed=role=>role==='buyer';\n",encoding="utf-8")
    (repo/"tests/pricing.test.mjs").write_text("""import { test } from 'node:test';import assert from 'node:assert/strict';import {total} from '../src/pricing.mjs';test('price quantity',()=>assert.equal(total(2),200));test('price zero',()=>assert.equal(total(0),0));""",encoding="utf-8")
    (repo/"tests/auth.test.mjs").write_text("""import {test} from 'node:test';import assert from 'node:assert/strict';import {allowed} from '../src/auth.mjs';test('auth denied',()=>assert.equal(allowed('guest'),false));""",encoding="utf-8")
    base=commit(repo,"Synthetic baseline: incorrect pricing")
    app="git-regression-fixture";env="isolated-local-fixture"
    write(root,"application.json",{"application_id":app,"name":"Synthetic Git regression"})
    nodes=[{"id":i,"type":t,"label":l} for i,t,l in [
      ("price-file","artifact","Pricing source"),("auth-file","artifact","Authorization source"),
      ("price-service","service","Pricing component"),("auth-service","service","Authorization component"),
      ("price-tests","artifact","Pricing tests"),("auth-tests","artifact","Authorization tests")]]
    nodes += [{"id":n,"type":"business-rule","label":v} for n,v in RULES.items()]
    nodes += [{"id":case,"type":"test-case","label":title} for title,(case,_,_) in CASES.items()]
    known={}
    def execute(rev,name,part):
        path="tests/"+("pricing" if part=="price" else "auth")+".test.mjs";argv=["node","--test","--test-reporter=junit",path]
        begin=now();proc=subprocess.run(argv,cwd=repo,capture_output=True,encoding="utf-8",timeout=30);end=now()
        ref=name+"/"+part+".xml";target=root/ref;target.parent.mkdir(exist_ok=True);target.write_text(proc.stdout,encoding="utf-8")
        policy=write(root,name+"/"+part+"-policy.json",{"native_selection":path,"actual_argv":argv,"retry_policy":"no retry option in selected Node invocation"})
        metadata={"application_id":app,"environment":env,"revision":rev,"run_id":name+"-"+part,"runner":"node:test","suite_scope":part,"working_directory":str(repo),"command":argv,"execution_kind":"automated-unit","started_at":begin,"ended_at":end,"runner_exit_code":proc.returncode,"expected_test_count":2 if part=="price" else 1,"history_mode":"single-attempt-confirmed","retry_policy_reference":policy}
        r=normalize_junit(root,ref,metadata)
        inv=write(root,name+"/"+part+"-inventory.json",r["test_inventory"])
        for row in r["test_inventory"]:
            known[row["name"]]=(row["test_id"],inv)
        native=write(root,name+"/"+part+"-native.json",r["native_run"])
        return native,r["counts"]
    baseline=[]
    for part in ("price","auth"):baseline.append(execute(base,"baseline",part)[0])
    def graph_batch(rev,name,bindings):
        rule_ref=write(root,name+"/rules.json",{"synthetic_acceptance":RULES,"revision":rev})
        paths=write(root,name+"/tracked-paths.json",{"revision":rev,"tracked_paths":git(repo,"ls-tree","-r","--name-only",rev).splitlines()})
        claims=[]
        def c(s,p,v,ref,edge=False,role="qa-test-design"):
            return {"subject":s,"predicate":p,("object" if edge else "value"):v,"environment":env,"revision":rev,"state":"validated","source_role":role,"observed_at":now(),"evidence":[ref]}
        for rid,expect in RULES.items():
            claims.extend([c(rid,"acceptance",expect,rule_ref),c(rid,"priority","high",rule_ref)])
        for n,path in [("price-file","src/pricing.mjs"),("auth-file","src/auth.mjs"),("price-tests","tests/pricing.test.mjs"),("auth-tests","tests/auth.test.mjs")]:
            claims.append(c(n,"source-path",path,paths,role="qa-stack-discovery"))
        for service,file in [("price-service","price-file"),("auth-service","auth-file")]:
            claims.append(c(service,"uses",file,paths,True,"qa-stack-discovery"))
        for title,(case,rule,service) in CASES.items():
            claims.extend([c(case,"covers",rule,rule_ref,True),c(case,"exercises",service,rule_ref,True),c(case,"uses","price-tests" if title.startswith("price") else "auth-tests",paths,True)])
            if title in bindings:
                test_id,receipt=bindings[title]
                claims.append(c(case,"automation-binding",json.dumps({"runner":"node:test","kind":"automated-unit","test_id":test_id}),receipt,role="qa-framework"))
        root2,ident=scope(root);b={"application_id":ident,"expected_graph_digest":digest(load(root2,ident)),"nodes":nodes,"claims":claims}
        apply(root2,ident,b,propose(root2,ident,load(root2,ident),b)[1]["graph_digest"])
    graph_batch(base,"baseline",dict(known))
    old=analyze(root,env,base,native_refs=baseline)
    pricing.write_text("export const total=q=>100*q;\n",encoding="utf-8")
    fixed=commit(repo,"Synthetic fix: correct pricing")
    plan=preview(repo,root,env,base,fixed)
    assert plan["selection_mode"]=="targeted-review" and set(plan["candidate_case_ids"])=={"price-quantity","price-zero"},plan
    # Execute only the selected pricing file in this disposable, explicitly invoked fixture.
    native,counts=execute(fixed,"retest","price")
    # Reuse unchanged auth test identity only as a scoped design mapping, not a test result.
    graph_batch(fixed,"retest",dict(known))
    new=analyze(root,env,fixed,native_refs=[native])
    assert old["summary"]["automation_passed_selected_cases"]==2
    assert new["summary"]["automation_passed_selected_cases"]==2
    assert counts["passed"]==2 and counts["failed"]==0
    assert next(r for r in new["requirements"] if r["id"]=="denied")["automation"]["status"]=="incomplete"
    # Unknown committed configuration path must not lead to a narrow recommendation.
    (repo/"new-config.json").write_text('{"feature":"unmapped"}',encoding="utf-8");unknown=commit(repo,"Synthetic unmapped config")
    broad=preview(repo,root,env,base,unknown)
    assert broad["selection_mode"]=="broad-review" and broad["unmapped_paths"]==["new-config.json"] and len(broad["candidate_case_ids"])==3
    evidence={"synthetic_fixture":True,"baseline_revision":base,"fixed_revision":fixed,"unmapped_revision":unknown,
              "targeted_preview":plan,"broad_preview":broad,"actual_retest_counts":counts,
              "baseline_requirements":old["requirements"],"retest_requirements":new["requirements"],
              "limitations":"Actual local Git commits and Node result reports. Auth not rerun on fixed revision; broad review for unknown path. No production or external model."}
    write(root,"git-regression-evidence.json",evidence);print(json.dumps(evidence,indent=2))
if __name__=="__main__":main()
