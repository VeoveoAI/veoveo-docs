"""Build and probe one terrain revision. Linux and macOS use the same native entry points."""
import argparse,datetime as dt,hashlib,json,os,pathlib,platform,runpy,shutil,subprocess,sys,time
from pathlib import Path
s=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('rev');p.add_argument('phase',choices=['native','web','checks']);p.add_argument('--target',type=Path,required=True);p.add_argument('--witness',action='store_true');p.add_argument('--retry',default='');a=p.parse_args()
src=a.source.resolve();target=a.target.resolve()
if (src/'.git').exists():assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip()==a.rev
else:assert (src/'.verified-archive-rev').read_text().strip()==a.rev
# Git worktrees created together may predate a later build from another worktree in the same Cargo target.
# Refresh the mutable build inputs here, immediately before selecting this source in its warm target.
for area in ('src_rbd','crates/bevy_nexus3d','crates/bevy_nexus2d','crates/bevy_nexus_shared'):
    for path in (src/area).rglob('*'):
        if path.is_file() and path.suffix in ('.rs','.wgsl','.toml'):path.touch()
dimnames=[('3','trimesh'),('2','polyline')];linux=platform.system()=='Linux'
group='witness' if a.witness else 'full';slug=a.rev[:7]+a.retry;plat='linux' if linux else 'metal'
label=f'{slug}-{group}-{plat}-{a.phase}';dest=s/'builds'/label;dest.mkdir(parents=True,exist_ok=False)
env=os.environ.copy();env['CARGO_TARGET_DIR']=str(target)
results=[];errors=[]
def step(id,argv):
    logfile=dest/(id+'.log');start=dt.datetime.now(dt.timezone.utc).isoformat();mono=time.monotonic()
    with logfile.open('wb') as f:rc=subprocess.run([str(x) for x in argv],cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
    results.append(dict(name=id,argv=list(map(str,argv)),exit_code=rc,elapsed_s=time.monotonic()-mono,started_utc=start,log=str(logfile)))
    if rc:errors.append(id)
    (dest/'summary.json').write_text(json.dumps(dict(source=a.rev,phase=a.phase,platform=plat,commands=results,failures=errors),indent=2)+'\n')
    print(id,rc,round(results[-1]['elapsed_s'],2),flush=True);return rc==0
if a.phase=='checks':
    step('fmt',['cargo','fmt','-p','bevy_nexus2d','-p','bevy_nexus3d','-p','bevy_nexus_shared','-p','nexus_rbd2d','-p','nexus_rbd3d','--','--check'])
    for d,ex in dimnames:
        pkg='bevy_nexus'+d+'d';opts=['--locked','-p',pkg,'--features','gallery']
        step('unit-'+d,['cargo','test',*opts,'--lib'])
        step('clippy-'+d,['cargo','clippy',*opts,'--all-targets','--no-deps','--','-D','warnings'])
        ok=step('core-geometry-'+d,['cargo','test','--locked','-p','nexus_rbd'+d+'d','--lib','shared_buffers_pack_once_per_geometry_allocation'])
        if ok and 'shared_buffers_pack_once_per_geometry_allocation ... ok' not in (dest/('core-geometry-'+d+'.log')).read_text():errors.append('missing core geometry test '+d)
elif a.phase=='native':
    native=runpy.run_path(str(s/'terrain-native.py'))['run'];out=s/('linux-runs' if linux else 'product-runs')/slug/group
    for d,name in dimnames:
        if step('release-'+name,['cargo','build','--locked','--release','-p','bevy_nexus'+d+'d','--features','gallery','--example',name]):
            exe=dest/('frozen-'+name);shutil.copy2(target/'release/examples'/name,exe)
            if not native(name,src,exe,a.rev,out/name,a.witness):errors.append('run-'+name)
else:
    page=s/(('witness-' if a.witness else 'gallery-')+slug)
    if not a.witness:step('package',['sh','crates/bevy_nexus3d/web/package-gallery.sh',page])
    else:
        for d,name in dimnames:
            if step('wasm-'+name,['cargo','build','--locked','--release','-p','bevy_nexus'+d+'d','--features','gallery','--example',name,'--target','wasm32-unknown-unknown']):
                w=page/name;w.mkdir(parents=True,exist_ok=True);step('bindgen-'+name,['wasm-bindgen','--target','web','--no-typescript','--out-name','nexus_gallery','--out-dir',w,target/'wasm32-unknown-unknown/release/examples'/(name+'.wasm')]);shutil.copy2(src/'crates/bevy_nexus3d/web/gallery.html',w/'index.html')
    if not errors:print('package',page,flush=True)
(dest/'summary.json').write_text(json.dumps(dict(source=a.rev,phase=a.phase,platform=plat,commands=results,failures=errors),indent=2)+'\n');raise SystemExit(bool(errors))
