#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04');out=root/'linux-bevy-controls-display';out.mkdir(exist_ok=False)
scenes=['sand-2d','elasticity','snowballs'];meta={'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'revision':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','rows':[]}
for scene in scenes:
 for mode,tag in [('ordinary','ordinary-repeat'),('deterministic','deterministic')]:
  case=out/f'{scene}-{tag}';case.mkdir();dest=case/'matrix';argv=['python3','-B',str(root/'native_mpm_matrix.py'),'--bin-dir','/home/rozgo/VeoveoAI-reference/target/release/examples','--out',str(dest),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Vulkan','--adapter','NVIDIA GeForce RTX 4090','--hardware','RTX 4090 Linux','--cwd',str(root/'source-c46'),'--scene',scene,'--mode',mode,'--env','DISPLAY=:0'];t=time.time()
  with (case/'runner.log').open('wb') as f:p=subprocess.run(argv,cwd=root/'source-c46',stdout=f,stderr=subprocess.STDOUT)
  row={'scene':scene,'mode':mode,'argv':argv,'elapsed_s':time.time()-t,'exit_code':p.returncode,'runner_log':str(case/'runner.log')};(case/'runner.json').write_text(json.dumps(row,indent=2)+'\n');meta['rows'].append(row);print(scene,mode,p.returncode,round(row['elapsed_s'],2),flush=True)
meta['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();meta['status']='pass' if all(x['exit_code']==0 for x in meta['rows']) else 'fail';(out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps({'status':meta['status']}));raise SystemExit(0 if meta['status']=='pass' else 1)
