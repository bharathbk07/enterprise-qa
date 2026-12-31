#!/usr/bin/env python3
"""Preview bounded, repository-optional application knowledge from selected local evidence."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from datetime import datetime
from application_knowledge import scope, load, digest, propose, identifier, label, fingerprint

LIMIT = 8 * 1024 * 1024
METHODS = {'GET','POST','PUT','PATCH','DELETE','HEAD','OPTIONS','TRACE'}
ALIAS = re.compile(r'https?://origin-[1-9][0-9]{0,3}\.invalid/route-[1-9][0-9]{0,3}\Z')
ROUTE = re.compile(r'/(?:[A-Za-z0-9_.~/-]|\{[A-Za-z_][A-Za-z0-9_-]{0,63}\})*\Z')
FRAMEWORKS = {'react','vue','angular','@angular/core','next','nuxt','express','fastify','koa','@nestjs/core','playwright','@playwright/test','jest','vitest','cypress','selenium-webdriver','typescript','axios','pg','mongoose','redis'}

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result: raise ValueError('Duplicate JSON key')
        result[key] = value
    return result

def decode(data):
    return json.loads(data, object_pairs_hook=unique)

def read_selected(root, ref):
    # Never enumerate the checkout, follow symlinks, read environment variables,
    # access a network or execute scripts from the selected application.
    if not isinstance(ref,str) or not ref or chr(92) in ref or ':' in ref or any(part in ('','..','.') for part in ref.split('/')): raise ValueError('Unsafe relative evidence path')
    path = root / ref
    if not path.resolve(strict=True).is_relative_to(root) or not path.is_file(): raise ValueError('Evidence outside application root or not a file')
    for parent in [path,*path.parents]:
        if parent == root: break
        if parent.is_symlink(): raise ValueError('Selected evidence symlinks are not allowed')
    with path.open('rb') as stream: data = stream.read(LIMIT+1)
    if not data or len(data)>LIMIT: raise ValueError('Selected evidence exceeds 8 MiB limit')
    return data,hashlib.sha256(data).hexdigest()

def preview(root, environment, revision, observed_at, *, contract=None, manifest=None, recording=None):
    root,app=scope(root)
    identifier(environment);label(revision,128)
    at=datetime.fromisoformat(observed_at.replace('Z','+00:00'))
    if at.utcoffset() is None or at.utcoffset().total_seconds()!=0: raise ValueError('Observation time must be UTC')
    if not any((contract,manifest,recording)): raise ValueError('Select at least one available evidence source; Git is optional')
    base=load(root,app);nodes={};claims={};receipts={};gaps=[]
    def selected(ref):
        data,sha=read_selected(root,ref)
        if ref in receipts and receipts[ref]!=sha: raise ValueError('Evidence changed during discovery')
        receipts[ref]=sha
        return data
    def node(kind,key,title):
        id=kind+'-'+digest([app,kind,key])[:32]
        nodes[id]={'id':id,'type':kind,'label':title}
        if len(nodes)>100: raise ValueError('More than 100 nodes; select a smaller source or recording')
        return id
    def claim(subject,predicate,refs,**target):
        row=dict(subject=subject,predicate=predicate,environment=environment,revision=revision,state='observed',source_role='qa-stack-discovery',observed_at=observed_at,evidence=refs,**target)
        claims[digest(row)]=row
        if len(claims)>200: raise ValueError('More than 200 claims; select a smaller source or recording')
    application=node('application',app,'Discovered application')
    counts={'declared_operations':0,'declared_framework_dependencies':0,'recorded_screens':0,'recorded_endpoints':0}
    if contract:
        spec=decode(selected(contract))
        if not isinstance(spec,dict) or not isinstance(spec.get('openapi'),str) or not re.fullmatch(r'3\.[01]\.\d+',spec['openapi']) or not isinstance(spec.get('paths'),dict):
            raise ValueError('Select a reviewed OpenAPI 3.0/3.1 JSON contract')
        for route, item in sorted(spec['paths'].items()):
            if len(route)>130 or not ROUTE.fullmatch(route) or any(p in ('.','..') for p in route.split('/')) or not isinstance(item,dict):
                raise ValueError('Unsupported or unreviewed route; provide sanitized route templates')
            if '$ref' in item:
                gaps.append('Referenced path items not resolved');continue
            for method in sorted(METHODS):
                if method.lower() not in item: continue
                op=item[method.lower()]
                if not isinstance(op,dict) or '$ref' in op:
                    gaps.append('Referenced or invalid operations not resolved');continue
                # Contract routes are explicitly reviewed, not extracted from live URLs.
                endpoint=node('endpoint',['contract',method,route],method+' '+route)
                claim(application,'contains',[contract],object=endpoint)
                responses=op.get('responses',{})
                if not isinstance(responses,dict): raise ValueError('Invalid response declarations')
                codes=sorted(k for k in responses if re.fullmatch(r'(?:[1-5][0-9]{2}|[1-5]XX|default)',k))
                if codes: claim(endpoint,'declared-response-codes',[contract],value=', '.join(codes))
                counts['declared_operations']+=1
        gaps.append('Contract declarations are not runtime proof or approved business acceptance. Descriptions, examples, servers, schema values and references are not imported.')
    if manifest:
        package=decode(selected(manifest))
        if not isinstance(package,dict): raise ValueError('Select a reviewed package.json object')
        declared=set()
        for section in ('dependencies','devDependencies','peerDependencies'):
            deps=package.get(section,{})
            if not isinstance(deps,dict): raise ValueError('Invalid dependency object')
            for name in sorted(set(deps)&FRAMEWORKS):
                declared.add(name)
        for name in sorted(declared):
            dep=node('dependency',['package',name],name)
            claim(application,'depends-on',[manifest],object=dep)
            claim(dep,'declaration-only',[manifest],value='Listed in selected package manifest; actual installation/version/use unverified')
        counts['declared_framework_dependencies']=len(declared)
        gaps.append('Manifest inventory is limited to known framework names; no execution, version resolution or deployment inference.')
    if recording:
        meta_ref=recording+'/session.json';events_ref=recording+'/events.jsonl'
        meta=decode(selected(meta_ref));data=selected(events_ref)
        if not isinstance(meta,dict) or meta.get('application_id')!=app or meta.get('schema_version')!='1.0' or meta.get('privacy')!='mask' or not isinstance(meta.get('ended_at'),str) or not isinstance(meta.get('recording_id'),str):
            raise ValueError('Select a finalized masked recording for this application')
        # Aliases have meaning only within an individual recording. Include both
        # selected source fingerprints; never correlate aliases across sessions.
        session=digest([receipts[meta_ref],receipts[events_ref]])
        refs=[meta_ref,events_ref];screens=set();endpoints=set();statuses={}
        for line in data.splitlines():
            event=decode(line)
            if not isinstance(event,dict): raise ValueError('Invalid recording event')
            url=event.get('url')
            if not isinstance(url,str) or not ALIAS.fullmatch(url): continue
            if event.get('type')=='step' and event.get('kind')=='navigation' and event.get('main_frame') is True:
                # Use frame URL on navigation, not asynchronous current page URL.
                url=event.get('frameUrl')
                if not isinstance(url,str) or not ALIAS.fullmatch(url):continue
                screen=node('screen',['recording',session,url], 'Observed screen '+url.split('/')[-1]+' ('+url.split('/')[2].split('.')[0]+')')
                screens.add(screen)
            if event.get('type')=='api' and isinstance(event.get('method'),str) and event['method'] in METHODS and type(event.get('status')) is int and 100<=event['status']<=599:
                endpoint=node('endpoint',['recording',session,event['method'],url], event['method']+' '+url)
                endpoints.add(endpoint);statuses.setdefault(endpoint,set()).add(event['status'])
        for screen in sorted(screens):claim(application,'contains',refs,object=screen)
        for endpoint in sorted(endpoints):
            claim(application,'contains',refs,object=endpoint)
            claim(endpoint,'recorded-http-statuses',refs,value=', '.join(map(str,sorted(statuses[endpoint]))))
        counts['recorded_screens']=len(screens);counts['recorded_endpoints']=len(endpoints)
        gaps.append('Recording is partial observation: no asserted business outcome, cross-session route identity, request causality, unvisited routes or role coverage.')
        if meta.get('capture_incomplete') is not False:gaps.append('Recorder reports incomplete or unknown capture status.')
    # Recheck input identity and ensure preview digest describes the exact bytes parsed.
    for ref,sha in receipts.items():
        if fingerprint(root,ref)!=sha:raise ValueError('Selected evidence changed; re-discover')
    batch={'application_id':app,'expected_graph_digest':digest(base),'nodes':list(nodes.values()),'claims':list(claims.values())}
    result,summary=propose(root,app,base,batch)
    prior_ids={c['id'] for c in base['claims']}
    for row in result['claims']:
        if row['id'] not in prior_ids:
            if any(receipts.get(ref['path'])!=ref['sha256'] for ref in row['evidence']):raise ValueError('Evidence drift; re-discover')
    return {'batch':batch,'preview':summary,'counts':counts,'evidence':[{'path':p,'sha256':s} for p,s in sorted(receipts.items())],'gaps':sorted(set(gaps+['Business rules, NFR targets, test results and release approval remain unconfirmed.'])), 'git_required':False,'graph_written':False,'release_authorized':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--application-root',type=Path,required=True);p.add_argument('--environment',required=True);p.add_argument('--revision',required=True);p.add_argument('--observed-at',required=True)
    p.add_argument('--contract',help='Explicit reviewed OpenAPI JSON path relative to application root')
    p.add_argument('--manifest',help='Explicit reviewed package.json path relative to application root')
    p.add_argument('--recording',help='Finalized masked recording directory relative to application root')
    a=p.parse_args()
    try:
        out=preview(a.application_root,a.environment,a.revision,a.observed_at,contract=a.contract,manifest=a.manifest,recording=a.recording)
        print(json.dumps(out,indent=2,ensure_ascii=False));return 0
    except (ValueError,OSError,TypeError,AttributeError,KeyError,RecursionError) as exc:
        print('Discovery rejected: '+str(exc),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
