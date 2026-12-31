#!/usr/bin/env python3
"""Dependency-free emitted-format integrity checks; not native client acceptance."""
import hashlib,json,re,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def header(path,name):
    text=path.read_text();assert text.startswith('---\n') and len(text.splitlines())<500
    front=text.split('---',2)[1];assert re.search(r'^name: '+re.escape(name)+r'$',front,re.M)
    desc=json.loads(re.search(r'^description: (.+)$',front,re.M)[1]);assert isinstance(desc,str) and 0<len(desc)<=1024 and '<' not in desc and '>' not in desc
    assert len(name)<=64 and re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',name)
    assert not re.search(r'^\[TODO:',text,re.M)
    return text
catalog=json.loads((ROOT/'skill-definition.json').read_text());manifest=json.loads((ROOT/'agent-manifest.json').read_text())
skills={s['id']:s for s in catalog['skills']};agents={a['id']:a for a in manifest['agents']}
assert len(skills)==len(catalog['skills']) and len(agents)==len(manifest['agents']) and len(skills)==len(agents)
assert catalog['entrypoint'] in skills and manifest['entrypoint'] in agents
role_contracts=json.loads((ROOT/'contracts/agent-roles.json').read_text())['roles']
assert set(role_contracts)==set(agents)
assert all(brief['skill']==agents[role]['skill'] and all(isinstance(brief[k],str) and brief[k].strip() for k in ('inputs','deliverable','decision_boundary','handoff')) for role,brief in role_contracts.items())
contract=(ROOT/'contracts/CONTRACT.md').read_text()
interaction=(ROOT/'docs/INTERACTION.md').read_text();handoff=(ROOT/'contracts/WORKFLOW-HANDOFF.md').read_text()
assert catalog['interaction_policy']==manifest['interaction_policy']
license_text=(ROOT/'LICENSE').read_text()
assert len(contract.split())<600
assert len((ROOT/'contracts/ARCHITECTURE.md').read_text().split())<600
assert 'MIT License' in license_text and catalog['copyright']==manifest['copyright'] and catalog['copyright'] in license_text
assert catalog['license']==manifest['license']=='MIT'
assert (ROOT/'agents/LICENSE').read_text()==license_text
for name,skill in skills.items():
    p=ROOT/skill['path'];text=header(p,name);assert re.search(r'^license: MIT$',text.split('---',2)[1],re.M);assert (p.parent/'LICENSE').read_text()==license_text;assert (p.parent/'references/CONTRACT.md').read_text()==contract
    assert (p.parent/'references/INTERACTION.md').read_text()==interaction
    assert (p.parent/'references/WORKFLOW-HANDOFF.md').read_text()==handoff
    role,brief=next((r,b) for r,b in role_contracts.items() if b['skill']==name)
    rendered=(p.parent/'references/ROLE.md').read_text()
    assert f'# {role}: operational contract' in rendered and all(brief[k] in rendered for k in ('inputs','deliverable','decision_boundary','handoff'))
    for link in re.findall(r'`(references/[^`]+)`',text):assert (p.parent/link).exists(),link
for name,agent in agents.items():
    assert agent['skill'] in skills;header(ROOT/agent['prompt'],name)
    for platform,location,extension in [('cursor','.cursor/skills','.md'),('claude-code','.claude/skills','.md'),('vscode-copilot','.agents/skills','.agent.md')]:
        path=ROOT/'adapters'/platform/'agents'/(name+extension);assert (path.parent/'LICENSE.enterprise-qa').read_text()==license_text;text=header(path,name);assert f'{location}/{agent["skill"]}/SKILL.md' in text
for path in ROOT.rglob('*.json'):
    if any(x in path.parts for x in ('node_modules','.npm-cache','dist','__pycache__')):continue
    json.loads(path.read_text())
for platform,key in [('cursor','mcpServers'),('claude-code','mcpServers'),('vscode-copilot','servers')]:
    document=json.loads((ROOT/f'integrations/templates/{platform}.mcp.example.json').read_text());assert set(document[key])=={p['id'] for p in json.loads((ROOT/'integrations/catalog.json').read_text())['providers']}
    assert all(v['url'].startswith('https://') for v in document[key].values())
    assert 'NODE_TLS_REJECT_UNAUTHORIZED' not in json.dumps(document)
registry=json.loads((ROOT/'integrations/catalog.json').read_text())
for provider in registry['providers']:
    assert all(role in agents for role in provider['product_roles'])
    if 'operational_reference' in provider:assert (ROOT/provider['operational_reference']).is_file()
for runner in registry.get('local_runners',[]):assert runner['role'] in agents and (ROOT/runner['reference']).is_file()
assert set(tomllib.loads((ROOT/'integrations/templates/codex.config.example.toml').read_text())['mcp_servers'])=={p['id'] for p in registry['providers']}
for base in (ROOT/'integrations',ROOT/'skills/qa-setup/references'):
    files=base.glob('*.md')
    for path in files:
        for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
            if '://' not in target and not target.startswith('#'):assert (path.parent/target.split('#')[0]).is_file(),(path,target)

from skill_guides import render
for relative, expected in render(ROOT).items():
    path=ROOT/relative
    assert path.read_text(encoding='utf-8')==expected,relative
    for target in re.findall(r'\]\(([^)]+)\)',expected):
        assert (path.parent/target).is_file(),(relative,target)
owned=json.loads((ROOT/'distribution.json').read_text())['files'];assert len({x['path'] for x in owned})==len(owned)
for entry in owned:
    path=ROOT/entry['path'];assert path.resolve().is_relative_to(ROOT) and path.is_file();assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256'],entry['path']
print(f'Validated {len(skills)} skills, {len(agents)} roles, native adapters, template formats and {len(owned)} owned source checksums. No live connection implied.')
