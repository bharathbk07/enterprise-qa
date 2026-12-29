#!/usr/bin/env python3
"""Check a scoped role handoff without executing the requested operation or granting authority."""
import argparse
import json
from pathlib import Path
from engineering_checks import instant

STATUSES = ('planned','in-progress','complete','failed','blocked','not-executed')
ACTIVITIES = ('plan','inspect','execute','analyze','modify','publish')
EVIDENCE = ('observed','user-reported','synthetic','assumed','missing')

def check_handoff(record, application_root=None):
    errors = []
    if not isinstance(record, dict):
        return ['Handoff must be an object.']
    def string(value):
        return isinstance(value, str) and bool(value.strip())
    for k in ('application_id','environment','revision','work_id','stage_id','role','objective','updated_at'):
        if not string(record.get(k)):
            errors.append(f'Missing {k}.')
    if record.get('schema_version') != '1.0':
        errors.append('Unsupported handoff version.')
    if not instant(record.get('updated_at')):
        errors.append('updated_at must be timezone-aware.')
    status, activity = record.get('status'), record.get('activity')
    if status not in STATUSES:
        errors.append('Invalid stage status.')
    if activity not in ACTIVITIES:
        errors.append('Invalid activity.')
    root = Path(application_root).resolve() if application_root else None
    def refs(key):
        rows = record.get(key)
        if not isinstance(rows,list):
            errors.append(f'{key} must be an array.'); return []
        seen = set()
        for row in rows:
            if not isinstance(row,dict) or not string(row.get('path')) or row.get('provenance') not in EVIDENCE:
                errors.append(f'Invalid {key} reference.'); continue
            label = row['path']
            if label in seen:
                errors.append(f'Duplicate {key} reference.')
            seen.add(label)
            path = Path(label)
            if path.is_absolute() or '..' in path.parts or '\\' in label:
                errors.append(f'{key} path must be portable and relative.'); continue
            if root is not None and row['provenance'] != 'missing':
                resolved = (root/path).resolve()
                if not resolved.is_relative_to(root) or not resolved.is_file() or resolved.stat().st_size == 0:
                    errors.append(f'{key} reference missing, empty or outside application root.')
        return rows
    refs('inputs')
    outputs = refs('outputs')
    blockers = record.get('blockers')
    if not isinstance(blockers,list) or any(not string(x) for x in blockers):
        errors.append('blockers must be a string array.')
    if status in ('blocked','not-executed','failed') and not blockers:
        errors.append('Unsuccessful stage needs a reason.')
    if status == 'complete':
        if blockers:
            errors.append('Complete stage cannot contain unresolved blockers.')
        acceptable = ('observed','synthetic') if activity in ('execute','modify','publish') else ('observed','synthetic','user-reported')
        if not any(isinstance(x,dict) and x.get('provenance') in acceptable for x in outputs):
            errors.append('Complete stage needs appropriate output evidence; assumptions alone cannot prove work occurred.')
    if activity in ('execute','modify','publish') and status in ('in-progress','complete','failed'):
        # A receipt describes authorization context; cannot impersonate the actual user's approval.
        scope = record.get('effect_scope')
        if scope not in ('local-read-only','local-fixture','approved-external-effect','approved-local-mutation'):
            errors.append('Active effect requires a classified scope.')
        if activity in ('modify','publish') and scope in ('local-read-only','local-fixture'):
            errors.append('Modification/publication cannot be recorded as read-only or fixture execution.')
        if scope in ('approved-external-effect','approved-local-mutation') and not string(record.get('authorization_reference')):
            errors.append('Approved effect must link the actual authorization.')
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--record',required=True);p.add_argument('--application-root')
    a=p.parse_args()
    try: errors=check_handoff(json.loads(Path(a.record).read_text()),a.application_root)
    except (OSError,ValueError,TypeError,OverflowError) as e: errors=[f'Cannot validate record: {e}']
    print(json.dumps({'valid':not errors,'errors':errors,'scope':'Local structure/path checks only; no execution, authority or evidence attestation.'},indent=2))
    return 2 if errors else 0

if __name__=='__main__':
    raise SystemExit(main())
