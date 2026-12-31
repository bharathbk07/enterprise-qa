#!/usr/bin/env python3
"""Local per-application, evidence-linked knowledge graph. No external services."""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from functools import lru_cache
from datetime import datetime
from pathlib import Path

MAX_JSON = 8 * 1024 * 1024
MAX_EVIDENCE = 64 * 1024 * 1024
MAX_NODES, MAX_CLAIMS = 3000, 10000
TYPES = {'application','environment','role','journey','step','screen','endpoint','service','dependency','data-entity','business-rule','requirement','test-case','test-run','metric','signal','defect','hypothesis','fix','decision','artifact'}
STATES = {'observed','user-confirmed','validated','assumed','suspected'}
EDGES = {'contains','uses','calls','depends-on','reads','writes','requires','covers','exercises','observed-in','measured-by','affects','explains','addresses','retests','supersedes','supports','contradicts','relates-to'}
ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z')
SHA = re.compile(r'[a-f0-9]{64}\Z')


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',',':'), ensure_ascii=False).encode()).hexdigest()


def read_json(path):
    if path.stat().st_size > MAX_JSON: raise ValueError('JSON exceeds size limit')
    def unique(pairs):
        result = {}
        for k,v in pairs:
            if k in result: raise ValueError('Duplicate JSON key')
            result[k] = v
        return result
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def fields(obj, required, optional=()):
    if not isinstance(obj,dict) or not set(required) <= obj.keys() or obj.keys()-set(required)-set(optional):
        raise ValueError('Unexpected or missing fields: '+', '.join(required))


def identifier(value):
    if not isinstance(value,str) or not ID.fullmatch(value) or value in {'.','..'}: raise ValueError('Invalid stable identifier')
    return value


def label(value, limit=500):
    if not isinstance(value,str) or not value.strip() or len(value)>limit or any(ord(c)<32 for c in value): raise ValueError('Invalid bounded redacted text')
    return value


def scope(root):
    root = root.resolve(strict=True)
    registry = root/'application.json'
    if registry.is_symlink(): raise ValueError('Application registry symlink is not allowed')
    return root,identifier(read_json(registry)['application_id'])


def fingerprint(root, ref):
    if not isinstance(ref,str) or not ref or '\\' in ref or ':' in ref or any(p in ('','..','.') for p in ref.split('/')): raise ValueError('Unsafe relative evidence path')
    path = (root/ref).resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file(): raise ValueError('Evidence escapes application root or is not a file')
    if path.stat().st_size > MAX_EVIDENCE or path.stat().st_size == 0: raise ValueError('Evidence empty or exceeds size limit')
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def graph_path(root):
    path=root/'knowledge-graph.json'
    if path.is_symlink(): raise ValueError('Knowledge graph symlink is not allowed')
    return path


def empty(app): return {'schema_version':'1.0','application_id':app,'nodes':[], 'claims':[]}


def validate_node(row):
    fields(row,('id','type','label'))
    identifier(row['id']); label(row['label'],160)
    if row['type'] not in TYPES: raise ValueError('Unknown node type')


def validate_claim(row, nodes, *, stored=False):
    fields(row,('subject','predicate','environment','revision','state','source_role','observed_at','evidence'), ('object','value','id') if stored else ('object','value'))
    if row['subject'] not in nodes or ('object' in row)==('value' in row): raise ValueError('Unresolved subject or ambiguous object/value')
    identifier(row['predicate']);identifier(row['environment']);label(row['revision'],128);identifier(row['source_role'])
    if row['source_role'] not in role_groups(): raise ValueError('Unknown source role')
    if row['state'] not in STATES: raise ValueError('Unknown knowledge state')
    t=datetime.fromisoformat(row['observed_at'].replace('Z','+00:00'))
    if t.utcoffset() is None or t.utcoffset().total_seconds()!=0: raise ValueError('Observed time must be UTC')
    if 'object' in row:
        if row['object'] not in nodes or row['predicate'] not in EDGES: raise ValueError('Unknown edge kind or target')
    else: label(row['value'])
    refs=row['evidence']
    if not isinstance(refs,list) or len(refs)>8: raise ValueError('Invalid bounded evidence list')
    if row['state'] in {'observed','validated','user-confirmed'} and not refs: raise ValueError('Confirmed knowledge needs evidence')
    if stored:
        for ref in refs:
            fields(ref,('path','sha256'))
            if not isinstance(ref['path'],str) or not SHA.fullmatch(ref['sha256']): raise ValueError('Invalid evidence receipt')
        content={k:v for k,v in row.items() if k!='id'}
        if row.get('id')!=digest(content): raise ValueError('Claim fingerprint mismatch')
    elif any(not isinstance(ref,str) for ref in refs) or len(set(refs))!=len(refs): raise ValueError('Evidence must be unique paths')


@lru_cache(maxsize=1)
def role_groups():
    groups=read_json(Path(__file__).resolve().parents[1]/'contracts'/'knowledge-domains.json')['groups']
    return {role:group['id'] for group in groups for role in group['roles']}


def load(root,app):
    path=graph_path(root)
    g=read_json(path) if path.exists() else empty(app)
    fields(g,('schema_version','application_id','nodes','claims'))
    if g['schema_version']!='1.0' or g['application_id']!=app: raise ValueError('Application identity or graph version mismatch')
    if not isinstance(g['nodes'],list) or not isinstance(g['claims'],list) or len(g['nodes'])>MAX_NODES or len(g['claims'])>MAX_CLAIMS: raise ValueError('Graph limits exceeded')
    nodes={}
    for n in g['nodes']:
        validate_node(n)
        if n['id'] in nodes: raise ValueError('Duplicate node')
        nodes[n['id']]=n
    ids=set()
    for c in g['claims']:
        validate_claim(c,nodes,stored=True)
        if c['id'] in ids: raise ValueError('Duplicate claim')
        ids.add(c['id'])
    return g


def propose(root, app, base, batch):
    fields(batch,('application_id','expected_graph_digest','nodes','claims'))
    if batch['application_id']!=app or batch['expected_graph_digest']!=digest(base): raise ValueError('Wrong application or stale graph; re-read before applying')
    if not isinstance(batch['nodes'],list) or not isinstance(batch['claims'],list) or len(batch['nodes'])>100 or len(batch['claims'])>200: raise ValueError('Batch limits exceeded')
    nodes={n['id']:n for n in base['nodes']};claims={c['id']:c for c in base['claims']}
    old_nodes,old_claims=len(nodes),len(claims)
    for n in batch['nodes']:
        validate_node(n)
        if n['id'] in nodes and nodes[n['id']]!=n: raise ValueError('Node identity already exists with different definition')
        nodes[n['id']]=n
    for c in batch['claims']:
        validate_claim(c,nodes)
        row={**c,'evidence':[{'path':p,'sha256':fingerprint(root,p)} for p in sorted(c['evidence'])]}
        row['id']=digest(row);claims[row['id']]=row
    if len(nodes)>MAX_NODES or len(claims)>MAX_CLAIMS: raise ValueError('Graph limits exceeded')
    result={**base,'nodes':list(nodes.values()),'claims':list(claims.values())}
    if len(json.dumps(result,ensure_ascii=False).encode())>MAX_JSON: raise ValueError('Graph exceeds size limit')
    return result,{'nodes_added':len(nodes)-old_nodes,'claims_added':len(claims)-old_claims,'graph_digest':digest(result)}


def apply(root,app,batch,expected_preview_digest):
    path=graph_path(root);lock=root/'.knowledge-graph.lock'
    fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.close(fd)
    tmp=None
    try:
        base=load(root,app);result,summary=propose(root,app,base,batch)
        if summary['graph_digest'] != expected_preview_digest: raise ValueError('Re-preview: proposal or evidence changed')
        if result!=base:
            with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=root,prefix='.knowledge-graph-',delete=False) as f:
                tmp=Path(f.name);json.dump(result,f,ensure_ascii=False,separators=(',',':'));f.write('\n');f.flush();os.fsync(f.fileno())
            if digest(load(root,app))!=digest(base): raise ValueError('Graph changed during write')
            os.replace(tmp,path);tmp=None
        return summary
    finally:
        if tmp is not None: tmp.unlink(missing_ok=True)
        lock.unlink()


def query(root,g,node=None,environment=None,revision=None,depth=1):
    if depth not in (0,1,2): raise ValueError('Depth must be 0–2')
    known={n['id']:n for n in g['nodes']}
    if node is not None and node not in known: raise ValueError('Unknown node')
    scoped=[c for c in g['claims'] if (environment is None or c['environment']==environment) and (revision is None or c['revision']==revision)]
    selected={node} if node is not None else set(known)
    for _ in range(depth):
        selected.update({x for c in scoped if 'object' in c and ({c['subject'],c['object']} & selected) for x in (c['subject'],c['object'])})
    matched=[c for c in scoped if c['subject'] in selected and ('object' not in c or c['object'] in selected)]
    values={}
    for c in matched:
        if 'value' in c: values.setdefault((c['subject'],c['predicate'],c['environment'],c['revision']),set()).add(c['value'])
    result=[];cache={}
    for c in matched:
        states=[]
        for r in c['evidence']:
            if r['path'] not in cache:
                try: cache[r['path']]=fingerprint(root,r['path'])
                except (ValueError,OSError): cache[r['path']]=None
            states.append('verified' if cache[r['path']]==r['sha256'] else 'missing-or-changed')
        result.append({**c,'domain':role_groups()[c['source_role']], 'evidence_status':'missing-or-changed' if 'missing-or-changed' in states else ('verified' if states else 'unverified'), 'conflicting_values':len(values.get((c['subject'],c['predicate'],c['environment'],c['revision']),()))>1})
    return {'application_id':g['application_id'],'graph_digest':digest(g),'scope':{'environment':environment,'revision':revision},'nodes':[known[x] for x in sorted(selected)],'claims':result,'limitations':['Claims are sourced knowledge, not authorization or proof of runtime causality.','No automatic promotion of assumptions or cross-environment/revision validity.']}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--application-root',required=True,type=Path);sub=p.add_subparsers(dest='command',required=True)
    w=sub.add_parser('update');w.add_argument('--batch',required=True,type=Path);w.add_argument('--apply',action='store_true');w.add_argument('--expected-preview-digest')
    q=sub.add_parser('query');q.add_argument('--node');q.add_argument('--environment');q.add_argument('--revision');q.add_argument('--depth',type=int,default=1)
    sub.add_parser('status')
    a=p.parse_args()
    try:
        root,app=scope(a.application_root);g=load(root,app)
        if a.command=='update':
            batch=read_json(a.batch)
            if a.apply and not a.expected_preview_digest: raise ValueError('Apply requires --expected-preview-digest from preview')
            out=apply(root,app,batch,a.expected_preview_digest) if a.apply else propose(root,app,g,batch)[1];out['applied']=a.apply
        elif a.command=='query': out=query(root,g,a.node,a.environment,a.revision,a.depth)
        else: out={'application_id':app,'graph_digest':digest(g),'nodes':len(g['nodes']),'claims':len(g['claims']),'groups':read_json(Path(__file__).resolve().parents[1]/'contracts'/'knowledge-domains.json')['groups']}
        print(json.dumps(out,indent=2,ensure_ascii=False));return 0
    except (ValueError,OSError,KeyError,TypeError,AttributeError) as exc:
        print('Knowledge graph rejected: '+str(exc),file=sys.stderr);return 2

if __name__=='__main__': raise SystemExit(main())
