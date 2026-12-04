"""Freeze the application and the two-sphere fixture at the same source revision."""
from pathlib import Path
import json,subprocess as sub,sys
s=Path(__file__).resolve().parent;repo=Path('/Users/rozgo/VeoveoAI/nexus');run=lambda *args,at=repo:sub.check_output(['git','-C',str(at),*args],text=True).strip()
final=run('rev-parse','HEAD');assert final==sys.argv[1] and not run('status','--porcelain')
full=s/('nexus-'+final[:7]);w=s/('witness-'+final[:7])
for tree in (full,w):run('worktree','add','--detach',str(tree),final)
run('cherry-pick','dc68783ef73578ecdb00d7a262f28fb2ce2353cd',at=w)
wr=run('rev-parse','HEAD',at=w)
assert set(run('diff','--name-only',final,wr).splitlines())=={'crates/bevy_nexus2d/examples/polyline.rs','crates/bevy_nexus3d/examples/trimesh.rs'}
row=dict(full=final,witness=wr,full_source=str(full),witness_source=str(w))
for f in [s/'latest-freeze.json',s/'builds'/('freeze-'+final[:7]+'.json')]:f.write_text(json.dumps(row,indent=2)+'\n')
print(final,wr,flush=True)
sub.run([sys.executable,str(s/'make-terrain-remote.py'),final,wr],check=True)
