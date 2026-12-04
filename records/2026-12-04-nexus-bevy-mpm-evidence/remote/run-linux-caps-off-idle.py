#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04');out=root/'linux-caps-off-idle';out.mkdir(exist_ok=False)
base=['python3','-B'];rows=[]
def run(label,argv,cwd):
 log=out/(label+'.log');start=time.time();started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with log.open('wb') as f:p=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT)
 row={'label':label,'argv':argv,'cwd':str(cwd),'started_utc':started,'elapsed_s':time.time()-start,'exit_code':p.returncode,'log':str(log)};rows.append(row);print(label,p.returncode,round(row['elapsed_s'],1),flush=True);return row
src=root/'source-c46';direct=root/'upstream-523fe-direct'
run('direct-cap',base+[str(direct/'direct_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release','--cwd',str(direct),'--build-manifest',str(root/'direct-wgpu-linux-build-qualified2/summary.json'),'--out',str(out/'direct-cap'),'--hardware','RTX 4090 Linux Vulkan (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--profile','cap','--require-capture'],direct)
run('bevy-cap',base+[str(root/'native_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release/examples','--out',str(out/'bevy-cap'),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Vulkan','--adapter','NVIDIA GeForce RTX 4090','--hardware','RTX 4090 Linux','--cwd',str(src),'--profile','cap','--env','DISPLAY=:0'],src)
run('bevy-erosion-off-idle',base+[str(root/'native_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release/examples','--out',str(out/'bevy-erosion-off-idle'),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Vulkan','--adapter','NVIDIA GeForce RTX 4090','--hardware','RTX 4090 Linux','--cwd',str(src),'--scene','erosion','--particle-opt-out','--idle-seconds','30','--env','DISPLAY=:0'],src)
meta={'source':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','direct':'523fe683f1a173b607bde9c219efc8a55f13127b','rows':rows,'status':'pass' if all(r['exit_code']==0 for r in rows) else 'fail','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(out/'sequence-summary.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps({'status':meta['status']}));raise SystemExit(0 if meta['status']=='pass' else 1)
