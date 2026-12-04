"""Run final Mac phases on independent warm Cargo targets and retain exit/identities."""
import argparse,json,os,subprocess,sys,time
from pathlib import Path
s=Path(__file__).resolve().parent;m=json.loads((s/'latest-freeze.json').read_text())
p=argparse.ArgumentParser();p.add_argument('phase',choices=['native','web']);a=p.parse_args()
target=Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03')/('nexus-target-16593' if a.phase=='web' else 'nexus-target-pyramid-coloring')
out=s/'builds'/('bulk-'+a.phase+'-'+m['full'][:7]);out.mkdir(exist_ok=False);results=[]
for kind in ('full','witness'):
 argv=[sys.executable,'-u',str(s/'terrain-batch.py'),m[kind+'_source'],m[kind],a.phase,'--target',str(target)]
 if kind=='witness':argv+=['--witness']
 t=time.monotonic()
 with (out/(kind+'.log')).open('wb') as log:rc=subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT).returncode
 results.append(dict(kind=kind,argv=argv,exit=rc,elapsed_s=time.monotonic()-t));(out/'summary.json').write_text(json.dumps(results,indent=2)+'\n')
 if a.phase=='web' and not rc:
  name=('gallery-' if kind=='full' else 'witness-')+m[kind][:7];source=s/name;site=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a');link=site/name
  if not link.exists():link.symlink_to(source)
  assert link.resolve()==source.resolve()
if a.phase=='native' and not any(r['exit'] for r in results):
 with (out/'deterministic.log').open('wb') as log:
  rc=subprocess.run([sys.executable,str(s/'paired-deterministic.py'),'port',m['full']],stdout=log,stderr=subprocess.STDOUT).returncode
 if rc:raise SystemExit(rc)
raise SystemExit(any(r['exit'] for r in results))
