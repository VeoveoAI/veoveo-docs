import datetime,json,os,subprocess,time
from pathlib import Path
S=Path('/tmp/nexus-bevy-mpm-2026-12-04')
chrome_summary=S/'chrome-mpm-c46'/'summary.json'
out=S/'mac-reference-port-c46'; out.mkdir(parents=True,exist_ok=False)
meta={'revision':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','upstream':'523fe683f1a173b607bde9c219efc8a55f13127b','direct_build':str(S/'direct-wgpu-build'/'summary.json'),'native_build':str(S/'native-c46-build'/'summary.json'),'waiting_for_chrome_summary':str(chrome_summary),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stages':[]}
(out/'orchestrator.json').write_text(json.dumps(meta,indent=2)+'\n')
end=time.monotonic()+3600
while not chrome_summary.exists():
 if time.monotonic()>end: raise SystemExit('timed out waiting for Chrome MPM run completion')
 time.sleep(2)
try: chrome=json.loads(chrome_summary.read_text())
except Exception as e: raise SystemExit(f'Chrome summary is malformed: {e}')
meta['chrome_suite_summary']=chrome
steps=[
 ('direct-wgpu', ['python3','-B',str(S/'direct_mpm_matrix.py'),'--bin-dir','/tmp/nexus-bevy-baselines-2026-12-02/upstream-target-mpm/release','--cwd',str(S/'upstream-523fe'),'--build-manifest',str(S/'direct-wgpu-build'/'summary.json'),'--out',str(S/'direct-mpm-523fe-mac'),'--hardware','Apple M3 Max Metal (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--require-capture']),
 ('bevy-metal', ['python3','-B',str(S/'native_mpm_matrix.py'),'--bin-dir',str(S/'target-native-c46'/'release'/'examples'),'--out',str(S/'native-mpm-c46-mac'),'--revision','c46fd5552d9d043e8ccd5ff137205d33b06601ef','--backend','Metal','--adapter','Apple M3 Max','--hardware','Apple M3 Max macOS','--cwd',str(S/'source-c46')]),
]
meta['stages']=[]
for label,cmd in steps:
 start=time.monotonic(); log=out/(label+'.log')
 with log.open('wb') as f: r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,cwd=S)
 stage={'label':label,'command':cmd,'exit_code':r.returncode,'elapsed_s':round(time.monotonic()-start,3),'log':str(log),'log_bytes':log.stat().st_size}
 meta['stages'].append(stage); (out/'orchestrator.json').write_text(json.dumps(meta,indent=2)+'\n')
 if r.returncode: break
meta['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
meta['status']='pass' if len(meta['stages'])==len(steps) and all(x['exit_code']==0 for x in meta['stages']) else 'fail'
(out/'orchestrator.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({'status':meta['status'],'stages':meta['stages'],'chrome_status':chrome.get('status')},indent=2),flush=True)
raise SystemExit(0 if meta['status']=='pass' else 1)
