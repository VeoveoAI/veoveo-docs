import hashlib,json,os,subprocess,time
from pathlib import Path
src=Path('/tmp/nexus-bevy-mpm-2026-12-04/source-c46')
out=Path('/tmp/nexus-bevy-mpm-2026-12-04/native-c46-build')
out.mkdir(parents=True,exist_ok=True)
target=Path('/tmp/nexus-bevy-mpm-2026-12-04/target-native-c46')
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target)
cmd=['cargo','build','--locked','--release','-p','bevy_nexus2d','-p','bevy_nexus3d','--features','gallery','--examples']
meta={'source':str(src),'revision':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip(),'target':str(target),'command':cmd,'start_epoch':time.time()}
with (out/'build.log').open('w') as log:
    p=subprocess.run(cmd,cwd=src,env=env,stdout=log,stderr=subprocess.STDOUT)
meta['exit_code']=p.returncode; meta['end_epoch']=time.time()
if p.returncode==0:
    files=[]
    for f in sorted((target/'release/examples').glob('*')):
        if f.is_file() and os.access(f,os.X_OK):
            b=f.read_bytes(); files.append({'path':str(f),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    meta['executables']=files
(out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
raise SystemExit(p.returncode)
