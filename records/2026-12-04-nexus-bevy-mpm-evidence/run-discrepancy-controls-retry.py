#!/usr/bin/env python3
import datetime,json,pathlib,subprocess,time
r=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04'); out=r/'discrepancy-controls-mac-retry'; out.mkdir(exist_ok=False)
scenes=['sand-2d','elasticity']
summary={'source':'direct upstream 523fe683f1a173b607bde9c219efc8a55f13127b; Bevy c46fd5552d9d043e8ccd5ff137205d33b06601ef','started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'cases':[]}
def run(label,argv,cwd):
 d=out/label; d.mkdir(); start=time.time(); t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (d/'runner.log').open('wb') as f:p=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT)
 row={'label':label,'argv':argv,'cwd':str(cwd),'started_utc':t,'elapsed_s':time.time()-start,'exit_code':p.returncode,'runner_log':str(d/'runner.log')}
 (d/'runner.json').write_text(json.dumps(row,indent=2)+'\n');summary['cases'].append(row);print(label,p.returncode,round(row['elapsed_s'],2),flush=True)
for scene in scenes:
 for mode,label in [('ordinary','ordinary-repeat'),('deterministic','deterministic')]:
  dest=out/f'direct-{scene}-{label}'/'matrix'
  argv=['python3','-B',str(r/'direct_mpm_matrix.py'),'--bin-dir','/tmp/nexus-bevy-baselines-2026-12-02/upstream-target-mpm/release','--cwd',str(r/'upstream-523fe'),'--build-manifest',str(r/'direct-wgpu-build/summary.json'),'--out',str(dest),'--hardware','Apple M3 Max Metal (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--scene',scene,'--mode',mode,'--require-capture']
  run(f'direct-{scene}-{label}',argv,r/'upstream-523fe')
 for mode,label in [('ordinary','ordinary-repeat'),('deterministic','deterministic')]:
  dest=out/f'bevy-{scene}-{label}'/'matrix'
  argv=['python3','-B',str(r/'native_mpm_matrix.py'),'--bin-dir',str(r/'target-native-c46/release/examples'),'--out',str(dest),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Metal','--adapter','Apple M3 Max','--hardware','Apple M3 Max macOS','--cwd',str(r/'source-c46'),'--scene',scene,'--mode',mode]
  run(f'bevy-{scene}-{label}',argv,r/'source-c46')
summary['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();summary['status']='pass' if all(x['exit_code']==0 for x in summary['cases']) else 'fail'
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({'status':summary['status'],'summary':str(out/'summary.json')},indent=2))
raise SystemExit(0 if summary['status']=='pass' else 1)
