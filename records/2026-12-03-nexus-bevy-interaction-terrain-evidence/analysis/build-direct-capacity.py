from pathlib import Path
import subprocess,json,os,time,hashlib,datetime
base=Path('/tmp/nexus-bevy-interaction-terrain-2026-12-03');src=base/'upstream-capacity';target=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/upstream-playback-target');out=base/'preflight'/'direct-capacity-build';out.mkdir(parents=True,exist_ok=False)
argv=['cargo','build','--locked','--release','-p','nexus_examples_2d','--bin','all_examples2','-p','nexus_examples_3d','--bin','all_examples3'];env=os.environ.copy();env['CARGO_TARGET_DIR']=str(target);start=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
with (out/'build.log').open('w') as f:
 try: p=subprocess.run(argv,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=1800);rc=p.returncode;timed=False
 except subprocess.TimeoutExpired:rc=124;timed=True
arts=[]
for name in ('all_examples2','all_examples3'):
 p=target/'release'/name
 if p.exists():
  b=p.read_bytes();arts.append({'name':name,'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'terrain_marker':b'NEXUS_TERRAIN_OBSERVATION' in b,'witness_marker':b'NEXUS_TERRAIN_WITNESS' in b})
summary={'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),'source_clean':not subprocess.check_output(['git','status','--porcelain'],cwd=src,text=True).strip(),'lock_sha256':hashlib.sha256((src/'Cargo.lock').read_bytes()).hexdigest(),'cargo_target_dir':str(target),'argv':argv,'started_utc':start,'elapsed_s':round(time.monotonic()-t,3),'returncode':rc,'timed_out':timed,'artifacts':arts};(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');(out/'exit').write_text(str(rc)+'\n');print(json.dumps(summary,indent=2))
if rc:raise SystemExit(rc)

if len(arts)!=2 or not all(x['terrain_marker'] for x in arts):raise SystemExit('missing terrain binaries')
import shutil,sys
errors=[]
for scene,name in [('trimesh','all_examples3'),('polyline','all_examples2')]:
 frozen=out/name;shutil.copy2(target/'release'/name,frozen)
 for repeat in (1,2):
  argv=[sys.executable,str(base/'run-direct.py'),scene,str(repeat),str(frozen),'--source',str(src),'--expected-revision',summary['source_revision'],'--label',f'capacity-repeat-{repeat:02}']
  with (out/f'{scene}-repeat-{repeat}.log').open('w') as f:code=subprocess.run(argv,stdout=f,stderr=subprocess.STDOUT).returncode
  if code:errors.append((scene,repeat,code))
(out/'runs.json').write_text(json.dumps({'failed':errors},indent=2))
raise SystemExit(bool(errors))
