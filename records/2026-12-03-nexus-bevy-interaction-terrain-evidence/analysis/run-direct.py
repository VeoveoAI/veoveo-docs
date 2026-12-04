"""Run the exact standalone Nexus viewer and retain authoritative GPU observations."""
import argparse, datetime, hashlib, json, math, os, struct, subprocess, time
from pathlib import Path
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('scene',choices=['trimesh','polyline']);p.add_argument('repeat',type=int);p.add_argument('binary',type=Path);p.add_argument('--source',type=Path,default=root/'upstream-observe');p.add_argument('--label');p.add_argument('--deterministic',action='store_true');p.add_argument('--witness',choices=['enabled','disabled']);p.add_argument('--expected-revision',default='5d01c3f45c521f9148f3df63e8c6f93c7f4ca7b4');a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
identity=lambda b:dict(bytes=len(b),sha256=sha(b))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
src=a.source.resolve();rev=subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip();assert rev==a.expected_revision
exe=a.binary.resolve();raw=exe.read_bytes();assert b'NEXUS_TERRAIN_OBSERVATION' in raw and b'NEXUS_TERRAIN_GEOMETRY' in raw,exe
out=root/'reference-runs'/a.scene/(a.label or f'repeat-{a.repeat:02}');out.mkdir(parents=True,exist_ok=False);png=out/'capture.png'
argv=[str(exe),'--example',a.scene,'--headless','--run','--snapshot','602',str(png)]
if a.deterministic:argv.append('--deterministic')
env=dict(os.environ);env.pop("NEXUS_WITNESS_NO_TERRAIN_CONTACT",None)
if a.witness=="disabled":env["NEXUS_WITNESS_NO_TERRAIN_CONTACT"]="1"
start=now();t=time.monotonic();errors=[]
with (out/'stdout.log').open('wb') as so,(out/'stderr.log').open('wb') as se:
    try:rc=subprocess.run(argv,cwd=src,stdout=so,stderr=se,timeout=1800,env=env).returncode
    except subprocess.TimeoutExpired:rc=None;errors.append('timeout')
elapsed=time.monotonic()-t;so=(out/'stdout.log').read_bytes();se=(out/'stderr.log').read_bytes()
observations=[json.loads(l.split(b' ',1)[1]) for l in so.splitlines() if l.startswith(b'NEXUS_TERRAIN_OBSERVATION ')]
geom=[json.loads(l.split(b' ',1)[1]) for l in so.splitlines() if l.startswith(b'NEXUS_TERRAIN_GEOMETRY ')]
if rc!=0:errors.append('process exit')
if [r['tick'] for r in observations]!=[1,2,3,15,30,60,120,240,300,600]:errors.append('missing checkpoints')
d=3 if a.scene=='trimesh' else 2
expected_subjects=2 if a.witness else 4;body_count=3 if a.witness else {2:30_001,3:14_201}[d];nverts,nindices={2:(40,39),3:(2400,800)}[d]
if len(geom)!=1 or len(geom[0]['vertices'])!=nverts or len({tuple(x) for x in geom[0]['vertices']})!={2:40,3:441}[d] or len(geom[0]['indices'])!=nindices:errors.append('terrain geometry')
for r in observations:
    if r['bodies']!=body_count or r['colliders']!=body_count or r['ground_position']!=[0.]*d:errors.append(f"topology at {r['tick']}")
    if len(r['subjects'])!=expected_subjects or len({p['slot'] for p in r['subjects']})!=expected_subjects:errors.append('named mapping')
    if not all(math.isfinite(x) for p in r['subjects'] for x in p['translation']):errors.append('invalid pose')
has_contact=any(r['ground_contact_bodies']>0 for r in observations)
if observations and has_contact!=(a.witness!='disabled'):errors.append('unexpected terrain contact')
if a.witness=='enabled' and observations:
    contacted={p['name'] for r in observations for p in r['subjects'] if p['ground_contact']}
    if len(contacted)!=2:errors.append('both isolated spheres must contact ground')
if a.witness=='disabled' and observations and max(p['translation'][1] for p in observations[-1]['subjects'])>-100:errors.append('negative control bodies should fall through')

b=png.read_bytes() if png.exists() else b'';ok=b.startswith(b'\x89PNG\r\n\x1a\n')
if not ok:errors.append('missing PNG')
result=dict(scene=a.scene,deterministic=a.deterministic,witness=a.witness,repeat=a.repeat,upstream='c94e14bd1a8a20408a1fb159364b57a5347c0198',source=rev,lock=identity((src/'Cargo.lock').read_bytes()),binary=dict(file=exe.name,**identity(raw)),argv=argv,started_utc=start,finished_utc=now(),elapsed_s=elapsed,returncode=rc,stdout=identity(so),stderr=identity(se),screenshot=dict(**identity(b),dimensions=struct.unpack('>II',b[16:24]) if ok else None),observations=observations,geometry=geom[0] if len(geom)==1 else None,validation_errors=errors)
(out/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(a.scene,a.repeat,rc,round(elapsed,3),[(r['tick'],r['ground_contact_bodies'],r['pairs'],r['pair_capacity']) for r in observations],errors,flush=True)
raise SystemExit(bool(errors))
