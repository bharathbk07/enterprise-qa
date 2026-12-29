"""Run a real local synthetic pricing regression, preserve its failure, fix, and retest.

Only a new chosen directory is written. No external target, subprocess agent model,
personal application, IDE settings or credentials are used.
"""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import os
from datetime import datetime, timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from agent_workflow import new_state,replay,add_event
from native_run_checks import check_native
from workflow_report import render

BEFORE='def total_cents(unit_price, quantity):\n    return unit_price if quantity else 0\n'
AFTER='def total_cents(unit_price, quantity):\n    return unit_price * quantity\n'
TESTS='''import unittest
from pricing import total_cents
class CartTests(unittest.TestCase):
    def test_two_items(self):
        self.assertEqual(total_cents(100,2),200)
    def test_zero_items(self):
        self.assertEqual(total_cents(100,0),0)
'''
RUNNER='''import json, sys, unittest
class Results(unittest.TextTestResult):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw);self.records=[]
    def addSuccess(self,t):
        super().addSuccess(t);self.records.append({"test_id":t.id(),"status":"passed"})
    def addFailure(self,t,e):
        super().addFailure(t,e);self.records.append({"test_id":t.id(),"status":"failed"})
    def addError(self,t,e):
        super().addError(t,e);self.records.append({"test_id":t.id(),"status":"failed"})
    def addSkip(self,t,reason):
        super().addSkip(t,reason);self.records.append({"test_id":t.id(),"status":"not-executed"})
suite=unittest.defaultTestLoader.loadTestsFromName("test_pricing.CartTests")
r=unittest.TextTestRunner(verbosity=2,resultclass=Results).run(suite)
print(json.dumps({"results":r.records}))
sys.exit(0 if r.wasSuccessful() else 1)
'''
def now():return datetime.now(timezone.utc).isoformat()
def sha(data):return hashlib.sha256(data.encode()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',required=True,type=Path);a=p.parse_args()
    root=a.output_dir.resolve();root.mkdir(parents=False,exist_ok=False);app=root/'fixture';app.mkdir()
    (app/'pricing.py').write_text(BEFORE);(app/'test_pricing.py').write_text(TESTS);(app/'run_tests.py').write_text(RUNNER)
    def write(path,data):
        f=root/path;f.parent.mkdir(parents=True,exist_ok=True)
        with f.open('x',encoding='utf-8') as out:out.write(json.dumps(data,indent=2)+'\n' if not isinstance(data,str) else data)
        return {'path':str(Path(path).as_posix()),'provenance':'synthetic'}
    def work(intent,revision,work_id,objective):return new_state({'application_id':'synthetic-cart','environment':'isolated-local-fixture','revision':revision,'work_id':work_id,'intent':intent,'scope':'local-fixture','capabilities':{'workspace':'available','runner':'available'},'objective':objective})
    def event(state,id,outputs,status='complete',blockers=None,**extra):
        s=next(x for x in replay(state,root)['stages'] if x['id']==id)
        return add_event(state,{'schema_version':'1.0',**{k:state['request'][k] for k in ('application_id','environment','revision','work_id')},'stage_id':id,'objective':s['objective'],'role':s['role'],'activity':s['activity'],'updated_at':now(),'status':status,'inputs':[],'outputs':outputs,'blockers':blockers or [],**extra},root)
    def run(label,revision):
        state=work('native-tests',revision,label,'Execute two synthetic cart quantity tests')
        discovery=write(label+'/runner.json',{'runner':'Python unittest','selected_tests':['test_pricing.CartTests.test_two_items','test_pricing.CartTests.test_zero_items'],'revision':revision,'scope':'local fixture, no network'})
        state=event(state,'discover',[discovery])
        argv=[sys.executable,'-B','run_tests.py'];begin=now()
        process=subprocess.run(argv,cwd=app,capture_output=True,text=True,timeout=15,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'});end=now()
        raw=json.loads(process.stdout.splitlines()[-1])
        log=write(label+'/runner.log',process.stderr+'\n'+process.stdout)
        tests=[{'test_id':item['test_id'],'status':item['status'],'attempts':[{'status':item['status'],'evidence_references':[log['path']]}]} for item in raw['results']]
        outcome='failed' if any(t['status']=='failed' for t in tests) else 'passed'
        rec={'schema_version':'1.0','application_id':'synthetic-cart','environment':'isolated-local-fixture','revision':revision,'run_id':label,'runner':'unittest','working_directory':'fixture','command':['python','-B','run_tests.py'],'execution_kind':'automated-unit','started_at':begin,'ended_at':end,'runner_exit_code':process.returncode,'status':outcome,'report_references':[log['path']],'limitations':[],'tests':tests}
        checked=check_native(rec,root);assert checked['valid'],checked
        native=write(label+'/native-run.json',rec);native['kind']='native-run'
        state=event(state,'execute',[native,log],status='failed' if outcome=='failed' else 'complete',blockers=['Observed business assertion failure'] if outcome=='failed' else [],effect_scope='local-fixture')
        findings=write(label+'/analysis.json',{'observed_counts':checked['counts'],'decision':'One observed failure: quantity two must total 200 cents; source fixture returns only unit price.' if outcome=='failed' else 'Both selected tests passed on changed revision; original failing receipt remains unchanged.','scope':'synthetic fixture only; no wider release claim'})
        state=event(state,'analyze',[findings])
        note=write(label+'/decision.md',f'# Selected native tests\n\nObserved status: {outcome}. Two synthetic tests on revision {revision[:12]}. No production claim.\n')
        state=event(state,'report',[note])
        write(label+'/state.json',state)
        write(label+'/report.html',render(state,root))
        return state,checked['counts']
    original_revision=sha(BEFORE);fixed_revision=sha(AFTER)
    baseline,counts0=run('baseline',original_revision)
    assert counts0['passed']==counts0['failed']==1
    fix=work('fix-retest',original_revision,'fix','Review and apply a deterministic synthetic quantity fix')
    patch=''.join(difflib.unified_diff(BEFORE.splitlines(True),AFTER.splitlines(True),fromfile='pricing.py:base',tofile='pricing.py:fixed'))
    patch_receipt=write('fix/proposal.diff',patch)
    fix=event(fix,'proposal',[patch_receipt])
    # The executable demo's explicitly selected new fixture, never user or production code.
    (app/'pricing.py').write_text(AFTER)
    change=write('fix/change.json',{'old_revision':original_revision,'new_revision':fixed_revision,'patch':patch_receipt['path'],'scope':'only synthetic fixture created by this demo'})
    fix=event(fix,'apply',[change],effect_scope='approved-local-mutation',authorization_reference='explicit invocation of isolated synthetic demo')
    plan=write('fix/retest-plan.json',{'new_revision':fixed_revision,'work_id':'retest','selected_tests':['test_two_items','test_zero_items'],'baseline_work_id':'baseline'})
    fix=event(fix,'retest-plan',[plan])
    fix=event(fix,'report',[write('fix/decision.md','# Synthetic fix applied\n\nSeparate revised retest required; no passing conclusion yet.\n')])
    write('fix/state.json',fix)
    retest,counts1=run('retest',fixed_revision)
    assert counts1['passed']==2 and counts1['failed']==0
    replay(baseline,root)  # immutable source log and test result still validate after changed code.
    summary={'synthetic_fixture':True,'baseline_revision':original_revision,'retest_revision':fixed_revision,'baseline':counts0,'retest':counts1,'baseline_preserved':True,'reports':['baseline/report.html','retest/report.html'],'source_records':['baseline/native-run.json','retest/native-run.json'],'no_network_or_production':True}
    write('summary.json',summary);print(json.dumps(summary,indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
