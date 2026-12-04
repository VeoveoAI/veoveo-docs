#!/usr/bin/env python3
import datetime,hashlib,json,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04'); runroot=root/'external-erosion-runs'; runroot.mkdir(exist_ok=False)
bin=pathlib.Path('/tmp/nexus-bevy-joint-expansion-2026-12-03/nexus-target-def08f5/release/external-nexus-erosion')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for mode,args in [('wet',[]),('dry-control',['--dry-control'])]:
 d=runroot/mode; d.mkdir()
 start=time.time(); t0=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (d/'stdout.log').open('wb') as out, (d/'stderr.log').open('wb') as err:
  try:p=subprocess.run([str(bin),*args],cwd=root/'external-erosion-c46-git',stdout=out,stderr=err,timeout=240)
  except subprocess.TimeoutExpired:p=None
 row={'mode':mode,'argv':[str(bin),*args],'started_utc':t0,'elapsed_s':time.time()-start,'returncode':None if p is None else p.returncode,'timed_out':p is None,'binary_sha256':sha(bin),'binary_bytes':bin.stat().st_size,'stdout_bytes':(d/'stdout.log').stat().st_size,'stderr_bytes':(d/'stderr.log').stat().st_size}
 (d/'summary.json').write_text(json.dumps(row,indent=2)+'\n'); rows.append(row)
summary={'dependency_rev':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','workspace_lock_sha256':sha(root/'external-erosion-c46-git/Cargo.lock'),'source_sha256':sha(root/'external-erosion-c46-git/src/main.rs'),'rows':rows,'status':'pass' if all(r['returncode']==0 and not r['timed_out'] for r in rows) else 'fail'}
(runroot/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2));raise SystemExit(0 if summary['status']=='pass' else 1)
