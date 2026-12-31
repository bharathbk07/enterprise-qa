import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from application_knowledge import scope,load,digest,propose,apply as apply_checked,query,role_groups


def apply(root,app,batch):
    preview=propose(root,app,load(root,app),batch)[1]
    return apply_checked(root,app,batch,preview['graph_digest'])

class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name).resolve()
        (self.root/'application.json').write_text('{"application_id":"alpha"}');(self.root/'evidence.txt').write_text('original evidence')
        self.root,self.app=scope(self.root);self.nodes=[{'id':'checkout','type':'journey','label':'Checkout'},{'id':'api','type':'endpoint','label':'Pricing API'}]
    def batch(self,claims=None):return {'application_id':self.app,'expected_graph_digest':digest(load(self.root,self.app)),'nodes':self.nodes,'claims':[self.claim()] if claims is None else claims}
    def claim(self,**kw):return {'subject':'checkout','predicate':'calls','object':'api','environment':'test','revision':'base','state':'observed','source_role':'qa-stack-discovery','observed_at':'2026-12-31T14:00:00Z','evidence':['evidence.txt'],**kw}
    def test_groups_match_manifests(self):
        root=Path(__file__).resolve().parents[1];agents=json.loads((root/'agent-manifest.json').read_text())['agents'];groups=json.loads((root/'contracts/knowledge-domains.json').read_text())['groups'];self.assertEqual(len(groups),7);self.assertEqual(set(role_groups()),{a['id'] for a in agents});self.assertEqual(sum(len(g['roles']) for g in groups),37);self.assertEqual({(r,s) for g in groups for r,s in zip(g['roles'],g['skills'])},{(a['id'],a['skill']) for a in agents})
    def test_preview_does_not_create_graph(self):
        g,summary=propose(self.root,self.app,load(self.root,self.app),self.batch());self.assertEqual(summary['claims_added'],1);self.assertFalse((self.root/'knowledge-graph.json').exists());self.assertEqual(len(g['nodes']),2)
    def test_append_and_query(self):
        apply(self.root,self.app,self.batch());g=load(self.root,self.app);r=query(self.root,g,'checkout','test','base');self.assertEqual(len(r['claims']),1);self.assertEqual(r['claims'][0]['evidence_status'],'verified');self.assertEqual(r['claims'][0]['domain'],'application-discovery');self.assertEqual(apply(self.root,self.app,self.batch())['claims_added'],0)
    def test_stale_writer_and_cross_application(self):
        b=self.batch();apply(self.root,self.app,b)
        with self.assertRaises(ValueError):apply(self.root,self.app,b)
        b=self.batch();b['application_id']='other'
        with self.assertRaises(ValueError):apply(self.root,self.app,b)
    def test_changed_and_missing_evidence(self):
        apply(self.root,self.app,self.batch());g=load(self.root,self.app);(self.root/'evidence.txt').write_text('changed');self.assertEqual(query(self.root,g)['claims'][0]['evidence_status'],'missing-or-changed');(self.root/'evidence.txt').unlink();self.assertEqual(query(self.root,g)['claims'][0]['evidence_status'],'missing-or-changed')
    def test_preserve_failure_conflict_and_revision(self):
        def value(v,rev='base',env='test'):
            c=self.claim(predicate='outcome',revision=rev,environment=env);c.pop('object');c['value']=v;return c
        apply(self.root,self.app,self.batch([value('failed'),value('passed','fixed'),value('passed','base','other')]))
        old=query(self.root,load(self.root,self.app),'checkout','test','base');self.assertEqual([c['value'] for c in old['claims']],['failed']);self.assertFalse(old['claims'][0]['conflicting_values'])
        apply(self.root,self.app,self.batch([value('passed')]))
        old=query(self.root,load(self.root,self.app),'checkout','test','base');self.assertEqual(len(old['claims']),2);self.assertTrue(all(c['conflicting_values'] for c in old['claims']))
    def test_bad_evidence_paths_and_unproven_observed(self):
        for refs in ([],['../outside'],['/tmp/file'],['missing'],['evidence.txt','evidence.txt']):
            with self.subTest(refs=refs),self.assertRaises((ValueError,OSError)):apply(self.root,self.app,self.batch([self.claim(evidence=refs)]))
        with tempfile.TemporaryDirectory() as outside:
            f=Path(outside)/'secret';f.write_text('file');(self.root/'escape').symlink_to(f)
            with self.assertRaises(ValueError):apply(self.root,self.app,self.batch([self.claim(evidence=['escape'])]))
    def test_uncertain_claim_without_evidence(self):
        apply(self.root,self.app,self.batch([self.claim(state='suspected',evidence=[])]));self.assertEqual(query(self.root,load(self.root,self.app))['claims'][0]['evidence_status'],'unverified')
    def test_unknown_role_node_edge_and_extra_fields(self):
        for c in [self.claim(source_role='other'),self.claim(object='missing'),self.claim(predicate='bad-edge'),self.claim(authorization='grant')]:
            with self.subTest(c=c),self.assertRaises(ValueError):apply(self.root,self.app,self.batch([c]))
    def test_claim_tampering(self):
        apply(self.root,self.app,self.batch());p=self.root/'knowledge-graph.json';g=json.loads(p.read_text());g['claims'][0]['revision']='falsified';p.write_text(json.dumps(g))
        with self.assertRaises(ValueError):load(self.root,self.app)
    def test_lock_prevents_concurrent_write(self):
        b=self.batch();(self.root/'.knowledge-graph.lock').write_text('existing')
        with self.assertRaises(FileExistsError):apply(self.root,self.app,b)
        self.assertFalse((self.root/'knowledge-graph.json').exists())
    def test_changed_proposal_or_evidence_rejects_preview(self):
        b=self.batch();preview=propose(self.root,self.app,load(self.root,self.app),b)[1]['graph_digest']
        b['claims'][0]['state']='validated'
        with self.assertRaisesRegex(ValueError,'Re-preview'):apply_checked(self.root,self.app,b,preview)
        b['claims'][0]['state']='observed';(self.root/'evidence.txt').write_text('changed before apply')
        with self.assertRaisesRegex(ValueError,'Re-preview'):apply_checked(self.root,self.app,b,preview)
        self.assertFalse((self.root/'knowledge-graph.json').exists())
        self.assertEqual(apply(self.root,self.app,b)['claims_added'],1)
    def test_actual_fixture(self):
        script=Path(__file__).resolve().parents[1]/'examples'/'application_knowledge_smoke.py'
        r=subprocess.run([sys.executable,'-B',str(script),'--output-dir',str(self.root/'demo')],capture_output=True,text=True,timeout=40)
        self.assertEqual(r.returncode,0,r.stderr);s=json.loads(r.stdout);self.assertEqual(s['claims_added'],10);self.assertTrue(s['baseline_preserved']);self.assertTrue(s['revision_scopes_separated']);self.assertTrue(s['all_evidence_verified'])
