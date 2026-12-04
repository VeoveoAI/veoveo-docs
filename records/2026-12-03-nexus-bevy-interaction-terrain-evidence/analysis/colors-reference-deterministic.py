from pathlib import Path
import subprocess as sp,json,os,time,sys,hashlib,shutil
s=Path(__file__).resolve().parent;repo=Path('/Users/rozgo/VeoveoAI/nexus');src=s/'upstream-palette-deterministic';out=s/'reference-runs/polyline/palette-deterministic';out=out.with_name(out.name+'-locked');out.mkdir(exist_ok=False);
if not src.exists():
 sp.run(['git','-C',str(repo),'worktree','add','--detach',str(src),'d7015f322529946002bd3a2c4686c105f5100e1a'],check=True);p=src/'crates/examples2d/rbd_polyline2.rs';q=p.read_text()
 q=q.replace('let mut state = NexusState::new(NexusCapacities::default().rbd_collisions(200_000));','''let mut cap=NexusCapacities::default().rbd_collisions(200_000);
     if let Ok(value)=std::env::var("NEXUS_Q_FIXED_COLORS"){cap.rbd.solver_colors=value.parse().unwrap();cap.rbd.solver_colors_resize_policy=nexus2d::rbd::pipeline::RbdResizePolicy::Fixed;}
     let mut state=NexusState::new(cap);''').replace('            pipeline\n','''            if state.steps()<5{ println!("NEXUS_PALETTE_BEFORE {} {}",state.steps()+1,state.rbd.as_ref().unwrap().max_colors()); }
             pipeline
 ''')
 q=q.replace('state.finalize(viewer.backend()).await?;', 'state.set_deterministic(viewer.backend(),true); state.finalize(viewer.backend()).await?;').replace('NEXUS_PALETTE_BEFORE {} {}','NEXUS_PALETTE_BEFORE {} {} deterministic={}').replace('unwrap().max_colors());','unwrap().max_colors(),state.rbd.as_ref().unwrap().deterministic());');p.write_text(q);sp.run(['git','add',str(p)],cwd=src,check=True);sp.run(['git','commit','-qm','Compare deterministic upstream contact solves from tick one'],cwd=src,check=True);rev=sp.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip()
else:
 rev=sp.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip()
shutil.copy2(s/'upstream-capacity/Cargo.lock',src/'Cargo.lock')
target=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/upstream-playback-target');env=dict(os.environ,CARGO_TARGET_DIR=str(target));argv=['cargo','build','--locked','--release','-p','nexus_examples_2d','--bin','all_examples2'];t=time.monotonic()
with (out/'build.log').open('wb') as f:r=sp.run(argv,cwd=src,stdout=f,stderr=sp.STDOUT,env=env)
meta=dict(rev=rev,build=dict(argv=argv,rc=r.returncode,elapsed_s=time.monotonic()-t),runs=[]);assert not r.returncode
exe=out/'all_examples2';shutil.copy2(target/'release/all_examples2',exe);meta['binary']={'bytes':exe.stat().st_size,'sha256':hashlib.sha256(exe.read_bytes()).hexdigest()}
for n in ('adaptive','16','32','8'):
 opts=env.copy()
 if n!='adaptive':opts['NEXUS_Q_FIXED_COLORS']=n
 argv=[str(exe),'--example','polyline','--headless','--run','--deterministic','--snapshot','5',str(out/(n+'.png'))];t=time.monotonic()
 with (out/(n+'.log')).open('wb') as f:r=sp.run(argv,cwd=src,stdout=f,stderr=sp.STDOUT,env=opts,timeout=120)
 data=(out/(n+'.log')).read_text();palette=[l for l in data.splitlines() if l.startswith('NEXUS_PALETTE_BEFORE')];rows=[json.loads(l.split(' ',1)[1]) for l in data.splitlines() if l.startswith('NEXUS_TERRAIN_OBSERVATION')]
 meta['runs'].append(dict(variant=n,argv=argv,elapsed_s=time.monotonic()-t,rc=r.returncode,palette=palette,observation=rows));(out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
 assert r.returncode==0 and palette and len(rows)>=3
