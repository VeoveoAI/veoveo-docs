import hashlib,json,os,shutil,subprocess,time
from pathlib import Path
src=Path('/tmp/nexus-bevy-mpm-2026-12-04/external-erosion'); work=Path('/tmp/nexus-bevy-mpm-2026-12-04/external-erosion-c46-git')
if work.exists(): raise SystemExit(f'refusing existing worktree {work}')
shutil.copytree(src,work)
out=Path('/tmp/nexus-bevy-mpm-2026-12-04/external-erosion-build'); out.mkdir()
target=Path('/tmp/nexus-bevy-joint-expansion-2026-12-03/nexus-target-def08f5')
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target)
manifest=(work/'Cargo.toml').read_text(); assert 'rev = "c46fd5552d9d043e8ccd5ff137205d33b06601ef"' in manifest
steps=[['cargo','generate-lockfile'],['cargo','build','--locked','--release']]
records=[]
for i,cmd in enumerate(steps):
 start=time.monotonic(); log=out/f'{i}-{cmd[1]}.log'
 with log.open('wb') as f: p=subprocess.run(cmd,cwd=work,env=env,stdout=f,stderr=subprocess.STDOUT)
 records.append({'command':cmd,'exit_code':p.returncode,'elapsed_s':round(time.monotonic()-start,3),'log':str(log),'log_bytes':log.stat().st_size,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()})
 if p.returncode: break
meta={'source_dir':str(src),'execution_dir':str(work),'main_sha256':hashlib.sha256((work/'src/main.rs').read_bytes()).hexdigest(),'manifest_sha256':hashlib.sha256((work/'Cargo.toml').read_bytes()).hexdigest(),'manifest_dependency':next(line.strip() for line in manifest.splitlines() if 'bevy_nexus3d' in line),'git_revision':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','target':str(target),'steps':records,'rustc':subprocess.run(['rustc','-Vv'],env=env,text=True,capture_output=True).stdout.strip()}
lock=work/'Cargo.lock'
if lock.exists(): meta['lock']={'path':str(lock),'bytes':lock.stat().st_size,'sha256':hashlib.sha256(lock.read_bytes()).hexdigest()}
bin=target/'release'/'external-nexus-erosion'
if bin.exists(): meta['binary']={'path':str(bin),'bytes':bin.stat().st_size,'sha256':hashlib.sha256(bin.read_bytes()).hexdigest()}
meta['status']='pass' if len(records)==2 and all(x['exit_code']==0 for x in records) and bin.exists() else 'fail'
(out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:v for k,v in meta.items() if k not in ('rustc',)},indent=2),flush=True)
raise SystemExit(0 if meta['status']=='pass' else 1)
