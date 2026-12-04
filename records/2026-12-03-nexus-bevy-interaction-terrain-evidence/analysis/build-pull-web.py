import argparse,datetime,hashlib,json,os,shutil,subprocess,time
from pathlib import Path
s=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--retry',default='');p.add_argument('--source',default='pull-web-observe');a=p.parse_args()
src=s/a.source;rev=subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip();assert not subprocess.check_output(['git','status','--porcelain'],cwd=src)
label=rev[:7]+a.retry;dest=s/'builds'/('pull-web-'+label);dest.mkdir(parents=True,exist_ok=False);page=s/('pull-web-'+label)/'box-pile';page.mkdir(parents=True,exist_ok=False)
target=Path('/tmp/nexus-bevy-joint-expansion-2026-12-03/nexus-target-def08f5');env=dict(os.environ,CARGO_TARGET_DIR=str(target))
steps=[('wasm',['cargo','build','--release','--locked','--target','wasm32-unknown-unknown','-p','bevy_nexus3d','--features','gallery','--example','box-pile']),('bindings',['wasm-bindgen','--target','web','--no-typescript','--out-name','nexus_gallery','--out-dir',str(page),str(target/'wasm32-unknown-unknown/release/examples/box-pile.wasm')])]
result=dict(rev=rev,steps=[],assets=[])
def save():(dest/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
for name,cmd in steps:
 t=time.monotonic();start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (dest/(name+'.log')).open('wb') as f:ret=subprocess.run(cmd,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
 result['steps'].append({'stage':name,'argv':cmd,'started':start,'elapsed_s':time.monotonic()-t,'exit':ret});save()
 if ret:raise SystemExit(ret)
shutil.copy2(src/'crates/bevy_nexus3d/web/gallery.html',page/'index.html')
for f in page.iterdir():result['assets'].append({'file':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
save();site=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a');link=site/page.parent.name
if not link.exists():link.symlink_to(page.parent)
assert link.resolve()==page.parent.resolve()
