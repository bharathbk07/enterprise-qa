#!/usr/bin/env python3
"""Deterministic, evidence-linked coordination for selected QA work.

This helper does not execute external actions, launch agents, or grant approval.
It plans explicit roles, validates handoffs, and identifies next work on resume.
"""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path
from engineering_checks import instant,digest
from workflow_checks import check_handoff
from native_run_checks import check_native

ROOT=Path(__file__).resolve().parents[1]
ROLES=json.loads((ROOT/'contracts/agent-roles.json').read_text())['roles']
IDENTITY=('application_id','environment','revision','work_id')
TERMINAL={'complete','failed','blocked','not-executed'}
SCOPES={'offline-artifact','local-fixture','authorized-test','production-readonly'}
MAX_EVIDENCE_BYTES=64*1024*1024
CAPABILITIES={'workspace','browser','runner','jmeter','telemetry','jira','confluence'}
INTENTS={'repository-review','record-flow','test-design','native-tests','jmeter-plan','performance-run','failure-investigation','fix-retest','full-assessment','first-launch','report','publish'}
DOMAINS={'functional':'qa-functional-architecture','security':'qa-security','accessibility':'qa-accessibility','resilience':'qa-resilience','data':'qa-data-quality','performance':'qa-workload-model'}

class WorkflowError(ValueError):pass

def text(value):return isinstance(value,str) and bool(value.strip())

def validate_request(request):
    if not isinstance(request,dict):raise WorkflowError('Request must be an object.')
    for key in IDENTITY+('objective',):
        if not text(request.get(key)):raise WorkflowError(f'Missing {key}; recover current context before asking.')
    if not text(request.get('intent')) or not text(request.get('scope')) or request['intent'] not in INTENTS or request['scope'] not in SCOPES:raise WorkflowError('Select a supported task intent and effect scope.')
    caps=request.get('capabilities',{})
    if not isinstance(caps,dict) or any(k not in CAPABILITIES or v not in ('available','unavailable','unknown') for k,v in caps.items()):raise WorkflowError('Invalid discovered capability status.')
    domains=request.get('domains',[])
    if not isinstance(domains,list) or any(not text(d) or d not in DOMAINS for d in domains) or len(set(domains))!=len(domains):raise WorkflowError('Invalid/duplicate scope domain.')
    if request['intent']=='full-assessment' and not domains:raise WorkflowError('Select the relevant domains from confirmed scope, not every specialist by default.')
    if request['intent']=='publish' and request.get('destination') not in ('jira','confluence'):raise WorkflowError('Select confirmed publication destination.')
    return copy.deepcopy(request)

def graph(request):
    r=validate_request(request);intent=r['intent'];steps=[]
    def step(id,role,activity,objective,*,requires=(),after=(),capability=None,approval=None,native_record=False):
        if role not in ROLES:raise WorkflowError('Unknown role.')
        steps.append({'id':id,'role':role,'activity':activity,'objective':objective,'requires':list(requires),'after':list(after),'capability':capability,'approval_boundary':approval,'native_record':native_record})
    def report(*after):step('report','qa-reporting','analyze','Summarize observed scope, evidence, failures and blocked work.',after=after)
    if intent=='repository-review':
        step('inspect','qa-framework','inspect','Inspect actual source and runner configuration.',capability='workspace')
        step('quality-plan','qa-architect','plan','Prioritize compatible improvements from available findings.',after=('inspect',))
        report('quality-plan')
    elif intent=='record-flow':
        step('record','qa-recording','execute','Capture selected authorized human demonstration.',capability='browser',approval='recording-scope-and-privacy')
        step('document','qa-knowledge','analyze','Document observed flow and material evidence gaps.',after=('record',))
        report('document')
    elif intent=='test-design':
        step('cases','qa-test-design','plan','Draft meaningful risk-linked and reviewed schema-derived boundary/negative cases; unresolved runtime expectations stay pending. No active request execution.')
        report('cases')
    elif intent=='native-tests':
        step('discover','qa-framework','inspect','Find actual selected runner, hooks and fixture scope.',capability='workspace')
        step('execute','qa-test-execution','execute','Run selected existing native tests; preserve attempts.',requires=('discover',),capability='runner',native_record=True)
        step('analyze','qa-analysis','analyze','Analyze actual native output or missing evidence.',after=('execute',))
        report('analyze')
    elif intent=='jmeter-plan':
        step('inspect','qa-jmeter','inspect','Inspect selected plan/tool without opening or running it.')
        step('workload','qa-workload-model','plan','Prepare workload assumptions and normalized criteria.')
        step('draft','qa-jmeter','plan','Prepare scoped JMX/patch preview; no live plan changes.',requires=('inspect',),after=('workload',))
        report('draft')
    elif intent=='performance-run':
        step('workload','qa-workload-model','plan','Resolve workload, data mix and thresholds from available evidence.')
        step('preflight','qa-performance','inspect','Verify exact runner profile, target and stop controls.',requires=('workload',),capability='runner')
        step('execute','qa-performance','execute','Execute only unchanged approved workload and collect results.',requires=('preflight',),capability='runner',approval='exact-load-profile-and-target')
        step('telemetry','qa-telemetry-correlation','analyze','Correlate authorized telemetry with the observed run window.',after=('execute',),capability='telemetry')
        step('analyze','qa-analysis','analyze','Analyze recorded TPS/RPS, SLA and missing evidence.',after=('execute','telemetry'))
        report('analyze')
    elif intent=='failure-investigation':
        step('results','qa-analysis','analyze','Analyze available run artifacts and preserve original failure.')
        step('telemetry','qa-telemetry-correlation','inspect','Collect bounded relevant read-only telemetry where available.',capability='telemetry')
        step('rca','qa-rca','analyze','Classify causal confidence from available, not assumed, evidence.',after=('results','telemetry'))
        report('rca')
    elif intent=='fix-retest':
        step('proposal','qa-fix-proposal','plan','Prepare concrete evidence-linked proposal and rollback.')
        step('apply','qa-fix-implementation','modify','Apply exact approved revision-bound change only.',requires=('proposal',),capability='workspace',approval='unchanged-fix-proposal')
        step('retest-plan','qa-performance-retest','plan','Record changed revision and linked separate native/performance retest plan; do not reuse the old revision.',requires=('apply',))
        report('retest-plan')
    elif intent=='first-launch':
        step('discovery','qa-stack-discovery','inspect','Inventory any available reviewed API contract, local manifest/source, masked browser evidence or existing tests. No repository required; report unavailable sources.')
        step('knowledge','qa-knowledge','analyze','Record observed facts, missing documents and uncertain business expectations without inventing rules.',after=('discovery',))
        step('functional','qa-functional-architecture','plan','Draft risk-based critical journeys, acceptance questions and candidate-layer tests.',after=('knowledge',))
        step('workload','qa-workload-model','plan','Draft traffic ranges, workload assumptions and proposed measurable NFRs; no load launch.',after=('knowledge',))
        step('risk','qa-architect','plan','Assess applicable security, data, resilience, accessibility and operational release risks with focused specialists.',after=('knowledge',))
        step('readiness','qa-architect','plan','Compile first-launch readiness preview, grouped owner decisions, monitoring, rollback and release smoke gates; never authorize deployment.',after=('functional','workload','risk'))
        report('readiness')
    elif intent=='full-assessment':
        step('discovery','qa-stack-discovery','inspect','Inventory available architecture and reviewed evidence; Git is optional.')
        for domain in r['domains']:
            step(domain,DOMAINS[domain],'plan',f'Assess selected {domain} risk and plan validation; no active test.',after=('discovery',))
        step('architecture','qa-architect','plan','Assemble scoped quality plan and unresolved criteria.',after=tuple(r['domains']))
        report('architecture')
    elif intent=='publish':
        report()
        step('publish','qa-mcp-'+r['destination'],'publish','Publish exact approved redacted content to verified destination.',requires=('report',),capability=r['destination'],approval='exact-content-and-destination')
    else:report()
    return steps

def new_state(request):
    return {'schema_version':'1.0','request':validate_request(request),'events':[]}

def output_fingerprints(event,application_root):
    if application_root is None:raise WorkflowError('Artifact root is required for verified output receipts.')
    root=Path(application_root).resolve();result=[]
    if len(event.get('outputs',[]))>16:raise WorkflowError('Output receipt limit exceeded; provide a small evidence index.')
    for ref in event.get('outputs',[]):
        if ref['provenance']=='missing':continue
        path=(root/ref['path']).resolve()
        if not path.is_relative_to(root) or not path.is_file():raise WorkflowError('Evidence path unavailable or outside root.')
        pre=path.stat()
        if not 0<pre.st_size<=MAX_EVIDENCE_BYTES:raise WorkflowError('Evidence receipt exceeds bounded hashing limit; use a small source-linked summary.')
        h=hashlib.sha256();size=0
        with path.open('rb') as stream:
            for chunk in iter(lambda:stream.read(65536),b''):
                size+=len(chunk)
                if size>MAX_EVIDENCE_BYTES:raise WorkflowError('Evidence grew beyond the hashing limit.')
                h.update(chunk)
        post=path.stat()
        if size!=pre.st_size or (pre.st_size,pre.st_mtime_ns,pre.st_ino)!=(post.st_size,post.st_mtime_ns,post.st_ino):
            raise WorkflowError('Evidence changed during inspection.')
        result.append({'path':ref['path'],'sha256':h.hexdigest(),'bytes':size})
    return result

def replay(state, application_root=None):
    if not isinstance(state,dict) or state.get('schema_version')!='1.0' or not isinstance(state.get('events'),list):raise WorkflowError('Invalid workflow state.')
    if len(state['events'])>128:raise WorkflowError('Workflow receipt count exceeds bounded limit; start a linked new work item.')
    request=validate_request(state.get('request'))
    stage_specs={s['id']:s for s in graph(request)};last={};hist={k:[] for k in stage_specs}
    def disposition(key,active=None):
        active=set() if active is None else active
        if key in active:raise WorkflowError('Dependency loop.')
        active.add(key)
        if key in last:return last[key]['status']
        s=stage_specs[key]
        hard=[disposition(d,set(active)) for d in s['requires']]
        if any(t in {'failed','blocked','not-executed','blocked-dependency'} for t in hard):return 'blocked-dependency'
        if any(t!='complete' for t in hard):return 'waiting'
        if any(disposition(d,set(active)) not in TERMINAL|{'blocked-dependency'} for d in s['after']):return 'waiting'
        return 'planned'
    for event in state['events']:
        if not isinstance(event,dict):raise WorkflowError('Malformed workflow event.')
        sid=event.get('stage_id')
        if sid not in stage_specs:raise WorkflowError('Stage is not part of this selected workflow.')
        s=stage_specs[sid]
        for field in IDENTITY:
            if event.get(field)!=request[field]:raise WorkflowError(f'Immutable work {field} changed; new work/revision required.')
        if event.get('role')!=s['role'] or event.get('activity')!=s['activity'] or event.get('objective')!=s['objective']:
            raise WorkflowError('Handoff role, objective or activity differs from the selected stage.')
        errors=check_handoff(event,application_root)
        if errors:raise WorkflowError('; '.join(errors))
        if event.get('output_fingerprints')!=output_fingerprints(event,application_root):raise WorkflowError('Output evidence changed or lacks recorded fingerprints.')
        status=event['status'];prev=last.get(sid)
        resume=prev and prev['status'] in ('blocked','not-executed')
        if prev:
            if instant(event['updated_at'])<=instant(prev['updated_at']):raise WorkflowError('Stale or duplicate stage receipt.')
            if prev['status'] in ('complete','failed'):raise WorkflowError('Completed or failed attempt is immutable; use a separate retest/work item.')
            if prev['status']=='in-progress' and status=='in-progress':raise WorkflowError('Uncertain active stage: reconcile, do not repeat.')
            if resume and (not text(event.get('resume_reason')) or not event.get('inputs')):raise WorkflowError('Resume blocked stage only with changed evidence/reconciliation.')
        elif disposition(sid)!='planned':raise WorkflowError('Stage dependencies are not satisfied.')
        if status=='planned':raise WorkflowError('A handoff is a result/active receipt, not another plan.')
        if any(d in last and instant(event['updated_at'])<instant(last[d]['updated_at']) for d in s['requires']+s['after']):
            raise WorkflowError('Stage receipt predates its dependency evidence.')
        if request['scope'] in ('offline-artifact','production-readonly') and s['activity'] in ('execute','modify','publish') and status not in ('blocked','not-executed'):
            raise WorkflowError('Selected scope does not permit this effect; no active stage.')
        if s['activity'] in ('execute','modify','publish') and event.get('effect_scope')=='local-fixture' and request['scope']!='local-fixture':raise WorkflowError('Synthetic execution may not stand in for another environment.')
        if s['activity'] in ('execute','modify','publish') and request['scope']!='local-fixture' and status in ('in-progress','complete','failed') and any(o.get('provenance')=='synthetic' for o in event['outputs']):
            raise WorkflowError('Synthetic artifacts cannot establish real execution in the selected environment.')
        if s['approval_boundary'] and status in ('in-progress','complete','failed') and not text(event.get('authorization_reference')):
            raise WorkflowError('This stage needs a reference to actual scoped authorization, not inferred consent.')
        paths=[o for o in event['outputs'] if o.get('kind')=='native-run']
        if paths and not s['native_record']:raise WorkflowError('Native result attached to a non-native stage.')
        if s['native_record'] and (status in ('complete','failed') or paths):
            if len(paths)!=1 or application_root is None:raise WorkflowError('Native execution needs exactly one validated source record in the artifact root.')
            path=(Path(application_root).resolve()/paths[0]['path']).resolve()
            native=json.loads(path.read_text(encoding='utf-8'));result=check_native(native,application_root)
            if not result['valid'] or any(native.get(k)!=request[k] for k in ('application_id','environment','revision')):
                raise WorkflowError('Native evidence is invalid or belongs to a different scope.')
            if native.get('status')!=('passed' if status=='complete' else status):
                raise WorkflowError('Native test outcome contradicts stage result; preserve failure.')
        last[sid]=event;hist[sid].append(event)
    summary=[]
    for sid,spec in stage_specs.items():
        status=disposition(sid);capability=spec['capability'];available=request.get('capabilities',{}).get(capability,'unknown') if capability else 'available'
        if status=='planned':
            if request['scope'] in ('offline-artifact','production-readonly') and spec['activity'] in ('execute','modify','publish'):
                action='record-not-executed-scope'
            elif available=='unavailable':
                action='record-blocked-use-permitted-fallback'
            elif available=='unknown':
                action='discover-capability-before-asking'
            elif spec['approval_boundary']:
                action='verify-existing-scoped-approval'
            else:action='ready'
        elif status=='in-progress':action='reconcile-active-state'
        elif status=='waiting':action='wait-for-dependency'
        elif status=='blocked-dependency':action='preserve-dependent-gap'
        elif status in ('blocked','not-executed'):action='resume-only-on-new-evidence'
        else:action='preserve-receipt'
        summary.append({**spec,'status':status,'next_action':action,'deliverable':ROLES[spec['role']]['deliverable'],'receipt':last.get(sid),'attempts':len(hist[sid])})
    return {'request':request,'stages':summary,'stateDigest':digest(state),'scope':'Local coordination only. Verify actual capabilities, approvals and evidence; no execution or authorization is granted.'}

def add_event(state,event,application_root):
    replay(state,application_root)
    errors=check_handoff(event,application_root)
    if errors:raise WorkflowError('; '.join(errors))
    event=copy.deepcopy(event);event['output_fingerprints']=output_fingerprints(event,application_root)
    candidate=copy.deepcopy(state);candidate['events'].append(event);replay(candidate,application_root);return candidate

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    for name in ('plan','next','record'):
        a=sub.add_parser(name);a.add_argument('--request' if name=='plan' else '--state',required=True,type=Path)
        if name!='plan':a.add_argument('--application-root',type=Path,required=True)
        if name=='record':a.add_argument('--handoff',required=True,type=Path)
        a.add_argument('--output',type=Path)
    a=p.parse_args()
    try:
        if a.command=='plan':result=new_state(json.loads(a.request.read_text(encoding='utf-8')))
        else:
            state=json.loads(a.state.read_text(encoding='utf-8'))
            result=replay(state,a.application_root) if a.command=='next' else add_event(state,json.loads(a.handoff.read_text(encoding='utf-8')),a.application_root)
        payload=json.dumps(result,indent=2,allow_nan=False)+'\n'
        if a.output:
            with a.output.open('x',encoding='utf-8') as f:f.write(payload)
        else:print(payload,end='')
        return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'blocked','error':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
