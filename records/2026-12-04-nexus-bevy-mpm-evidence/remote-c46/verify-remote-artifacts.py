from pathlib import Path
import hashlib,json,subprocess,tomllib,time
root=Path('/tmp/nexus-bevy-mpm-2026-12-04'); src=root/'source-c46'; target=Path.home()/'VeoveoAI-reference'/'target'/'release'/'examples'
expected='c46fd5552d9d043e8ccd5ff137205d33b06601ef'; marker=(src/'.source-revision').read_text().strip(); assert marker==expected
rows=[]
for dim in (2,3):
 pkg=src/f'crates/bevy_nexus{dim}d'/'Cargo.toml'; data=tomllib.loads(pkg.read_text())
 for ex in data.get('example',[]):
  name=ex['name']; p=target/name
  if p.is_file():
   b=p.read_bytes(); rows.append({'name':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'executable':bool(p.stat().st_mode & 0o111)})
  else: rows.append({'name':name,'missing':True})
missing=[r['name'] for r in rows if r.get('missing')]
report={'revision':expected,'target':str(target),'expected_examples':len(rows),'present_examples':len(rows)-len(missing),'missing':missing,'artifacts':rows,'gpu':subprocess.run(['nvidia-smi','--query-gpu=name,uuid,driver_version','--format=csv,noheader'],text=True,capture_output=True).stdout.strip(),'verified_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
(root/'builds-c46'/'artifact-manifest-all.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='artifacts'},indent=2))
