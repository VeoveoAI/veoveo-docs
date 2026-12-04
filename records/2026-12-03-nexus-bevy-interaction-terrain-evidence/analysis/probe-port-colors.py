import sys,subprocess as sp,os,json,time,hashlib
from pathlib import Path
s=Path(__file__).resolve().parent;src=Path(sys.argv[1]).resolve();det=len(sys.argv)>2 and sys.argv[2]=='deterministic';dest=s/'product-runs'/(('palette-deterministic-' if det else 'palette-study-')+sp.check_output(['git','rev-parse','--short=7','HEAD'],cwd=src,text=True).strip());dest=dest.with_name(dest.name+'-checked');dest.mkdir(exist_ok=False)
target=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/nexus-target-pyramid-coloring');env=dict(os.environ,CARGO_TARGET_DIR=str(target))
argv=['cargo','build','--locked','--release','-p','bevy_nexus2d','--features','gallery','--example','polyline'];srcfile=src/'crates/bevy_nexus2d/examples/polyline.rs';srcfile.touch();t=time.monotonic()
with (dest/'build.log').open('wb') as f:r=sp.run(argv,cwd=src,stdout=f,stderr=sp.STDOUT,env=env)
exe=target/'release/examples/polyline';meta=dict(src=str(src),rev=sp.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),build=dict(argv=argv,rc=r.returncode,elapsed_s=time.monotonic()-t),runs=[]);assert not r.returncode
meta['binary']={'bytes':exe.stat().st_size,'sha256':hashlib.sha256(exe.read_bytes()).hexdigest()}
for n in ('16','32','8','63'):
 opts=dict(env,NEXUS_Q_FIXED_COLORS=n);argv=[str(exe),'--probe-ticks','1,2,3','--deterministic',('true' if det else 'false'),'--fixed-per-frame','4'];t=time.monotonic()
 with (dest/(n+'.log')).open('wb') as f:r=sp.run(argv,cwd=src,stdout=f,stderr=sp.STDOUT,env=opts,timeout=180)
 text=(dest/(n+'.log')).read_text();records=[json.loads(l.split(' ',1)[1]) for l in text.splitlines() if l.startswith('NEXUS_GALLERY_REPORT ')]
 assert len(records)==1
 if int(n)!=8:assert records[0]['complete'] and len(records[0]['checkpoints'])==3
 meta['runs'].append(dict(color=int(n),argv=argv,rc=r.returncode,elapsed_s=time.monotonic()-t,report=records[0]));(dest/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
 if n!='8':assert r.returncode==0
