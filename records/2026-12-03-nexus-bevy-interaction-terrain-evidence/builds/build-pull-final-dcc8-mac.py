#!/usr/bin/env python3
import hashlib,json,os,shutil,subprocess,time
from pathlib import Path
root=Path('/tmp/nexus-bevy-interaction-terrain-2026-12-03')
src=root/'pull-final-capture'; target=Path('/tmp/nexus-bevy-joint-expansion-2026-12-03/nexus-target-def08f5')
out=root/'builds'; out.mkdir(exist_ok=True)
log=out/'pull-final-capture-dcc8-mac-build.log'; artifact=out/'artifacts/box-pile-pull-observe-mac'; artifact.parent.mkdir(exist_ok=True)
cmd=['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--example','box-pile']
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target)
start=time.monotonic(); t0=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
with log.open('wb') as f:
 p=subprocess.run(cmd,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT)
elapsed=time.monotonic()-start
bin=target/'release/examples/box-pile'
meta={'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),'source_tree':subprocess.check_output(['git','rev-parse','HEAD^{tree}'],cwd=src,text=True).strip(),'cargo_lock_sha256':hashlib.sha256((src/'Cargo.lock').read_bytes()).hexdigest(),'argv':cmd,'target_dir':str(target),'started_utc':t0,'elapsed_seconds':round(elapsed,3),'exit_code':p.returncode,'build_log':str(log),'build_log_bytes':log.stat().st_size,'build_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()}
if p.returncode==0:
 shutil.copy2(bin,artifact); data=artifact.read_bytes(); meta.update(artifact=str(artifact),artifact_bytes=len(data),artifact_sha256=hashlib.sha256(data).hexdigest(),pull_trace_marker=b'NEXUS_PULL_TRACE' in data and b'NEXUS_PULL_LIVE' in data)
summary=out/'pull-final-dcc8-mac-build.json'; summary.write_text(json.dumps(meta,indent=2)+'\n'); print(summary); print(json.dumps(meta,indent=2)); raise SystemExit(p.returncode)
