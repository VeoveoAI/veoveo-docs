"""Use the verified task tab and the existing relay for the immutable staging routes and stable controls."""
import sys,os,json,subprocess,time
from pathlib import Path
s=Path(__file__).resolve().parent;m=json.loads((s/'latest-freeze.json').read_text());prod=m['full'][:7];w=m['witness'][:7]
site=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a');root='http://127.0.0.1:8791/';stage='gallery-'+prod;wsite='witness-'+w;env=dict(os.environ,NEXUS_CHROME_TARGET_ID='9355C48E102E96BDBD43DF4AA8D53350',NEXUS_CHROME_SITE_ROOT=str(site),NEXUS_CHROME_TIMEOUT_MS='240000');mode=sys.argv[1]
out=s/'builds'/('chrome-'+prod+'-'+mode);out.mkdir(parents=True,exist_ok=False);results=[]
def run(label,script,route,dest,args=(),**kwargs):
 t=time.monotonic()
 while not (site/route/'polyline/nexus_gallery_bg.wasm').is_file():
  if time.monotonic()-t>900:raise RuntimeError('timed out waiting for '+route)
  time.sleep(2)
 opt=dict(env,NEXUS_CHROME_BASE_URL=root+route+'/',NEXUS_CHROME_OUTPUT=str(dest),**kwargs);cmd=['node',str(s/script),*args]
 with (out/(label+'.log')).open('wb') as f:r=subprocess.run(cmd,cwd=s,env=opt,stdout=f,stderr=subprocess.STDOUT)
 results.append({'label':label,'route':route,'output':str(dest),'argv':cmd,'exit':r.returncode,'wall_s':time.monotonic()-t});(out/'summary.json').write_text(json.dumps(results,indent=2)+'\n')
if mode=='stage':
 run('full','chrome-terrain.mjs',stage,s/'chrome-runs'/prod/'full')
 run('det','chrome-terrain.mjs',stage,s/'chrome-runs'/prod/'deterministic',('polyline','polyline/?probe-ticks=1,2,3,15,30,60,120,240,300,600&fixed-per-frame=4&deterministic=true'))
 run('production','chrome-pull.mjs',stage,s/'chrome-runs'/prod/'production-pull',NEXUS_PULL_MODE='production')
 run('witness','chrome-terrain.mjs',wsite,s/'chrome-runs'/w/'witness')
elif mode=='stable':
 (s/'regressions').mkdir(exist_ok=True)
 run('physics','chrome-regressions.mjs','gallery',s/'regressions/stable')
 run('controls','chrome-controls-stable.mjs','gallery',s/'regressions/controls')
else:raise ValueError(mode)
raise SystemExit(any(r['exit'] for r in results))
