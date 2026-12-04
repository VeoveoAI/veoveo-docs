#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
out=root/'linux-deterministic-caps'
out.mkdir(exist_ok=False)
scenes=['sand-emitter-2d','erosion']
rows=[]
def run(label,argv,cwd,env=None):
 log=out/(label+'.log')
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 t=time.monotonic()
 with log.open('wb') as f:
  p=subprocess.run(argv,cwd=cwd,env=__import__('os').environ| (env or {}),stdout=f,stderr=subprocess.STDOUT)
 row={'label':label,'argv':argv,'cwd':str(cwd),'started_utc':started,'elapsed_s':time.monotonic()-t,'exit_code':p.returncode,'log':str(log)}
 rows.append(row)
 print(label,p.returncode,round(row['elapsed_s'],1),flush=True)
 return row
base=['python3','-B']
direct=root/'upstream-523fe-direct'
run('direct-deterministic-cap',base+[str(direct/'direct_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release','--cwd',str(direct),'--build-manifest',str(root/'direct-wgpu-linux-build-qualified2/summary.json'),'--out',str(out/'direct'),'--hardware','RTX 4090 Linux Vulkan (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--profile','cap','--require-capture','--mode','deterministic',*sum((['--scene',s] for s in scenes),[])],direct)
src=root/'source-c46'
run('bevy-deterministic-cap',base+[str(root/'native_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release/examples','--out',str(out/'bevy'),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Vulkan','--adapter','NVIDIA GeForce RTX 4090','--hardware','RTX 4090 Linux','--cwd',str(src),'--profile','cap','--mode','deterministic','--env','DISPLAY=:0',*sum((['--scene',s] for s in scenes),[])],src)
meta={'source':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','direct':'523fe683f1a173b607bde9c219efc8a55f13127b','scenes':scenes,'rows':rows,'status':'pass' if all(r['exit_code']==0 for r in rows) else 'fail','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(out/'sequence-summary.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({'status':meta['status'],'rows':len(rows)}))
raise SystemExit(0 if meta['status']=='pass' else 1)
