#!/usr/bin/env python3
"""Read-only readiness summary for Enterprise QA; no installation, MCP calls or settings writes."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def version(command):
    executable = shutil.which(command)
    if not executable:
        return {'status':'missing'}
    try:
        r=subprocess.run([executable,'--version'],capture_output=True,text=True,timeout=8,check=False)
        return {'status':'available','version':r.stdout.strip().splitlines()[0]} if r.returncode==0 and r.stdout.strip() else {'status':'unverified'}
    except (OSError,subprocess.TimeoutExpired):
        return {'status':'unverified'}

def inspect(root=ROOT, workspace=None, platform=None):
    root=Path(root);catalog=json.loads((root/'skill-definition.json').read_text())
    result={'package_version':catalog['package_version'],'skills':len(catalog['skills']),'python':{'status':'available' if sys.version_info >= (3,11) else 'unsupported','version':'.'.join(map(str,sys.version_info[:3]))},'node':version('node'),'npm':version('npm'),'mcp':'not-checked; inspect actual host discovery and authorized smoke calls'}
    node=result['node']
    if node.get('status')=='available':
        try:
            if int(node['version'].lstrip('v').split('.')[0])<22:node['status']='unsupported'
        except (ValueError,IndexError):node['status']='unverified'
    entry=root/'recorder/dist/src/cli.js'
    result['recorder']={'status':'build-required'} if not entry.is_file() else {'status':'present-not-verified'}
    if entry.is_file() and node.get('status')=='available':
        try:
            r=subprocess.run([shutil.which('node'),str(entry),'doctor'],cwd=root/'recorder',capture_output=True,text=True,timeout=10,check=False)
            value=json.loads(r.stdout) if r.returncode==0 else {}
            if isinstance(value,dict) and 'browser_present' in value:
                result['recorder']={'status':'browser-present' if value['browser_present'] else 'browser-missing','playwright':value.get('playwright'),'headful_display':value.get('headful_display'),'note':'Browser existence only; launch/recording not checked.'}
        except (OSError,subprocess.TimeoutExpired,ValueError):
            pass
    if workspace:
        w=Path(workspace).resolve()
        paths={'cursor':'.cursor/skills','claude-code':'.claude/skills','vscode-copilot':'.agents/skills','codex':'.agents/skills','antigravity':'.agents/skills'}
        if platform in paths:
            count=sum((w/paths[platform]/s['id']/'SKILL.md').is_file() for s in catalog['skills'])
            result['workspace']={'installed_skill_files':count,'expected_skill_files':len(catalog['skills']),'native_client_discovery':'not-checked'}
        else:result['workspace']={'toolkit_receipt_present':(w/'.qa-agent/.install-state.json').is_file(),'native_client_discovery':'not-checked'}
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--workspace');p.add_argument('--platform',choices=['cursor','claude-code','vscode-copilot','codex','antigravity','chatgpt-portable']);a=p.parse_args()
    print(json.dumps(inspect(workspace=a.workspace,platform=a.platform),indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
