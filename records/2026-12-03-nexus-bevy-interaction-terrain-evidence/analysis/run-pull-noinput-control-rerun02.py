#!/usr/bin/env python3
import hashlib,json,os,subprocess,time
from pathlib import Path
root=Path('/tmp/nexus-bevy-interaction-terrain-2026-12-03')
base=root/'product-runs/no-input-control-tick8885-rerun02'
base.mkdir(parents=True,exist_ok=False)
exe=root/'builds/artifacts/box-pile-pull-observe-mac'
argv=[str(exe),'--deterministic','true','--probe-ticks','8885']
env=os.environ.copy(); env.update({'NEXUS_PULL_TRACE':'1','NEXUS_PULL_WATCH':'3106','NEXUS_PULL_FROM':'8778','NEXUS_PULL_UNTIL':'8885','NEXUS_PULL_EXTRA':'2706,3088,3487'})
log=base/'stdout.log'; start=time.monotonic(); started=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
try:
 with log.open('wb') as f: p=subprocess.run(argv,cwd=root/'pull-observe',env=env,stdout=f,stderr=subprocess.STDOUT,timeout=600)
 code=p.returncode; timeout=False
except subprocess.TimeoutExpired:
 code=None; timeout=True
meta={'source_revision':'ba617c828c60baca621c4d0ba4742bd18bd68f30','source_tree':'58abb7af369cde889ea74bea9d8782270d68c77d','binary':str(exe),'binary_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'argv':argv,'environment':{k:env[k] for k in ('NEXUS_PULL_TRACE','NEXUS_PULL_WATCH','NEXUS_PULL_FROM','NEXUS_PULL_UNTIL','NEXUS_PULL_EXTRA')},'started_utc':started,'elapsed_s':round(time.monotonic()-start,3),'exit_code':code,'timed_out':timeout,'log':str(log),'log_bytes':log.stat().st_size if log.exists() else 0,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest() if log.exists() else None}
(base/'process.json').write_text(json.dumps(meta,indent=2)+'\n'); print(json.dumps(meta,indent=2)); raise SystemExit(124 if timeout else (code or 0))
