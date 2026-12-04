"""Run one frozen upstream 3D viewer process and retain its post-step observations."""
from pathlib import Path
import argparse,datetime,hashlib,json,math,struct,subprocess,time

s=Path(__file__).resolve().parent
who=argparse.ArgumentParser(description=__doc__);who.add_argument('scene',choices=['pendulum','prismatic']);who.add_argument('repeat',type=int,choices=[1,2]);who.add_argument('binary',type=Path);a=who.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest(); exe=a.binary.resolve();raw=exe.read_bytes();assert b'NEXUS_JOINT_EXPANSION' in raw,exe
src=s/'upstream-observe';rev=subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip();assert rev=='deed9598f818a9c28e46a023003bb47603dfe0e3'
out=s/'reference-runs'/a.scene/f'repeat-{a.repeat:02}-corrected-topology';out.mkdir(parents=True,exist_ok=False);png=out/'capture.png'; title={'pendulum':'Multibody (Pendulum)','prismatic':'Joints (Prismatic)'}[a.scene];cli={'pendulum':'multibodyPendulum','prismatic':'jointsPrismatic'}[a.scene];args=[str(exe),'--example',cli,'--headless','--run','--snapshot','602',str(png)]
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat();start=now();mono=time.monotonic();err=[]
with (out/'stdout.log').open('wb') as so,(out/'stderr.log').open('wb') as se:
 try:p=subprocess.run(args,cwd=src,stdout=so,stderr=se,timeout=1800);rc=p.returncode
 except subprocess.TimeoutExpired:rc=None;err+=['timeout']
elapsed=time.monotonic()-mono;finished=now();so=(out/'stdout.log').read_bytes();se=(out/'stderr.log').read_bytes();rs=[json.loads(l.split(b' ',1)[1]) for l in so.splitlines() if l.startswith(b'NEXUS_JOINT_EXPANSION ')];ticks=[1,2,3,15,30,60,120,240,300,600];pend=a.scene=='pendulum'
if rc!=0:err.append('process exit')
if [r['tick'] for r in rs]!=ticks:err.append('tick sequence')
for r in rs:
 if (r['bodies'],r['colliders'],r['impulse_joints'],r['gpu_impulse_joints'],r['multibodies'],r['multibody_joints'],r['multibody_dofs'],r['gpu_multibody_dof_slots'])!=((21,21,0,0,1,20,26,20) if pend else (132000,132000,120000,120000,0,0,0,0)):err.append('topology at '+str(r['tick']))
 if not 0<=r['broad_pairs_gpu']<=r['pair_capacity']:err.append('pair count/capacity at '+str(r['tick']))
 if len(r['subjects'])!=(21 if pend else 22) or len({p['slot'] for p in r['subjects']})!=len(r['subjects']):err.append('subject mapping')
 if not all(math.isfinite(x) for p in r['subjects'] for x in (*p['translation'],*p['rotation'])):err.append('nonfinite pose')
b=png.read_bytes() if png.exists() else b'';fmt=b.startswith(b'\x89PNG\r\n\x1a\n');
if not fmt:err.append('missing PNG')
result=dict(scene=a.scene,repeat=a.repeat,upstream='c94e14bd1a8a20408a1fb159364b57a5347c0198',instrumentation=rev,lock_sha256=sha((src/'Cargo.lock').read_bytes()),binary=dict(file=exe.name,bytes=len(raw),sha256=sha(raw)),argv=args,started_utc=start,finished_utc=finished,elapsed_s=elapsed,returncode=rc,stdout=dict(bytes=len(so),sha256=sha(so)),stderr=dict(bytes=len(se),sha256=sha(se)),screenshot=dict(bytes=len(b),sha256=sha(b),dimensions=struct.unpack('>II',b[16:24]) if fmt else None),records=rs,validation_errors=err);(out/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(a.scene,a.repeat,'exit',rc,'seconds',round(elapsed,3),'peak sampled pairs',max((r['broad_pairs_gpu'] for r in rs),default=None),'last capacity',rs[-1]['pair_capacity'] if rs else None,err,flush=True);raise SystemExit(bool(err))
