#!/usr/bin/env python3
import hashlib, json, os, pathlib, subprocess, time
src=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/nexus-16593')
out=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/validation-16593')
target=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03/nexus-target-16593')
out.mkdir(parents=True,exist_ok=True)
steps=[
 ('fmt',['cargo','fmt','--all','--','--check']),
 ('coloring-tests-cpu',['cargo','test','--locked','-p','nexus_rbd3d','--features','cpu','--lib','coloring_round_tests']),
 ('coloring-tests-default',['cargo','test','--locked','-p','nexus_rbd3d','--lib','coloring_round_tests']),
 ('clippy-3d',['cargo','clippy','--locked','-p','bevy_nexus3d','--features','gallery','--all-targets','--no-deps','--','-D','warnings']),
 ('clippy-2d',['cargo','clippy','--locked','-p','bevy_nexus2d','--features','gallery','--all-targets','--no-deps','--','-D','warnings']),
 ('check-native-3d',['cargo','check','--locked','-p','bevy_nexus3d','--features','gallery','--examples']),
 ('check-native-2d',['cargo','check','--locked','-p','bevy_nexus2d','--features','gallery','--examples']),
 ('check-wasm-3d',['cargo','check','--locked','-p','bevy_nexus3d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('check-wasm-2d',['cargo','check','--locked','-p','bevy_nexus2d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('release-native-3d',['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--examples']),
 ('release-native-2d',['cargo','build','--locked','--release','-p','bevy_nexus2d','--features','gallery','--examples']),
 ('release-wasm-3d',['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('release-wasm-2d',['cargo','build','--locked','--release','-p','bevy_nexus2d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
]
env=os.environ.copy(); env['CARGO_TARGET_DIR']=str(target); env['CARGO_TERM_COLOR']='never'
summary={'source':str(src),'revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),'target':str(target),'steps':[]}
for name,argv in steps:
 t=time.monotonic(); p=subprocess.run(argv,cwd=src,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 log=out/f'{name}.log'; log.write_bytes(p.stdout)
 row={'name':name,'argv':argv,'exit_code':p.returncode,'elapsed_s':round(time.monotonic()-t,3),'log':str(log),'log_bytes':len(p.stdout),'log_sha256':hashlib.sha256(p.stdout).hexdigest()}
 summary['steps'].append(row); (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 if p.returncode: break
summary['completed']=len(summary['steps'])==len(steps) and all(s['exit_code']==0 for s in summary['steps'])
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
