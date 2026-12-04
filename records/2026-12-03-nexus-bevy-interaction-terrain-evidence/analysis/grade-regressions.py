from pathlib import Path
import json,subprocess,sys,hashlib
s=Path(__file__).resolve().parent
out=s/'regressions';box=json.loads((out/'stable/box-pile/summary.json').read_text());assert box['pass']
prev=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/chrome-final-16593/box-pile-deterministic/summary.json');older=json.loads(prev.read_text());pk=box['status']['interaction'];assert pk['pick_requests']==pk['pick_completions']==pk['pick_readback_bytes']==0 and pk['spring'] is None
assert older['ticks']==box['ticks'] and box['status']['submitted_tick']==600 and box['status']['complete']
checks=[];num=0
for cp,ref in zip(box['status']['checkpoints'],older['status']['checkpoints'],strict=True):
 assert cp['tick']==ref['tick'] and cp['active_bodies']==cp['active_colliders']==4001
 obs=cp['observation'];ro=ref['observation'];assert not obs['missing'] and obs['first_invalid_tick'] is None and len(obs['poses'])==len(ro['poses'])
 diffs=[]
 for p,q in zip(obs['poses'],ro['poses'],strict=True):
  diffs.extend(abs(x-y) for k in ('translation','rotation') for x,y in zip(p[k],q[k],strict=True))
 for bb,old_bounds in zip(obs['body_origin_bounds'],ro['body_origin_bounds'],strict=True):
  diffs.extend(abs(x-y) for x,y in zip(bb,old_bounds,strict=True))
 phys_fields=('collision_pairs','peak_collision_pairs','readback_bytes')
 numerics={k:[ro.get(k),obs.get(k)] for k in phys_fields}
 num+=len(diffs);checks.append({'tick':cp['tick'],'fields':len(diffs),'max_scalar_delta':max(diffs),'matching_counters':all(a==b for a,b in numerics.values()),'counters':numerics})
obj=dict(control=str(prev),control_sha256=hashlib.sha256(prev.read_bytes()).hexdigest(),checks=checks,compared=num,idle_interaction=pk,exact=all(not row['max_scalar_delta'] and row['matching_counters'] for row in checks),source=str(out/'stable/box-pile/summary.json'))
(out/'box-pile-score.json').write_text(json.dumps(obj,indent=2)+'\n')
base=Path('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-02-nexus-bevy-gallery-evidence');ref=sorted((base/'upstream-runs/dynamic-insertion').glob('repeat-0[12]/combined.log'));assert len(ref)==2
dyn=out/'stable/dynamic-insertion/summary.json'
proc=subprocess.run([sys.executable,str(base/'analysis/compare.py'),'--scene','dynamic-insertion','--upstream',*map(str,ref),'--port',str(dyn),'--platform','chrome'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
(out/'dynamic-score.log').write_bytes(proc.stdout);print(obj['exact'],num,checks,'dynamic',proc.returncode);raise SystemExit(proc.returncode or int(not obj['exact']))
