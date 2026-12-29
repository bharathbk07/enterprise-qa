#!/usr/bin/env python3
"""Bounded, local-only JMeter MCP discovery and read operations.

Use a connected native client first. This optional CLI uses one standard paired
session per batch; it never starts a server, opens/edits a GUI plan or runs load.
"""
import argparse
import http.client
import json
import math
import os
import re
import stat
import uuid
from pathlib import Path, PureWindowsPath
from urllib.parse import urlsplit

PROTOCOL = '2025-03-26'
MAX_RESPONSE = 4 * 1024 * 1024
MAX_REQUEST = 128 * 1024
MAX_OPERATIONS = 12
SUPPORTED_BRIDGES = {'0.14.1','0.15.0','0.16.0'}
# Defense in depth: the dynamic server annotation alone cannot grant permissions.
READ_TOOLS = {
    'get_runtime_info', 'get_tree_state', 'calculate_workload', 'validate_plan',
    'trace_variable_dependencies','analyze_jtl','compare_baseline','validate_sla',
    'preflight_run','validate_test_data','preview_population_plan','preview_plan_patch',
    'get_execution_metrics','get_recording_status',
}
FILE_FIELDS = {'plan_file','jtl_file','baseline_jtl','candidate_jtl','csv_file','data_file'}
REQUIRED = {'get_runtime_info','get_tree_state'}

class McpError(RuntimeError):
    pass

def validate_value(schema,value):
    if not isinstance(schema,dict):raise McpError('Malformed tool field schema.')
    kind=schema.get('type')
    if kind=='number':valid=type(value) in (int,float) and (type(value) is int or math.isfinite(value))
    elif kind=='integer':valid=type(value) is int
    elif kind=='string':valid=isinstance(value,str)
    elif kind=='boolean':valid=type(value) is bool
    elif kind=='array':
        valid=isinstance(value,list) and len(value)<=100
        if valid and 'items' in schema:
            for item in value:validate_value(schema['items'],item)
    elif kind=='object':valid=isinstance(value,dict)
    else:raise McpError('Unsupported tool field type.')
    if not valid or ('enum' in schema and value not in schema['enum']):raise McpError('Argument type or enum does not match the discovered schema.')

def endpoint(value):
    try:
        u=urlsplit(value)
        if u.scheme!='http' or u.hostname!='127.0.0.1' or not u.port or u.path!='/mcp' or u.username or u.password or u.query or u.fragment:
            raise ValueError
        return u.port
    except (ValueError,TypeError):
        raise McpError('Use the exact local IPv4 loopback http://127.0.0.1:<port>/mcp URL.')

def private_token(path):
    if not path:return None
    # Legacy developer standalone mode only. The regular GUI uses native pairing, not tokens.
    if os.name!='posix':
        raise McpError('Legacy token-file mode is supported on POSIX only; use native GUI pairing on Windows.')
    path=Path(path)
    try:
        fd=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
        with os.fdopen(fd,'r',encoding='ascii') as f:
            meta=os.fstat(f.fileno())
            if not stat.S_ISREG(meta.st_mode) or meta.st_uid!=os.getuid() or meta.st_mode & 0o077:
                raise McpError('Standalone credential file must be owner-only and not a symlink.')
            token=f.read(513).strip()
    except (OSError,UnicodeError):
        raise McpError('Unable to read the selected private standalone credential file.') from None
    if not re.fullmatch(r'[A-Za-z0-9_.~-]{16,512}',token):
        raise McpError('Invalid standalone credential format.')
    return token

def parse_result(data, request_id, media_type):
    if media_type.split(';')[0].strip()=='text/event-stream':
        matches=[]
        for event in data.decode('utf-8').replace('\r\n','\n').split('\n\n'):
            body='\n'.join(line[5:].lstrip() for line in event.splitlines() if line.startswith('data:'))
            if body:
                msg=json.loads(body)
                if isinstance(msg,dict) and msg.get('id')==request_id:matches.append(msg)
        if len(matches)!=1:raise McpError('Expected one matching MCP stream response.')
        msg=matches[0]
    else:
        if media_type.split(';')[0].strip()!='application/json':
            raise McpError('Unexpected MCP response content type.')
        msg=json.loads(data)
    if not isinstance(msg,dict) or msg.get('jsonrpc')!='2.0' or msg.get('id')!=request_id or 'error' in msg or 'result' not in msg:
        raise McpError('MCP returned an error or mismatched response. Do not retry blindly.')
    return msg['result']

class Client:
    def __init__(self,url,mode='embedded-gui',token=None,timeout=90):
        self.port=endpoint(url);self.mode=mode;self.token=token;self.timeout=timeout;self.session=None;self.tools={};self.info=None
        if mode not in ('embedded-gui','standalone') or (mode=='embedded-gui' and token) or (mode=='standalone' and not token):
            raise McpError('Choose GUI pairing or explicit advanced standalone credentials; never switch modes silently.')
    def request(self,method,params=None,notification=False,http_method='POST'):
        headers={'Accept':'application/json, text/event-stream','Content-Type':'application/json'}
        if self.token:headers['Authorization']='Bearer '+self.token
        if self.session:headers.update({'Mcp-Session-Id':self.session,'MCP-Protocol-Version':PROTOCOL})
        body=None;request_id=None
        if http_method=='POST':
            packet={'jsonrpc':'2.0','method':method}
            if not notification:request_id=str(uuid.uuid4());packet['id']=request_id
            if params is not None:packet['params']=params
            body=json.dumps(packet,allow_nan=False,separators=(',',':')).encode()
            if len(body)>MAX_REQUEST:raise McpError('MCP request exceeds local bound.')
        conn=http.client.HTTPConnection('127.0.0.1',self.port,timeout=self.timeout)
        try:
            conn.request(http_method,'/mcp',body,headers)
            resp=conn.getresponse()
            if resp.status not in (200,202,204):
                if resp.status==403:raise McpError('Native pairing or access declined; no retry. Start a session only after the user consents.')
                if resp.status==401:raise McpError('Local session authentication rejected. Check the selected endpoint or credential.')
                if resp.status==404:raise McpError('MCP endpoint or session unavailable; rediscover rather than retrying.')
                raise McpError(f'Local MCP returned HTTP {resp.status}; no redirect or retry.')
            if http_method=='DELETE' or notification:
                if resp.status not in (202,204,200):raise McpError('MCP notification not accepted.')
                return None
            if resp.status!=200:raise McpError('MCP response missing.')
            session=resp.getheader('Mcp-Session-Id')
            if method=='initialize' and session:
                if not re.fullmatch(r'[A-Za-z0-9_=-]{16,128}',session):raise McpError('Malformed MCP session identifier.')
                self.session=session
            size=resp.getheader('Content-Length')
            if size and int(size)>MAX_RESPONSE:raise McpError('MCP response exceeds limit.')
            raw=resp.read(MAX_RESPONSE+1)
            if len(raw)>MAX_RESPONSE:raise McpError('MCP response exceeds limit.')
            return parse_result(raw,request_id,resp.getheader('Content-Type') or '')
        except (OSError,http.client.HTTPException,ValueError,UnicodeError):
            raise McpError('Local MCP request failed or timed out. Check server state; no automatic retry.') from None
        finally:conn.close()
    def connect(self,expected_instance=None):
        init=self.request('initialize',{'protocolVersion':PROTOCOL,'clientInfo':{'name':'enterprise-qa-jmeter','version':'0.4.0'},'capabilities':{}})
        if not isinstance(init,dict) or init.get('protocolVersion')!=PROTOCOL or init.get('serverInfo',{}).get('name') not in ('jmeter-mcp','feather-wand'):
            raise McpError('Unrecognized JMeter MCP server/protocol.')
        if self.mode=='embedded-gui' and not self.session:
            raise McpError('Native paired GUI session header missing; refuse legacy or standalone fallback.')
        self.request('notifications/initialized',notification=True)
        cursor=None;seen=set()
        for _ in range(8):
            result=self.request('tools/list',{'cursor':cursor} if cursor else {})
            if not isinstance(result,dict) or not isinstance(result.get('tools'),list):raise McpError('Invalid tool inventory.')
            for tool in result['tools']:
                if not isinstance(tool,dict) or not isinstance(tool.get('name'),str) or tool['name'] in self.tools or len(self.tools)>=256:
                    raise McpError('Invalid/oversized tool inventory.')
                self.tools[tool['name']]=tool
            cursor=result.get('nextCursor')
            if not cursor:break
            if not isinstance(cursor,str) or cursor in seen:raise McpError('Invalid inventory continuation.')
            seen.add(cursor)
        else:raise McpError('Tool inventory page limit reached.')
        if not REQUIRED<=self.tools.keys():raise McpError('Required JMeter runtime tools missing.')
        info=self.call('get_runtime_info',{})
        if not isinstance(info,dict) or info.get('bridgeVersion') not in SUPPORTED_BRIDGES or info.get('jmeterVersion')!='5.6.3' or info.get('javaFeature')!=21 or info.get('ownerMode')!=self.mode:
            raise McpError('JMeter/MCP/Java version or owner mode is incompatible.')
        if not isinstance(info.get('instanceId'),str) or not info['instanceId'] or (expected_instance and expected_instance!=info['instanceId']):
            raise McpError('Endpoint instance changed; explicitly reselect it.')
        if not isinstance(info.get('tools'),list) or set(info['tools'])!=set(self.tools):
            raise McpError('Runtime inventory differs from tools/list.')
        if self.mode=='embedded-gui' and info.get('guiManualLocalSessionMode') is not True:
            raise McpError('Expected the native manual-pairing GUI mode.')
        self.info=info
        return {key:info.get(key) for key in ('bridgeVersion','jmeterVersion','javaFeature','ownerMode','instanceId','planRevision','planDirty','associatedFile','atomicGuiTreeSnapshotSupported')} | {'toolCount':len(self.tools),'readOperations':sorted(t for t in READ_TOOLS if self._read_allowed(t))}
    def _read_allowed(self,name):
        tool=self.tools.get(name,{})
        annotations=tool.get('annotations',{})
        return name in READ_TOOLS and isinstance(annotations,dict) and annotations.get('readOnlyHint') is True
    def call(self,name,args):
        if not self._read_allowed(name):raise McpError(f'Tool {name} is unavailable or not an allowlisted advertised read operation.')
        schema=self.tools[name].get('inputSchema')
        if not isinstance(schema,dict) or schema.get('type')!='object' or not isinstance(args,dict):
            raise McpError('Unsupported/malformed operation schema.')
        props=schema.get('properties',{})
        if not isinstance(props,dict) or set(args)-set(props) or not set(schema.get('required',[]))<=set(args):
            raise McpError('Arguments do not match discovered tool fields.')
        for key,value in args.items():validate_value(props[key],value)
        result=self.request('tools/call',{'name':name,'arguments':args})
        if not isinstance(result,dict) or result.get('isError') is True:raise McpError(f'Read operation {name} failed; preserve this as incomplete, not a pass.')
        content=result.get('content')
        if not isinstance(content,list) or len(content)!=1 or not isinstance(content[0],dict) or content[0].get('type')!='text' or not isinstance(content[0].get('text'),str):
            raise McpError('Unsupported MCP result shape.')
        value=content[0]['text']
        try:return json.loads(value)
        except ValueError:
            if name=='get_tree_state':return value
            raise McpError('Expected structured JSON evidence.')
    def close(self):
        if self.session:
            try:self.request(None,http_method='DELETE')
            finally:self.session=None

def validate_operations(packet,root=None):
    if not isinstance(packet,dict) or not isinstance(packet.get('operations'),list) or not 1<=len(packet['operations'])<=MAX_OPERATIONS:
        raise McpError('Select one to twelve read operations.')
    if len(json.dumps(packet,allow_nan=False).encode())>MAX_REQUEST:raise McpError('Read operation batch exceeds local bound.')
    ops=[]
    for op in packet['operations']:
        if not isinstance(op,dict) or op.get('tool') not in READ_TOOLS or not isinstance(op.get('arguments'),dict):
            raise McpError('Only explicit allowlisted read operations are accepted.')
        name,args=op['tool'],dict(op['arguments'])
        if name=='get_tree_state':
            args.setdefault('depth',2)
            if type(args['depth']) is not int or not 0<=args['depth']<=4:raise McpError('Tree inspection depth must be 0..4.')
        for field in FILE_FIELDS & args.keys():
            path=args[field]
            if root is None:raise McpError('File operations require the selected --artifact-root, matching the server workspace.')
            if not isinstance(path,str) or not path or '\\' in path or Path(path).is_absolute() or PureWindowsPath(path).drive or '..' in Path(path).parts:
                raise McpError('File arguments must be portable relative paths within the selected artifact root.')
            root_path=Path(root).resolve();resolved=(root_path/path).resolve()
            if not resolved.is_relative_to(root_path) or not resolved.is_file():
                raise McpError('Selected file is missing or outside the artifact root.')
        ops.append((name,args))
    return ops

def execute(url,mode,packet=None,root=None,token=None,expected_instance=None):
    # Validate caller intent before presenting a native pairing prompt.
    ops=validate_operations(packet,root) if packet is not None else []
    client=Client(url,mode,token);results=[];runtime=None;failure=None;closed=None
    try:
        runtime=client.connect(expected_instance)
        for name,args in ops:
            try:results.append({'tool':name,'status':'observed','result':client.call(name,args)})
            except McpError as err:
                results.append({'tool':name,'status':'blocked','reason':str(err)})
                failure=str(err);break
    except McpError as err:
        failure=str(err)
    finally:
        if client.session:
            try:client.close();closed=True
            except McpError:closed=False
    if runtime is None:
        raise McpError(failure or 'Runtime unavailable.')
    return {'status':'partial' if failure or closed is False else 'complete','runtime':runtime,'results':results,'sessionClosed':closed,'limitation':failure or ('Session close not verified' if closed is False else None),'scope':'Read-only MCP operations; no plan opened, edited or executed. Evidence remains scoped to selected local artifacts.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--url',default='http://127.0.0.1:7397/mcp')
    p.add_argument('--mode',choices=['embedded-gui','standalone'],default='embedded-gui')
    p.add_argument('--token-file');p.add_argument('--expected-instance');p.add_argument('--artifact-root');p.add_argument('--request',type=Path)
    a=p.parse_args()
    try:
        if a.request and a.request.stat().st_size>MAX_REQUEST:raise McpError('Read request file exceeds limit.')
        packet=json.loads(a.request.read_text(encoding='utf-8')) if a.request else None
        result=execute(a.url,a.mode,packet,a.artifact_root,private_token(a.token_file),a.expected_instance)
        print(json.dumps(result,indent=2,allow_nan=False))
        return 0 if result['status']=='complete' and result['sessionClosed'] is not False else 2
    except (McpError,OSError,ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'blocked','error':str(e) if isinstance(e,McpError) else 'Invalid arguments or local file; no operations completed.'}))
        return 2
if __name__=='__main__':raise SystemExit(main())
