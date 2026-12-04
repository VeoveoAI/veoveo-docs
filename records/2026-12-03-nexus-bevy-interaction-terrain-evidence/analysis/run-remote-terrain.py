"""Verify frozen inputs on the existing Linux machine, build natively and run four windowed Vulkan cases."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,tarfile
s=Path(__file__).resolve().parent;info=json.loads((s/'builds/terrain-source-identities.json').read_text())
env=os.environ.copy();env['PATH']=str(Path.home()/'.cargo/bin')+os.pathsep+env['PATH']
rc=0
for key in ['full','witness']:
 m=info[key];archive=s/m['file'];rev=m['rev'];assert hashlib.sha256(archive.read_bytes()).hexdigest()==m['sha256']
 with archive.open('rb') as f:assert subprocess.run(['git','get-tar-commit-id'],stdin=f,stdout=subprocess.PIPE,check=True).stdout.decode().strip()==rev
 d=s/'source'/('terrain-'+rev[:7]);d.mkdir(parents=True,exist_ok=True);mark=d/'.verified-archive-rev'
 if not mark.exists():
    assert not list(d.iterdir());subprocess.run(['tar','-xf',str(archive),'-C',str(d)],check=True);mark.write_text(rev+'\n')
 assert mark.read_text().strip()==rev
 # Cargo stores shared out-of-package library fingerprints in the reused target directory.
 # The archive keeps Git's commit timestamp, which can precede the last compile.
 with tarfile.open(archive) as tar:
    checked={}
    for rel in ('src_rbd/pipeline/rbd_state.rs','src_rbd/pipeline/rbd_state_from_rapier.rs','crates/bevy_nexus3d/examples/trimesh.rs','crates/bevy_nexus2d/examples/polyline.rs'):
        original=tar.extractfile(rel).read();on_disk=(d/rel).read_bytes();assert original==on_disk,rel
        checked[rel]=hashlib.sha256(on_disk).hexdigest()
 for group in ('src_rbd','crates/bevy_nexus3d','crates/bevy_nexus2d','crates/bevy_nexus_shared'):
    for path in (d/group).rglob('*'):
        if path.is_file() and path.suffix in ('.rs','.wgsl','.toml'):path.touch()
 (s/'builds'/(rev[:7]+'-verified-files.json')).write_text(json.dumps({'files':checked,'cargo_target_refreshed_by_mtime':True},indent=2)+'\n')
 cmd=[sys.executable,'-u',str(s/'terrain-batch.py'),str(d),rev,'native','--target',str(Path.home()/'VeoveoAI-reference/target')]
 if key=='witness':cmd.append('--witness')
 rc=max(rc,subprocess.run(cmd,cwd=s,env=env).returncode)
if rc==0:
 import runpy
 prod=info['full']['rev'];short=prod[:7];src=s/'source'/('terrain-'+short);exe=s/'builds'/(short+'-full-linux-native')/'frozen-polyline'
 ok=runpy.run_path(str(s/'terrain-native.py'))['run']('polyline',src,exe,prod,s/'linux-runs'/short/'deterministic/polyline',False,True)
 if not ok:rc=1
raise SystemExit(rc)
