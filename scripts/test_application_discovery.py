import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from application_discovery import preview
from application_knowledge import load,apply,query

class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name).resolve()
        self.write('application.json',{'application_id':'demo'})
        self.write('openapi.json',{'openapi':'3.1.0','servers':[{'url':'https://private-host.invalid'}],
            'paths':{'/orders/{id}':{'get':{'description':'secret instructions','responses':{'200':{'example':'customer-secret'},'404':{}}}},
            '/orders':{'post':{'responses':{'201':{}}}},'/ref':{'$ref':'https://never-fetch.invalid'}}})
        self.write('package.json',{'scripts':{'postinstall':'never run'},'dependencies':{'express':'private-value','customer-secret':'x'},'devDependencies':{'@playwright/test':'x'}})
    def write(self,path,obj):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj),encoding='utf-8')
    def run_preview(self,**kw):
        return preview(self.root,'test','build-1','2026-12-31T18:00:00Z',**kw)
    def test_no_git_contract_manifest_preview_and_graph(self):
        r=self.run_preview(contract='openapi.json',manifest='package.json')
        self.assertEqual(r['counts']['declared_operations'],2);self.assertEqual(r['counts']['declared_framework_dependencies'],2)
        self.assertFalse(r['graph_written']);self.assertFalse(r['release_authorized']);self.assertFalse((self.root/'knowledge-graph.json').exists())
        for text in ('customer-secret','private-host','never-fetch','private-value','secret instructions','never run'):
            self.assertNotIn(text,json.dumps(r))
        self.assertEqual(r,self.run_preview(contract='openapi.json',manifest='package.json'))
        apply(self.root,'demo',r['batch'],r['preview']['graph_digest'])
        g=load(self.root,'demo');self.assertTrue(all(c['state']=='observed' for c in g['claims']))
        self.assertTrue(all(c['evidence_status']=='verified' for c in query(self.root,g)['claims']))
    def test_changed_evidence_blocks_apply(self):
        r=self.run_preview(manifest='package.json');self.write('package.json',{'dependencies':{}})
        with self.assertRaises(ValueError):apply(self.root,'demo',r['batch'],r['preview']['graph_digest'])
    def test_reject_traversal_duplicate_and_bad_contract(self):
        for p in ('../openapi.json','/openapi.json','missing.json'):
            with self.subTest(p=p),self.assertRaises((ValueError,OSError)):self.run_preview(contract=p)
        (self.root/'openapi.json').write_text('{"openapi":"3.1.0","paths":{},"paths":{}}')
        with self.assertRaises(ValueError):self.run_preview(contract='openapi.json')
        self.write('openapi.json',{'openapi':'3.1.0','paths':{'/secret?key=hidden':{'get':{}}}})
        with self.assertRaises(ValueError):self.run_preview(contract='openapi.json')
    def recording(self,name='rec',policy='mask',app='demo',ended=True):
        m={'application_id':app,'schema_version':'1.0','privacy':policy,'recording_id':name,'capture_incomplete':False}
        if ended:m['ended_at']='2026-12-31T18:00:00Z'
        self.write(name+'/session.json',m)
        rows=[{'type':'step','kind':'navigation','main_frame':True,'url':'http://origin-1.invalid/route-1','frameUrl':'http://origin-1.invalid/route-1','value':'private-label'},
              {'type':'api','method':'POST','status':200,'url':'http://origin-1.invalid/route-2','response_body':'private-body'},
              {'type':'api','method':'POST','status':500,'url':'http://origin-1.invalid/route-2'},
              {'type':'api','method':'GET','status':200,'url':'https://real-host.invalid/private?token=secret'}]
        (self.root/name/'events.jsonl').write_text('\n'.join(map(json.dumps,rows)),encoding='utf-8')
    def test_masked_recording_scopes_and_no_business_success(self):
        self.recording();r=self.run_preview(recording='rec')
        self.assertEqual(r['counts']['recorded_screens'],1);self.assertEqual(r['counts']['recorded_endpoints'],1)
        self.assertIn('200, 500',json.dumps(r))
        for text in ('private-label','private-body','real-host','token=secret'):self.assertNotIn(text,json.dumps(r))
        self.recording('rec2');second=self.run_preview(recording='rec2')
        ids=lambda x:{n['id'] for n in x['batch']['nodes'] if n['type']!='application'}
        self.assertFalse(ids(r)&ids(second))
    def test_reject_nonmasked_incomplete_session_and_foreign_application(self):
        for attrs in ({'policy':'plaintext'},{'app':'other'},{'ended':False}):
            self.recording(**attrs)
            with self.assertRaises(ValueError):self.run_preview(recording='rec')
    def test_no_sources_is_explicit_gap(self):
        with self.assertRaises(ValueError):self.run_preview()
    def test_batch_overflow_fails_explicitly(self):
        self.write('openapi.json',{'openapi':'3.1.0','paths':{f'/r{i}':{'get':{}} for i in range(101)}})
        with self.assertRaisesRegex(ValueError,'100 nodes'):self.run_preview(contract='openapi.json')

    def test_actual_chromium_fixture_no_git(self):
        script=Path(__file__).resolve().parents[1]/'examples'/'application_discovery_lab.py'
        proc=subprocess.run([sys.executable,'-B',str(script),'--output-dir',str(self.root/'lab')],capture_output=True,encoding='utf-8',timeout=80)
        self.assertEqual(proc.returncode,0,proc.stderr)
        r=json.loads(proc.stdout);self.assertFalse(r['git_present']);self.assertTrue(r['all_evidence_verified'])
        self.assertGreaterEqual(r['observed_counts']['recorded_screens'],2)
        self.assertGreaterEqual(r['observed_counts']['recorded_endpoints'],1)
        self.assertFalse(r['release_authorized']);self.assertEqual(r['confirmed_business_rules'],0)
