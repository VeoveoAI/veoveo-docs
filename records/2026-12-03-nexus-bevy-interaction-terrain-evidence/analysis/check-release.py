from pathlib import Path
import argparse,json,sys,subprocess
s=Path(__file__).resolve().parent;m=json.loads((s/'latest-freeze.json').read_text());full=m['full'][:7];w=m['witness'][:7]
run=lambda f:json.loads((s/f).read_text())
p=argparse.ArgumentParser();p.add_argument('--stage-only',action='store_true');a=p.parse_args()
mat=run('scorecards/terrain-matrix.json');assert len(mat)==21, len(mat)
for row in mat:
 if row['scene']=='polyline' and row['basis'] in ['stock','capacity']:
  assert all(' early ' in err for err in row['errors']),row # keep the measured predeclared failure as part of the release
 else:assert not row['errors'],row
for name in ['metal-grab-first','metal-grab-second','linux-grab','webgpu-grab']:
 r=run('scorecards/'+name+'.json');assert not r['errors'] and r['pick_readback_bytes']==48 and r['free_motion_distance_m']>.005
assert not run(f'builds/{full}-full-metal-checks/summary.json')['failures']
for key in [f'builds/{full}-full-metal-web/summary.json',f'builds/{w}-witness-metal-web/summary.json']:
 assert not run(key)['failures']
assert all(r['exit']==0 for r in run(f'builds/chrome-{full}-stage/summary.json'))
asp=run(f'deployment/{full}/staging.json');assert len(asp['files'])==43 and len(asp['routes'])==14
pp=run(f'chrome-runs/{full}/production-pull/production/summary.json');assert pp['pass'] and {'pick-hit','pick-miss','released'}.issubset({v['label'] for v in pp['milestones']})
if not a.stage_only:
 assert len(run(f'deployment/{full}/stable-promotion.json')['files'])==43
 assert run('regressions/box-pile-score.json')['exact']
 assert run('regressions/controls/summary.json')['passed']
 assert run('regressions/stable/dynamic-insertion/summary.json')['pass'] and run('regressions/stable/box-pile/summary.json')['pass']
 assert run('publication.json')['qualified_source']==m['full']
print('verified',len(mat),'numerical scorecards and four grab replays, published checks',not a.stage_only)
