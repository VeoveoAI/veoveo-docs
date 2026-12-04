"""Summarize hardware observations and numerical differences across repeated upstream processes."""
from pathlib import Path
import hashlib,json,math,runpy,struct
s=Path(__file__).resolve().parent;geo=runpy.run_path(str(s/'terrain-surface.py'));result={}
for scene in ('trimesh','polyline'):
    d=s/'reference-runs'/scene;z={}
    for label,names in [('stock',[('repeat-01-expanded-verified' if scene=='trimesh' else 'repeat-01'),'repeat-02']),('capacity',['capacity-repeat-01','capacity-repeat-02']),('witness',['witness-enabled','witness-disabled'])]:
        if not all((d/name/'summary.json').exists() for name in names):continue
        rs=[json.loads((d/name/'summary.json').read_text()) for name in names];assert all(not r['validation_errors'] and r['returncode']==0 for r in rs);gm=rs[0]['geometry'];assert gm==rs[1]['geometry'];faces=geo['prepare'](gm); rows=[]
        for r in rs:
            rows.append(dict(source=r['source'],elapsed_s=r['elapsed_s'],capture_bytes=r['screenshot']['bytes'],capture_sha256=r['screenshot']['sha256'],binary=r['binary'],points=[dict(tick=p['tick'],pairs=p['pairs'],capacity=p['pair_capacity'],terrain_contacts=p['ground_contact_bodies'],touching_subjects=[x['name'] for x in p['subjects'] if x['ground_contact']],read_bytes=p['pose_bytes']+p['manifold_bytes']+4,spheres={x['name']:geo['surface_sample'](x['translation'],faces,True) for x in p['subjects'] if x['name']=='terrain-ball' or x['name'].startswith('terrain-probe-')}) for p in r['observations']]))
        comparisons=[]
        for a,b in zip(rs[0]['observations'],rs[1]['observations'],strict=True):
            diffs=[abs(v-w) for x,y in zip(a['subjects'],b['subjects'],strict=True) for v,w in zip(x['translation'],y['translation'],strict=True)];comparisons.append([a['tick'],max(diffs)])
        z[label]=dict(sources=[str((d/n/'summary.json').relative_to(s)) for n in names],terrain_entries=len(gm['vertices']),terrain_positions=len(set(map(tuple,gm['vertices']))),terrain_primitives=len(gm['indices']),geometry_sha256=hashlib.sha256(json.dumps(gm,separators=(',',':')).encode()).hexdigest(),runs=rows,largest_named_coordinate_delta_m=comparisons)
    result[scene]=z
(s/'reference-analysis.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print({scene:list(v) for scene,v in result.items()})
