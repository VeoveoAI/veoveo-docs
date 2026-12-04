"""Grade every completed run without rerunning GPU workloads. Separate capacity controls from stock."""
import argparse,datetime as dt,subprocess,sys,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('full');p.add_argument('witness');a=p.parse_args()
s=Path(__file__).resolve().parent;tables=[]
for backend,where in [('metal','product-runs'),('linux','linux-runs'),('webgpu','chrome-runs')]:
 for group,rev in [('full',a.full),('witness',a.witness),('deterministic',a.full)]:
  for name in ('trimesh','polyline'):
   if group=='deterministic' and name!='polyline':continue
   summary=s/where/rev[:7]/group/name/'summary.json'
   if backend=='webgpu' and group=='full':
    preferred=s/where/rev[:7]/'full-fingerprinted'/name/'summary.json'
    if preferred.exists():summary=preferred
   if backend=='webgpu' and group=='witness':
    alternate=s/where/rev[:7]/group/('witness-'+name)/'summary.json'
    if alternate.exists():summary=alternate
   if backend=='webgpu' and group=='deterministic':
    alternate=s/where/rev[:7]/group/'polyline-deterministic/summary.json'
    if alternate.exists():summary=alternate
   if not summary.exists():continue
   for basis in (('stock','capacity') if group=='full' else (group,)):
    if basis=='capacity' and not (s/'reference-runs'/name/'capacity-repeat-02/summary.json').exists():continue
    out=s/'scorecards'/f'{rev[:7]}-{backend}-{name}-{basis}.json'
    if not out.exists() or out.stat().st_mtime < max(summary.stat().st_mtime,(s/'compare-terrain.py').stat().st_mtime):
     res=subprocess.run([sys.executable,str(s/'compare-terrain.py'),name,backend,str(summary),'--basis',basis,'--out',str(out)],cwd=s,capture_output=True,text=True)
     if res.returncode and not out.exists(): print('grader error',backend,name,basis,res.stderr[-900:],flush=True);continue
    x=json.loads(out.read_text());tables.append({k:x[k] for k in ['platform','scene','basis','counts','early_coordinates','binary32_equal','early_max_outside_reference_m','pair_peak','readback_sizes','final_sphere_clearances_m','errors']})
(s/'scorecards').mkdir(exist_ok=True);(s/'scorecards'/'terrain-matrix.json').write_text(json.dumps(tables,indent=2)+'\n')
for r in tables:print(r['platform'],r['scene'],r['basis'],r['binary32_equal'],'/',r['early_coordinates'],r['early_max_outside_reference_m'],r['errors'][:4])
