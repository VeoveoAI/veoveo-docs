#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
r=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04');src=r/'source-authoring-c46';target=r/'target-native-c46';logdir=r/'authoring-witness-build';logdir.mkdir(exist_ok=False)
steps=[]
def run(name,argv,cwd=src):
 pth=logdir/(name+'.log');t=time.time();started=datetime.datetime.now(datetime.timezone.utc).isoformat();env=__import__('os').environ.copy();env['CARGO_TARGET_DIR']=str(target)
 with pth.open('wb') as f:p=subprocess.run(argv,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
 row={'name':name,'argv':argv,'cwd':str(cwd),'start':started,'elapsed_s':time.time()-t,'exit_code':p.returncode,'log':str(pth),'log_bytes':pth.stat().st_size};steps.append(row);print(name,p.returncode,round(row['elapsed_s'],1),flush=True);return p.returncode
for p in ['bevy_nexus2d','bevy_nexus3d']:
 ex='gallery-2d' if p.endswith('2d') else 'gallery-3d'
 if run(p,['cargo','build','--locked','--release','-p',p,'--features','shared-gallery','--example',ex]):break
if all(s['exit_code']==0 for s in steps):
 run('authoring-matrix',['python3','-B',str(r/'authoring_mpm_matrix.py'),'--bin-dir',str(target/'release/examples'),'--out',str(r/'authoring-c46-results'),'--direct-dir',str(r/'direct-mpm-523fe-mac'),'--require-direct'])
meta={'revision':'2a9cccc4e900897e6561ffd8358ed2ab526604e7','target':str(target),'steps':steps,'status':'pass' if all(s['exit_code']==0 for s in steps) else 'fail','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(logdir/'summary.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps({'status':meta['status'],'summary':str(logdir/'summary.json')}));raise SystemExit(0 if meta['status']=='pass' else 1)
