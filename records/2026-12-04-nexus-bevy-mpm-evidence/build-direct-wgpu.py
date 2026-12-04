import hashlib,json,os,subprocess,time
from pathlib import Path
src=Path('/tmp/nexus-bevy-mpm-2026-12-04/upstream-523fe')
out=Path('/tmp/nexus-bevy-mpm-2026-12-04/direct-wgpu-build'); out.mkdir(parents=True,exist_ok=True)
target=Path('/tmp/nexus-bevy-baselines-2026-12-02/upstream-target-mpm')
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target)
cmd=['cargo','build','--locked','--release','-p','nexus_examples_2d','-p','nexus_examples_3d','--bins']
meta={'source':str(src),'base_revision':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip(),'working_tree':subprocess.check_output(['git','-C',str(src),'status','--short'],text=True).splitlines(),'target':str(target),'command':cmd,'start_epoch':time.time()}
with (out/'build.log').open('w') as log: p=subprocess.run(cmd,cwd=src,env=env,stdout=log,stderr=subprocess.STDOUT)
meta['exit_code']=p.returncode; meta['end_epoch']=time.time()
if p.returncode==0:
 meta['binaries']=[]
 for name in ('all_examples2','all_examples3'):
  f=target/'release'/name
  if f.exists():
   b=f.read_bytes(); meta['binaries'].append({'path':str(f),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
raise SystemExit(p.returncode)
