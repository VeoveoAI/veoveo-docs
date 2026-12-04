#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04'); out=root/'linux-discrepancy-controls'; out.mkdir(exist_ok=False)
scenes=['sand-2d','elasticity','snowballs']; summary={'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'direct_head':'523fe683f1a173b607bde9c219efc8a55f13127b','bevy_rev':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','rows':[]}
def run(label,argv,cwd):
 case=out/label; case.mkdir(); dest=case/'matrix'; start=time.time(); t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (case/'runner.log').open('wb') as f:p=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT)
 row={'label':label,'argv':argv,'cwd':str(cwd),'started_utc':t,'elapsed_s':time.time()-start,'exit_code':p.returncode,'runner_log':str(case/'runner.log')};(case/'runner.json').write_text(json.dumps(row,indent=2)+'\n');summary['rows'].append(row);print(label,p.returncode,round(row['elapsed_s'],2),flush=True)
for scene in scenes:
 for mode,tag in [('ordinary','ordinary-repeat'),('deterministic','deterministic')]:
  dest=out/f'direct-{scene}-{tag}'/'matrix';argv=['python3','-B',str(root/'upstream-523fe-direct/direct_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release','--cwd',str(root/'upstream-523fe-direct'),'--build-manifest',str(root/'direct-wgpu-linux-build-qualified2/summary.json'),'--out',str(dest),'--hardware','RTX 4090 Linux Vulkan (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--scene',scene,'--mode',mode,'--require-capture'];run(f'direct-{scene}-{tag}',argv,root/'upstream-523fe-direct')
 for mode,tag in [('ordinary','ordinary-repeat'),('deterministic','deterministic')]:
  dest=out/f'bevy-{scene}-{tag}'/'matrix';argv=['python3','-B',str(root/'native_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release/examples','--out',str(dest),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Vulkan','--adapter','NVIDIA GeForce RTX 4090','--hardware','RTX 4090 Linux','--cwd',str(root/'source-c46'),'--scene',scene,'--mode',mode];run(f'bevy-{scene}-{tag}',argv,root/'source-c46')
summary['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();summary['status']='pass' if all(r['exit_code']==0 for r in summary['rows']) else 'fail';(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({'status':summary['status'],'summary':str(out/'summary.json')}));raise SystemExit(0 if summary['status']=='pass' else 1)
