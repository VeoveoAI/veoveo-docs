"""Known-answer fixtures exercise the comparisons independently of any port run."""
import json,subprocess,tempfile,sys
from pathlib import Path
s=Path(__file__).resolve().parent;out=[]
with tempfile.TemporaryDirectory() as td:
    t=Path(td)
    for scene in ('trimesh','polyline'):
        direct=s/'reference-runs'/scene/('repeat-01-expanded-verified' if scene=='trimesh' else 'repeat-01')/'summary.json'
        ref=json.loads(direct.read_text());dim=3 if scene=='trimesh' else 2
        rows=[]
        for r in ref['observations']:
            poses=[{'entity':str(i+4),'name':p['name'],'translation':p['translation'],('rotation' if dim==3 else 'angle'):p['rotation']} for i,p in enumerate(r['subjects'])]
            rows.append(dict(tick=r['tick'],active_bodies=r['bodies'],active_colliders=r['colliders'],impulse_joints=0,particles=0,observation=dict(poses=poses,tick=r['tick'],missing=[],peak_pairs=r['pairs'],readback_bytes=156,first_invalid_tick=None)))
        app=dict(complete=True,error=None,shared_device=True,submitted_tick=600,diagnostics=dict(device=dict(wgpu_backend='Metal'),physics=dict(configured_pair_capacity=200000)),checkpoints=rows,mapped_readback_bytes=0)
        for mode in ('direct_replayed_as_fixture','early_position_shift','body_through_terrain'):
            j=json.loads(json.dumps(app))
            if mode=='early_position_shift':j['checkpoints'][0]['observation']['poses'][0]['translation'][0]+=.125
            if mode=='body_through_terrain':
                next(p for p in j['checkpoints'][-1]['observation']['poses'] if p['name']=='terrain-ball')['translation'][1]-=100
            input=t/'fixture.json';input.write_text(json.dumps(j));f=t/'result.json'
            run=subprocess.run([sys.executable,str(s/'compare-terrain.py'),scene,'metal',str(input),'--out',str(f)],capture_output=True,text=True)
            r=json.loads(f.read_text());assert run.returncode==(0 if mode=='direct_replayed_as_fixture' else 1),(mode,run.stdout,run.stderr)
            out.append(dict(scene=scene,synthetic=mode,expected_exit=run.returncode,errors=r['errors'],max_early_diff=r['early_max_outside_reference_m']))
(s/'grader-controls.json').write_text(json.dumps(out,indent=2)+'\n')
