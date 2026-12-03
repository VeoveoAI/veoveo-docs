import hashlib,json,os,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-integration-audit-2026-12-03/final-58b');src=root/'source';logs=root/'logs';logs.mkdir(parents=True,exist_ok=True)
env=os.environ.copy();env['CARGO_TARGET_DIR']='/Users/rozgo/VeoveoAI/nexus/target'
steps=[
 ('fmt',['cargo','fmt','--all','--','--check']),
 ('shared-test',['cargo','test','--locked','-p','bevy_nexus_shared','--features','gallery']),
 ('2d-lib-test',['cargo','test','--locked','-p','bevy_nexus2d','--features','gallery','--lib']),
 ('3d-lib-test',['cargo','test','--locked','-p','bevy_nexus3d','--features','gallery','--lib']),
 ('joint-lattice-example-test',['cargo','test','--locked','-p','bevy_nexus2d','--features','gallery','--example','joint-lattice']),
 ('2d-clippy',['cargo','clippy','--locked','-p','bevy_nexus2d','--features','gallery','--all-targets','--no-deps','--','-D','warnings']),
 ('3d-clippy',['cargo','clippy','--locked','-p','bevy_nexus3d','--features','gallery','--all-targets','--no-deps','--','-D','warnings']),
 ('2d-wasm-check',['cargo','check','--locked','-p','bevy_nexus2d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('3d-wasm-check',['cargo','check','--locked','-p','bevy_nexus3d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('2d-native-release',['cargo','build','--locked','--release','-p','bevy_nexus2d','--features','gallery','--examples']),
 ('3d-native-release',['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--examples']),
 ('2d-wasm-release',['cargo','build','--locked','--release','-p','bevy_nexus2d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
 ('3d-wasm-release',['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--examples','--target','wasm32-unknown-unknown']),
]
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
summary={'source':str(src),'head':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip(),'tree':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD^{tree}'],text=True).strip(),'lock_sha256':sha(src/'Cargo.lock'),'target_dir':env['CARGO_TARGET_DIR'],'steps':[]}
(root/'source.json').write_text(json.dumps({k:v for k,v in summary.items() if k!='steps'},indent=2)+'\n')
for name,argv in steps:
 start=time.monotonic()
 with open(logs/f'{name}.log','wb') as f:p=subprocess.run(argv,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT)
 item={'name':name,'argv':argv,'exit':p.returncode,'elapsed_seconds':round(time.monotonic()-start,3),'log':str(logs/f'{name}.log'),'log_sha256':sha(logs/f'{name}.log')}
 summary['steps'].append(item);(root/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 if p.returncode:
  summary['failed_at']=name;(root/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');raise SystemExit(p.returncode)
summary['complete']=True
(root/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
