#!/usr/bin/env python3
from pathlib import Path
import datetime,hashlib,json,os,subprocess,time,tarfile
ROOT=Path('/tmp/nexus-bevy-mpm-2026-12-04'); REMOTE=ROOT/'remote-c46'; SRC=ROOT/'source-c46'; OUT=ROOT/'builds-c46'; OUT.mkdir(parents=True,exist_ok=True)
identity=json.loads((REMOTE/'source-c46.identity.json').read_text()); archive=REMOTE/'source-c46.tar.gz'
def sha(b): return hashlib.sha256(b).hexdigest()
assert archive.stat().st_size==identity['bytes'] and sha(archive.read_bytes())==identity['sha256']
marker=SRC/'.source-revision'
if not marker.exists():
 assert not any(SRC.iterdir()), 'refusing non-empty source path without revision marker'
 with tarfile.open(archive,'r:gz') as tf: tf.extractall(SRC,filter='data')
 marker.write_text(identity['source_revision']+'\n')
assert marker.read_text().strip()==identity['source_revision']
env=os.environ.copy(); env['PATH']=str(Path.home()/'.cargo/bin')+os.pathsep+env.get('PATH',''); target=Path.home()/'VeoveoAI-reference'/'target'; env['CARGO_TARGET_DIR']=str(target)
assert (SRC/'crates/bevy_nexus2d/Cargo.toml').exists() and (SRC/'crates/bevy_nexus3d/Cargo.toml').exists()
files=[]
for p in SRC.rglob('*'):
 if p.is_file() and p.suffix in ('.rs','.wgsl','.toml'):
  files.append({'path':str(p.relative_to(SRC)),'sha256':sha(p.read_bytes())}); p.touch()
(OUT/'source-files.json').write_text(json.dumps({'source_revision':identity['source_revision'],'archive_sha256':identity['sha256'],'files':files},indent=2)+'\n')
cmd=['cargo','build','--locked','--release','-p','bevy_nexus2d','-p','bevy_nexus3d','--features','gallery','--examples']
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
with (OUT/'cargo-build.log').open('wb') as log: p=subprocess.run(cmd,cwd=SRC,env=env,stdout=log,stderr=subprocess.STDOUT)
artifacts={}
for ex in sorted((SRC/'crates/bevy_nexus2d/examples').rglob('*.rs'))+sorted((SRC/'crates/bevy_nexus3d/examples').rglob('*.rs')):
 name=ex.stem
 path=target/'release'/'examples'/name
 if path.exists(): artifacts[name]={'path':str(path),'bytes':path.stat().st_size,'sha256':sha(path.read_bytes())}
summary={'source_revision':identity['source_revision'],'archive_sha256':identity['sha256'],'source_file_manifest':str(OUT/'source-files.json'),'cargo_target_dir':str(target),'command':cmd,'started_utc':start,'elapsed_s':round(time.monotonic()-t,3),'exit_code':p.returncode,'log':str(OUT/'cargo-build.log'),'log_bytes':(OUT/'cargo-build.log').stat().st_size,'log_sha256':sha((OUT/'cargo-build.log').read_bytes()),'rustc':subprocess.run(['rustc','--version'],env=env,text=True,capture_output=True).stdout.strip(),'cargo':subprocess.run(['cargo','--version'],env=env,text=True,capture_output=True).stdout.strip(),'gpu':subprocess.run(['nvidia-smi','--query-gpu=name,uuid,driver_version','--format=csv,noheader'],env=env,text=True,capture_output=True).stdout.strip(),'artifacts':artifacts}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({'source_revision':summary['source_revision'],'elapsed_s':summary['elapsed_s'],'exit_code':summary['exit_code'],'gpu':summary['gpu'],'artifact_count':len(artifacts),'missing':'See build log for absent example artifacts'},indent=2),flush=True)
raise SystemExit(p.returncode)
