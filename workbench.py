"""Read-only project planner. No network, installation or upstream execution."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
ROLES = {'face':'capture', 'nobody':'interaction', 'cutaway':'model', 'anatomy':'explain',
         'sketch':'present', 'scenes':'world', 'icon':'present', 'room':'capture'}
PROFILES = {
    'character': ['face', 'nobody'],
    'object': ['cutaway', 'anatomy'],
    'presentation': ['sketch', 'icon'],
    'environment': ['room', 'scenes'],
}
GATES = {
    'face': ['consent and provider-transfer approval', 'likeness in front/side view', 'expression playback', 'editable export and deletion'],
    'nobody': ['WebGPU availability', 'interaction and responsive layout', 'frame time and memory', 'network verification'],
    'cutaway': ['non-weapon reference rights', 'silhouette and proportion review', 'distinct inert parts', 'human-approved still before motion'],
    'anatomy': ['benign diagram accuracy', 'keyboard navigation', 'reduced-motion fallback', 'explanatory labels'],
    'sketch': ['existing licensed 3D model', 'material and framing', 'stage stills', 'video or alpha proof'],
    'scenes': ['reference image rights', 'camera and depth proxy', 'frame time', 'bundle/API provenance'],
    'icon': ['API budget and approved input', 'still approval', 'loop seam and alpha', 'delivery format and rights'],
    'room': ['authorized empty space', 'known scale/reference', 'reprojection and measured/estimated/guessed separation', 'Blender reopen'],
}
LIMITED_LOCAL = {'face', 'room', 'icon'}

class ReviewError(ValueError): pass

def need(ok, msg):
    if not ok: raise ReviewError(msg)

def validsha(v): return isinstance(v, str) and re.fullmatch('[0-9a-f]{40}', v) is not None

def valid_path(v):
    return isinstance(v, str) and bool(v) and all(re.fullmatch(r'[A-Za-z0-9_.-]+', p) and p not in ('.','..') for p in v.split('/'))

def validate(d):
    need(isinstance(d,dict) and d.get('schema') == 1,'unsupported schema')
    try: t=datetime.fromisoformat(d.get('checked_at_utc',''))
    except (TypeError,ValueError) as exc: raise ReviewError('invalid date') from exc
    need(t.utcoffset() is not None and t.utcoffset().total_seconds()==0, 'expected dated UTC snapshot')
    rows=d.get('items')
    need(isinstance(rows,list) and len(rows)==8,'expected eight sources')
    seen, repos = set(),set()
    for row in rows:
        need(isinstance(row,dict),'invalid row')
        for k in ('id','repo','url','branch','commit','readme','license','stage','summary_en','summary_ja','requirements','caveat_en','caveat_ja'):
            need(isinstance(row.get(k),str) and row[k].strip() and not any(ord(c)<32 for c in row[k]), 'invalid '+k)
        id=row['id']
        need(id in ROLES and row['stage']==ROLES[id] and id not in seen,'wrong/duplicate role')
        repo=row['repo']
        need(re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo) and valid_path(repo) and repo.lower() not in repos,'invalid/duplicate repo')
        need(row['url']=='https://github.com/'+repo,'untrusted URL')
        need(validsha(row['commit']) and valid_path(row['readme']),'invalid provenance')
        need(row.get('verification')=='metadata-and-readme-only' and type(row.get('archived')) is bool,'invalid verification state')
        rel=row.get('latest_stable_release')
        if rel is not None:
            need(isinstance(rel,dict),'invalid release')
            tag=rel.get('tag_name')
            need(isinstance(tag,str) and re.fullmatch(r'[A-Za-z0-9_.-]+',tag),'invalid release tag')
            need(validsha(rel.get('commit')) and rel.get('html_url')==row['url']+'/releases/tag/'+tag,'invalid release provenance')
        repos.add(repo.lower()); seen.add(id)
    return d

def load(): return validate(json.loads((ROOT/'sources.lock.json').read_text(encoding='utf-8')))

def plan(data, profile, local_only=False):
    need(profile in PROFILES, 'unknown profile')
    index={r['id']:r for r in data['items']}
    candidates=[]
    for id in PROFILES[profile]:
        row=index[id]
        # A candidate is not proof of compatibility or sequential handoff.
        status='blocked-pending-local-only-proof' if local_only and id in LIMITED_LOCAL else 'review-required'
        if row['archived']: status='archived-review-required'
        candidates.append({
            'id':id,'role':row['stage'],'source':row['url']+'/blob/'+row['commit']+'/'+row['readme'],
            'status':status,'scope':row['summary_en'],'review':row['caveat_en'],'gates':GATES[id],
        })
    return {'profile':profile,'local_only':local_only,'mode':'planning-only',
            'candidates':candidates,'handoff':'Not validated. Exchange only explicit licensed artifacts after a human review.',
            'warning':'No upstream tools executed or installed. A plan is not runtime, quality, privacy or compatibility proof.'}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('validate'); sub.add_parser('sources')
    o=sub.add_parser('plan'); o.add_argument('--profile',choices=sorted(PROFILES),required=True)
    o.add_argument('--local-only',action='store_true')
    a=p.parse_args(argv)
    try:
        d=load()
        if a.cmd=='validate': print('PASS: eight source metadata records; no runtime verification.')
        else: print(json.dumps(d if a.cmd=='sources' else plan(d,a.profile,a.local_only),ensure_ascii=False,indent=2))
        return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        p.exit(2,f'Error: {e}\n')

if __name__=='__main__': raise SystemExit(main())
