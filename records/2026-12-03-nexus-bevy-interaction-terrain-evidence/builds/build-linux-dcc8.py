from pathlib import Path
import subprocess as sp,time,json,gzip,hashlib,os
s=Path(__file__).resolve().parent;identity=json.loads((s/'pull-linux-dcc8.identity.json').read_text());bundle=s/'pull-linux-dcc8.tar.gz';raw=bundle.read_bytes();assert hashlib.sha256(raw).hexdigest()==identity['sha256'];tar=gzip.decompress(raw);assert hashlib.sha256(tar).hexdigest()==identity['git_archive_sha256'] and sp.check_output(['git','get-tar-commit-id'],input=tar).decode().strip()==identity['rev']
src=s.parent/'source/pull-dcc8';src.mkdir(parents=True,exist_ok=True);sp.run(['tar','-xf','-','-C',str(src)],input=tar,check=True)
for d in ('crates/bevy_nexus3d','crates/bevy_nexus_shared','src_rbd'):
 for f in (src/d).rglob('*'):
  if f.is_file() and f.suffix in ('.rs','.wgsl','.toml'):f.touch()
target=Path.home()/'VeoveoAI-reference/target';env=dict(os.environ,CARGO_TARGET_DIR=str(target),PATH=str(Path.home()/'.cargo/bin')+os.pathsep+os.environ['PATH'])
argv=['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--example','box-pile'];t=time.monotonic()
with (s/'pull-linux-dcc8-build.log').open('wb') as f:r=sp.run(argv,cwd=src,env=env,stdout=f,stderr=sp.STDOUT)
summary={'rev':identity['rev'],'rc':r.returncode,'elapsed_s':time.monotonic()-t,'argv':argv,'src':str(src)}
if r.returncode==0:
 import shutil
 exe=s/'box-pile-dcc8-linux';shutil.copy2(target/'release/examples/box-pile',exe);b=exe.read_bytes();summary['markers']={m.decode():m in b for m in (b'NEXUS_PULL_LIVE',b'NEXUS_PULL_TRACE')};assert all(summary['markers'].values());summary['artifact']={'file':str(exe),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
(s/'pull-linux-dcc8-build.json').write_text(json.dumps(summary,indent=2)+'\n');raise SystemExit(r.returncode)
