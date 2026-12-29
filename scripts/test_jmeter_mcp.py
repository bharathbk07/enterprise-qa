import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from jmeter_mcp import Client, McpError, endpoint, execute, validate_operations, parse_result

def spec(name,read=True,properties=None,required=None):
    return {'name':name,'annotations':{'readOnlyHint':read},'inputSchema':{'type':'object','properties':properties or {},'required':required or []}}

class Fixture:
    def __init__(self,mode='embedded-gui',deny=False,redirect=False):
        self.mode=mode;self.deny=deny;self.redirect=redirect;self.calls=[];self.headers=[];self.session='a'*43
        self.tools=[spec('get_runtime_info'),spec('get_tree_state',properties={'depth':{'type':'integer'}}),spec('calculate_workload'),spec('run_test'),spec('validate_plan',False,{'plan_file':{'type':'string'}},['plan_file'])]
        outer=self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_POST(self):
                msg=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                method=msg['method'];outer.calls.append((method,msg.get('params',{})));outer.headers.append(dict(self.headers))
                if method=='initialize':
                    if outer.redirect:self.send_response(302);self.send_header('Location','http://example.invalid');self.end_headers();return
                    if outer.deny:self.send_response(403);self.end_headers();return
                    result={'protocolVersion':'2025-03-26','serverInfo':{'name':'jmeter-mcp'}}
                elif self.headers.get('Mcp-Session-Id')!=outer.session:
                    self.send_response(404);self.end_headers();return
                elif method=='notifications/initialized':
                    self.send_response(202);self.end_headers();return
                elif method=='tools/list':result={'tools':outer.tools}
                else:
                    name=msg['params']['name']
                    if name=='get_runtime_info':
                        value={'bridgeVersion':'0.16.0','jmeterVersion':'5.6.3','javaFeature':21,'ownerMode':outer.mode,'instanceId':'fixture','guiManualLocalSessionMode':True,'tools':[t['name'] for t in outer.tools]}
                    elif name=='get_tree_state':value={'tree':'fixture','planRevision':1}
                    else:value={'calculated':True}
                    result={'isError':False,'content':[{'type':'text','text':json.dumps(value)}]}
                encoded=json.dumps({'jsonrpc':'2.0','id':msg.get('id'),'result':result}).encode()
                self.send_response(200)
                if method=='initialize':self.send_header('Mcp-Session-Id',outer.session)
                self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(encoded)));self.end_headers();self.wfile.write(encoded)
            def do_DELETE(self):
                outer.calls.append(('DELETE',{}))
                self.send_response(204 if self.headers.get('Mcp-Session-Id')==outer.session else 404);self.end_headers()
        self.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
    def __enter__(self):
        self.thread.start();self.url=f'http://127.0.0.1:{self.server.server_port}/mcp';return self
    def __exit__(self,*args):self.server.shutdown();self.server.server_close();self.thread.join()

class JMeterMcpTests(unittest.TestCase):
    def test_one_native_session_and_read_operations_without_bearer_token(self):
        with Fixture() as f:
            result=execute(f.url,'embedded-gui',{'operations':[{'tool':'get_tree_state','arguments':{}},{'tool':'calculate_workload','arguments':{}}]})
            self.assertEqual(result['status'],'complete');self.assertEqual(result['runtime']['toolCount'],5);self.assertTrue(result['sessionClosed'])
            self.assertEqual(sum(m=='initialize' for m,_ in f.calls),1)
            self.assertEqual(f.calls[-1][0],'DELETE')
            self.assertFalse(any('Authorization' in h for h in f.headers))
            self.assertNotIn('run_test',result['runtime']['readOperations'])
    def test_mutation_rejected_before_native_pairing(self):
        with Fixture() as f:
            with self.assertRaises(McpError):execute(f.url,'embedded-gui',{'operations':[{'tool':'run_test','arguments':{}}]})
            self.assertEqual(f.calls,[])
    def test_server_read_hint_required_and_partial_evidence_preserved(self):
        with tempfile.TemporaryDirectory() as d, Fixture() as f:
            (Path(d)/'plan.jmx').write_text('<test/>')
            result=execute(f.url,'embedded-gui',{'operations':[{'tool':'get_tree_state','arguments':{}},{'tool':'validate_plan','arguments':{'plan_file':'plan.jmx'}}]},d)
            self.assertEqual(result['status'],'partial');self.assertEqual([x['status'] for x in result['results']],['observed','blocked'])
            self.assertFalse(any(p.get('name')=='validate_plan' for _,p in f.calls))
    def test_deny_redirect_wrong_mode_or_instance_stop(self):
        for options in ({'deny':True},{'redirect':True},{'mode':'standalone'},{}):
            with Fixture(**options) as f:
                with self.assertRaises(McpError):execute(f.url,'embedded-gui',expected_instance='wrong')
                self.assertEqual(sum(m=='initialize' for m,_ in f.calls),1)
    def test_scope_rejects_remote_endpoint_and_unsafe_paths(self):
        for url in ('https://127.0.0.1:1/mcp','http://localhost:1/mcp','http://127.0.0.1:1/mcp?x=1','http://user@127.0.0.1:1/mcp','http://127.0.0.2:1/mcp'):
            with self.assertRaises(McpError):endpoint(url)
        with tempfile.TemporaryDirectory() as d:
            for path in ('../x','C:/x','/etc/passwd','missing.jmx'):
                with self.assertRaises(McpError):validate_operations({'operations':[{'tool':'validate_plan','arguments':{'plan_file':path}}]},d)
    def test_protocol_response_id_and_content(self):
        with self.assertRaises(McpError):parse_result(b'{"jsonrpc":"2.0","id":"x","result":{}}','other','application/json')
        self.assertEqual(parse_result(b'data: {"jsonrpc":"2.0","id":"x","result":{"ok":true}}\n\n','x','text/event-stream'),{'ok':True})
