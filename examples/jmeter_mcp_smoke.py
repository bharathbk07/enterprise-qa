"""Apple Silicon/POSIX qualification of exact JMeter MCP v0.16.0 in a disposable GUI.

Requires an explicitly selected trusted JMeter MCP source checkout (its guarded synthetic Java fixture), clean JMeter 5.6.3, JDK 21 and released JAR. No downloads, live targets or user profile changes.
"""
import argparse,os,sys,tempfile,pathlib,subprocess,shutil,socket,time,threading,http.server,hashlib,json,xml.etree.ElementTree as E,signal
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--jmeter-mcp-source',type=pathlib.Path,required=True)
parser.add_argument('--jmeter-home',type=pathlib.Path,required=True)
parser.add_argument('--java-home',type=pathlib.Path,required=True)
parser.add_argument('--plugin-jar',type=pathlib.Path,required=True)
parser.add_argument('--evidence',type=pathlib.Path)
args=parser.parse_args()
if os.name!='posix':parser.error('Native GUI fixture driver currently qualified on POSIX only.')
BASE=args.jmeter_mcp_source.resolve()
sys.path.insert(0,str(BASE));sys.path.insert(0,str(BASE/'tests/labs'));sys.path.insert(0,str(BASE/'scripts'))
# Existing trusted synthetic fixture helpers in the explicitly selected source checkout.
from run_investigation_lab import plan,Handler
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from jmeter_mcp import execute
JAVA=args.java_home.resolve()/'bin/java'
JAVAC=JAVA.with_name('javac')
JM=args.jmeter_home.resolve()
JAR=args.plugin_jar.resolve()
sha=hashlib.sha256(JAR.read_bytes()).hexdigest()
assert sha=='9e061253f705189373008582ec6416328c8a5ec84f61edb5f8a218f8e4e11147',sha
with tempfile.TemporaryDirectory(prefix='gui-local-control-fixture-') as t:
 root=pathlib.Path(t);jm=root/'jmeter';home=root/'home';home.mkdir(mode=0o700);folder=root/'fixture';folder.mkdir();workspace=home/'JMeter-MCP-Workspace';workspace.mkdir()
 shutil.copytree(JM,jm);shutil.copyfile(JAR,jm/'lib/ext'/JAR.name)
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
 proc=None;out=None
 try:
  good=plan(workspace,server.server_port,'good.jmx','200');bad=plan(workspace,server.server_port,'bad.jmx','404')
  tree=E.parse(good);tree.getroot().find('hashTree/TestPlan').set('testname','Local MCP lifecycle fixture');tree.write(folder/'blank.jmx',encoding='utf-8',xml_declaration=True)
  for specimen in (good,bad):
   label=specimen.stem
   # Independently run existing JMeter CLI against exactly one synthetic HTTP request.
   r=subprocess.run([str(JAVA),f'-Duser.home={home}','-Djava.awt.headless=true','-jar',str(JM/'bin/ApacheJMeter.jar'),'-d',str(JM),'-n','-t',str(specimen),'-l',str(workspace/(label+'.jtl')),'-j',str(root/(label+'.log')),'-Jjmeter.save.saveservice.subresults=true','-Jjmeter.save.saveservice.output_format=csv'],cwd=folder,capture_output=True,text=True,timeout=45)
   assert r.returncode==0,(label,r.returncode,r.stderr[-500:])
   assert (workspace/(label+'.jtl')).stat().st_size>0
  assert Handler.hits==2,Handler.hits
  print('Native CLI local fixture: two one-user, one-iteration runs, exactly two loopback requests',flush=True)
  with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
  classes=root/'classes';classes.mkdir()
  cp=os.pathsep.join([str(jm/'bin/ApacheJMeter.jar'),str(jm/'lib/ext'/JAR.name),str(jm/'lib/*'),str(jm/'lib/ext/*')])
  subprocess.run([str(JAVAC),'-proc:none','-cp',cp,'-d',str(classes),str(BASE/'marketplace/tests/MarketplaceGuiFixtureMain.java')],check=True,timeout=30)
  out=(root/'gui.out').open('w')
  proc=subprocess.Popen([str(JAVA),f'-Duser.home={home}','-cp',cp+os.pathsep+str(classes),'io.github.bharathbk07.jmetermcp.fixture.MarketplaceGuiFixtureMain',str(root),str(port)],cwd=folder,env={'PATH':os.environ['PATH'],'HOME':str(home),'FEATHER_WAND_TELEMETRY':'0','LANG':'C.UTF-8'},stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
  def wait(marker):
   end=time.monotonic()+55
   while time.monotonic()<end:
    if proc.poll() is not None:raise RuntimeError('disposable GUI closed')
    try:
     info=(root/'ready.txt').read_text()
     if marker in info:return info
    except FileNotFoundError:pass
    time.sleep(.2)
   raise RuntimeError('fixture readiness timeout')
  wait('Start MCP');(root/'command.txt').write_text('start');wait('state=Ready')
  assert not (home/'.jmeter-ai/mcp-token').exists()
  url=f'http://127.0.0.1:{port}/mcp'
  # Only fixture's guarded JVM consumes this synthetic consent file; never touches the user's JMeter.
  (root/'consent.txt').write_text('allow')
  requests=[
    {'tool':'get_tree_state','arguments':{'depth':3,'include_revision':True}},
    {'tool':'validate_plan','arguments':{'plan_file':'good.jmx'}},
    {'tool':'trace_variable_dependencies','arguments':{'plan_file':'good.jmx'}},
    {'tool':'calculate_workload','arguments':{'iteration_seconds':2,'think_seconds':1,'pacing_seconds':2,'pacing_mode':'post_delay','target_per_second':10,'transactions_per_iteration':1,'duration_seconds':60}},
    {'tool':'analyze_jtl','arguments':{'jtl_file':'good.jtl','exclude_labels':['TXN_Health']}},
    {'tool':'analyze_jtl','arguments':{'jtl_file':'bad.jtl','exclude_labels':['TXN_Health']}},
    {'tool':'validate_sla','arguments':{'jtl_file':'good.jtl','exclude_labels':['HTTP_Health'],'min_samples':1,'max_error_pct':0}},
    {'tool':'validate_sla','arguments':{'jtl_file':'bad.jtl','exclude_labels':['HTTP_Health'],'min_samples':1,'max_error_pct':0}},
    {'tool':'get_tree_state','arguments':{'depth':3,'include_revision':True}}
  ]
  result=execute(url,'embedded-gui',{'operations':requests},workspace)
  assert result['status']=='complete',result.get('limitation')
  assert result['runtime']['toolCount']==85 and result['runtime']['ownerMode']=='embedded-gui' and result['sessionClosed'] is True
  assert not (root/'consent.txt').exists()
  assert result['results'][0]['result']==result['results'][-1]['result'],'read batch changed live GUI'
  assert Handler.hits==2,'read operations emitted target traffic'
  assert result['results'][4]['result']['samples']==1 and result['results'][4]['result']['errors']==0
  assert result['results'][5]['result']['samples']==1 and result['results'][5]['result']['errors']==1
  assert result['results'][6]['result']['status']=='pass' and result['results'][7]['result']['status']=='fail'
  assert result['results'][6]['result']['samples']==result['results'][7]['result']['samples']==1
  summary={'artifact_sha256':sha,'mode':result['runtime']['ownerMode'],'tools':result['runtime']['toolCount'],'operations':[r['tool'] for r in result['results']],'unchanged_gui':True,'loopback_requests':Handler.hits,'paired_without_token':True,'session_closed':True,'http_samples_only':True,'sla_parent_transactions_only':True,'good_jtl':result['results'][4]['result'],'bad_jtl':result['results'][5]['result'],'good_sla':result['results'][6]['result'],'bad_sla':result['results'][7]['result'],'workload':result['results'][3]['result']}
  print(json.dumps(summary,indent=2),flush=True)
  # Save only synthetic data and redacted qualification summary, not sessions/tokens.
  if args.evidence:
   with args.evidence.open('x',encoding='utf-8') as f:f.write(json.dumps(summary,indent=2)+'\n')
 finally:
  if proc is not None:
   if proc.poll() is None:
    os.killpg(proc.pid,signal.SIGTERM)
    try:proc.wait(timeout=10)
    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);proc.wait(timeout=10)
   if out:out.close()
  server.shutdown()
