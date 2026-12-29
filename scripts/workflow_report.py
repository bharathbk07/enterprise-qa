#!/usr/bin/env python3
"""Render a self-contained, evidence-linked HTML status report; no network or external assets."""
import argparse
import collections
import html
import json
from pathlib import Path
from agent_workflow import replay

COLORS={'complete':'#16794b','failed':'#b9383d','blocked':'#a45c06','not-executed':'#64748b','blocked-dependency':'#946408','in-progress':'#2459a9','planned':'#64748b','waiting':'#64748b'}

def esc(v):return html.escape(str(v),quote=True)

def render(state,root):
    summary=replay(state,root);r=summary['request'];stages=summary['stages'];counts=collections.Counter(x['status'] for x in stages)
    exact=all(x['status']=='complete' for x in stages)
    headline='Selected workflow completed' if exact else 'Selected workflow has open or failed stages'
    stage_cards=[];native=[]
    for s in stages:
        receipt=s['receipt'] or {};status=s['status'];fingerprints=receipt.get('output_fingerprints',[])
        refs=[]
        for o in receipt.get('outputs',[]):
            f=next((x for x in fingerprints if x['path']==o['path']),None)
            refs.append('<li>'+esc(o['path'])+' <span class="muted">'+esc(o['provenance'])+(' · SHA-256 '+esc(f['sha256'][:12])+'…' if f else '')+'</span></li>')
            if s['native_record'] and o.get('kind')=='native-run' and f:
                record=json.loads((Path(root).resolve()/o['path']).read_text(encoding='utf-8'))
                outcomes=collections.Counter(t['status'] for t in record.get('tests',[]))
                native.append({'stage':s['id'],'status':record['status'],'total':len(record['tests']),'passed':outcomes['passed'],'failed':outcomes['failed'],'blocked':outcomes['blocked'],'not-executed':outcomes['not-executed'],'exit':record['runner_exit_code'],'tests':record['tests']})
        blockers=''.join('<li>'+esc(x)+'</li>' for x in receipt.get('blockers',[]))
        stage_cards.append(f'''<article class="stage"><div class="stagetop"><h3>{esc(s['id'].replace('-',' ').title())}</h3><span class="badge" style="background:{COLORS[status]}">{esc(status.replace('-',' '))}</span></div><p class="muted">{esc(s['role'])} · {esc(s['activity'])} · {s['attempts']} receipt(s)</p><p>{esc(s['objective'])}</p><p class="next"><strong>Next:</strong> {esc(s['next_action'].replace('-',' '))}</p>{'<h4>Evidence</h4><ul>'+''.join(refs)+'</ul>' if refs else '<p class="muted">No observed output receipt.</p>'}{'<h4>Open risks / reason</h4><ul>'+blockers+'</ul>' if blockers else ''}</article>''')
    bars=''.join(f'<span style="background:{COLORS[status]};flex:{count}" title="{esc(status)}: {count}"></span>' for status,count in sorted(counts.items()) if count)
    legend=''.join(f'<span><i style="background:{COLORS[status]}"></i>{esc(status.replace("-"," ").title())}: <b>{count}</b></span>' for status,count in sorted(counts.items()))
    native_html=[]
    for n in native:
        total=n['total'];parts=''.join(f'<span style="background:{COLORS[color]};flex:{n[key]}"></span>' for key,color in [('passed','complete'),('failed','failed'),('blocked','blocked'),('not-executed','not-executed')] if n[key])
        test_lines=''.join(f'<li>{esc(t["test_id"])} <strong>{esc(t["status"])}</strong> · {len(t["attempts"])} attempt(s)</li>' for t in n['tests'])
        native_html.append(f'''<article class="stage"><h3>{esc(n['stage'])} · native test evidence</h3><p>Runner exit <b>{esc(n['exit'])}</b> · outcome <b>{esc(n['status'])}</b> · selected test denominator <b>{total}</b></p><div class="bar testbar" role="img" aria-label="Passed {n['passed']}, failed {n['failed']}, blocked {n['blocked']}, not executed {n['not-executed']}">{parts}</div><p>Passed {n['passed']} · Failed {n['failed']} · Blocked {n['blocked']} · Not executed {n['not-executed']}</p><ul>{test_lines}</ul></article>''')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Enterprise QA | {esc(r['work_id'])}</title><style>
:root{{--bg:#f4f6fb;--card:#fff;--ink:#142338;--muted:#53647a;--line:#dde4ee}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);font:15px/1.5 system-ui,sans-serif;color:var(--ink)}}main{{max-width:1120px;margin:auto;padding:32px}}header{{background:#162b47;color:white;padding:28px;border-radius:16px}}header p{{margin:0;color:#d1dcf0;overflow-wrap:anywhere}}h1{{font-size:clamp(22px,4vw,34px);margin:8px 0}}h2{{font-size:21px;margin:24px 0 12px}}h3{{font-size:17px;margin:0}}h4{{margin:8px 0}}.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:16px 0}}.kpi,.stage,.panel{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px}}.num{{font-size:28px;font-weight:750}}.muted{{color:var(--muted);overflow-wrap:anywhere}}.bar{{display:flex;height:18px;border-radius:9px;overflow:hidden;background:#e0e7ef}}.legend{{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px}}.legend i{{display:inline-block;width:10px;height:10px;margin-right:5px;border-radius:50%}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,410px),1fr));gap:12px}}.stagetop{{display:flex;align-items:center;justify-content:space-between;gap:10px}}.badge{{color:#fff;border-radius:100px;padding:4px 9px;font-size:12px;font-weight:600;white-space:nowrap}}.next{{padding:8px 0;border-top:1px solid var(--line)}}ul{{padding-left:20px;overflow-wrap:anywhere}}footer{{margin:22px 0;color:var(--muted);font-size:13px}}@media print{{main{{padding:10px}}.stage{{break-inside:avoid}}}}
</style></head><body><main><header><p>ENTERPRISE QA · EVIDENCE-BASED WORKFLOW</p><h1>{esc(headline)}</h1><p>{esc(r['objective'])}</p><p>{esc(r['application_id'])} · {esc(r['environment'])} · {esc(r['revision'])} · {esc(r['work_id'])} · {esc(r['scope'])}</p></header>
<div class="kpis"><div class="kpi"><div class="muted">Selected stages</div><div class="num">{len(stages)}</div></div><div class="kpi"><div class="muted">Completed stages</div><div class="num">{counts['complete']}</div></div><div class="kpi"><div class="muted">Failed stages</div><div class="num">{counts['failed']}</div></div><div class="kpi"><div class="muted">Blocked / dependent</div><div class="num">{counts['blocked']+counts['blocked-dependency']+counts['not-executed']}</div></div></div>
<section class="panel"><h3>Workflow evidence disposition</h3><p class="muted">Stage counts, not requirements coverage or release readiness. A completed planning stage is not a test pass.</p><div class="bar" role="img" aria-label="{esc(', '.join(f'{k}: {v}' for k,v in counts.items()))}">{bars}</div><div class="legend">{legend}</div></section>
<h2>Native test outcomes</h2><div class="grid">{''.join(native_html) if native_html else '<div class="panel">No native test receipt available; no test result inferred.</div>'}</div>
<h2>Selected stage evidence</h2><div class="grid">{''.join(stage_cards)}</div>
<footer>Local record and digest checks only. No release recommendation, authorization, causal proof or formal compliance is implied. State SHA-256: {esc(summary['stateDigest'])}</footer></main></body></html>'''

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--state',required=True,type=Path);p.add_argument('--application-root',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    try:
        result=render(json.loads(a.state.read_text(encoding='utf-8')),a.application_root)
        with a.output.open('x',encoding='utf-8') as f:f.write(result)
        print('Wrote local status report. No source artifacts changed.');return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print('Report blocked: '+str(e));return 2
if __name__=='__main__':raise SystemExit(main())
