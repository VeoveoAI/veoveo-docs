from pathlib import Path
import subprocess, json, os, time, hashlib, datetime
base=Path('/tmp/nexus-bevy-interaction-terrain-2026-12-03')
src=base/'upstream-observe'
target=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/upstream-playback-target')
out=base/'preflight'/'direct-reference-build'
out.mkdir(parents=True,exist_ok=False)
argv=['cargo','build','--locked','--release','-p','nexus_examples_2d','--bin','all_examples2','-p','nexus_examples_3d','--bin','all_examples3']
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target)
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
with (out/'build.log').open('w') as f:
 try:
  p=subprocess.run(argv,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=1800)
  rc=p.returncode; timed=False
 except subprocess.TimeoutExpired:
  rc=124; timed=True
elapsed=round(time.monotonic()-t,3)
artifacts=[]
for name in ('all_examples2','all_examples3'):
 p=target/'release'/name
 if p.is_file(): artifacts.append({'name':name,'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
summary={'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),'source_clean':not subprocess.check_output(['git','status','--porcelain'],cwd=src,text=True).strip(),'cargo_target_dir':str(target),'argv':argv,'started_utc':start,'elapsed_s':elapsed,'returncode':rc,'timed_out':timed,'artifacts':artifacts}
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n'); (out/'exit').write_text(str(rc)+'\n')
print(json.dumps(summary,indent=2))
if rc: raise SystemExit(rc)
