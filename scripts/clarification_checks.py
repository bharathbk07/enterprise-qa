#!/usr/bin/env python3
"""Classify candidate questions after discovery, without granting execution permission."""
import argparse
import json

# Assessment labels are supplied by the caller after inspecting actual context.
KINDS = ('known','discoverable','reversible','nonessential','blocked','approval')
def assess(candidates):
    if not isinstance(candidates,list):
        raise ValueError('Candidates must be an array.')
    decisions=[];seen=set();deferred=[];ready=[]
    for item in candidates:
        if not isinstance(item,dict):
            raise ValueError('Candidate must be an object.')
        key,kind=item.get('decision_id'),item.get('kind')
        if not isinstance(key,str) or not key.strip() or kind not in KINDS:
            raise ValueError('Candidate needs stable decision_id and supported kind.')
        if key in seen:
            raise ValueError('Deduplicate by decision ID before assessment.')
        seen.add(key)
        if kind=='known': action='reuse'
        elif kind=='discoverable':action='inspect'
        elif kind=='reversible':action='assume-and-label'
        elif kind=='nonessential':action='report-unresolved'
        elif kind in ('blocked','approval'):
            if item.get('discovery_complete') is not True:
                action='inspect'
            elif item.get('independent_work_remaining') is True:
                action='continue-independent-work';deferred.append(key)
            elif not isinstance(item.get('question'),str) or not item['question'].strip():
                raise ValueError('Actually blocked candidate requires a concrete question.')
            else:
                action='consolidate-for-coordinator';ready.append({'decision_id':key,'kind':kind,'question':item['question']})
        decisions.append({'decision_id':key,'action':action})
    return {'decisions':decisions,'question_candidates':ready,'deferred':deferred,'scope':'Question triage only. Classifications require actual evidence; no permission or execution grant.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--record',required=True);a=p.parse_args()
    try:
        with open(a.record,encoding='utf-8') as f: data=json.load(f)
        result=assess(data)
    except (OSError,ValueError,TypeError) as e:
        print(json.dumps({'error':str(e)}));return 2
    print(json.dumps(result,indent=2));return 0
if __name__=='__main__':
    raise SystemExit(main())
