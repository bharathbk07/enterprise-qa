"""Run actual synthetic cart tests and index their knowledge graph; no model/network."""
import argparse,json,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from application_knowledge import scope,load,digest,apply,query,propose


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,required=True);a=p.parse_args()
    subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('agent_workflow_smoke.py')),'--output-dir',str(a.output_dir)],check=True,capture_output=True)
    root=a.output_dir.resolve();(root/'application.json').write_text(json.dumps({'application_id':'synthetic-cart','name':'Synthetic Cart'}))
    root,app=scope(root);summary=json.loads((root/'summary.json').read_text());base=summary['baseline_revision'];fixed=summary['retest_revision']
    nodes=[{'id':i,'type':t,'label':l} for i,t,l in [('checkout','journey','Checkout pricing'),('pricing','service','Pricing function'),('quantity-rule','business-rule','Quantity multiplies unit price'),('quantity-case','test-case','Two-item price assertion'),('baseline','test-run','Original failed revision'),('retest','test-run','Separate passing revision'),('defect','defect','Quantity not multiplied'),('fix','fix','Multiply unit price by quantity')]]
    def claim(subject,predicate,value,revision,role,evidence,edge=False):
        return {'subject':subject,'predicate':predicate,('object' if edge else 'value'):value,'environment':'isolated-local-fixture','revision':revision,'state':'observed','source_role':role,'observed_at':datetime.now(timezone.utc).isoformat(),'evidence':evidence}
    claims=[claim('checkout','uses','pricing',base,'qa-stack-discovery',['baseline/analysis.json'],True),claim('quantity-case','covers','quantity-rule',base,'qa-test-design',['baseline/native-run.json'],True),claim('pricing','observed-in','baseline',base,'qa-test-execution',['baseline/native-run.json'],True),claim('baseline','outcome','1 passed; 1 failed',base,'qa-test-execution',['baseline/native-run.json']),claim('defect','affects','pricing',base,'qa-rca',['baseline/analysis.json'],True),claim('fix','addresses','defect',fixed,'qa-fix-implementation',['fix/change.json','fix/proposal.diff'],True),claim('retest','retests','baseline',fixed,'qa-performance-retest',['retest/native-run.json','fix/retest-plan.json'],True),claim('pricing','observed-in','retest',fixed,'qa-test-execution',['retest/native-run.json'],True),claim('checkout','uses','pricing',fixed,'qa-stack-discovery',['fix/change.json'],True),claim('retest','outcome','2 passed; 0 failed',fixed,'qa-test-execution',['retest/native-run.json'])]
    batch={'application_id':app,'expected_graph_digest':digest(load(root,app)),'nodes':nodes,'claims':claims}
    preview=propose(root,app,load(root,app),batch)[1];receipt=apply(root,app,batch,preview['graph_digest']);g=load(root,app);history=query(root,g);old=query(root,g,'pricing','isolated-local-fixture',base,2);new=query(root,g,'pricing','isolated-local-fixture',fixed,2)
    assert all(c['evidence_status']=='verified' for c in history['claims'])
    assert any(c.get('value')=='1 passed; 1 failed' for c in old['claims'])
    assert any(c.get('value')=='2 passed; 0 failed' for c in new['claims'])
    assert not any(c.get('value')=='2 passed; 0 failed' for c in old['claims'])
    result={'synthetic_fixture':True,**receipt,'baseline':summary['baseline'],'retest':summary['retest'],'all_evidence_verified':True,'baseline_preserved':True,'revision_scopes_separated':True,'source_graph':'knowledge-graph.json','limitations':'Actual local Python tests, no live target or AI-client behavior certification.'}
    (root/'knowledge-demo-evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
