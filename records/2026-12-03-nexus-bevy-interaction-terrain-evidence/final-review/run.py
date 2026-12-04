from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,subprocess,time
base=Path(__file__).resolve().parent
workspace=Path('/Users/rozgo/VeoveoAI')
repo=workspace/'nexus'
report=workspace/'veoveo-docs/records/2026-12-03-nexus-bevy-interaction-terrain.md'
brief=base/'brief.txt'
cli='/Users/rozgo/.opencode/bin/opencode'
model='deepinfra/XiaomiMiMo/MiMo-V2.6-Pro'
session='ses_f9886b549c5f4284904d6c302b1af1a7'
def ident(path):
 data=path.read_bytes()
 return dict(file=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
def now(): return datetime.now(timezone.utc).isoformat()
def write(name, obj): (base/name).write_text(json.dumps(obj,indent=2)+'\n')
if (base/'invocation.json').exists(): raise SystemExit('A run already exists')
argv=[cli,'run','--model',model,'--format','json','--session',session,'--file',str(brief),'Review this new physical grabbing and terrain gallery milestone independently using local read-only tools. Inspect source and the receipts identified in the attached brief.']
(base/'report-input.md').write_bytes(report.read_bytes())
m=dict(requested_model=model,session=session,cli_version=subprocess.check_output([cli,'--version'],text=True).strip(),argv=argv,cwd=str(repo),start_utc=now(),brief=ident(brief),report=ident(base/'report-input.md'))
write('invocation.json',m)
t=time.monotonic()
with (base/'stdout.jsonl').open('wb') as out,(base/'stderr.log').open('wb') as err:
 result=subprocess.run(argv,cwd=repo,stdout=out,stderr=err)
m.update(end_utc=now(),seconds=time.monotonic()-t,exit_code=result.returncode,stdout=ident(base/'stdout.jsonl'),stderr=ident(base/'stderr.log'))
write('receipt.json',m)
with (base/'session-export.json').open('wb') as f,(base/'export-stderr.log').open('wb') as err:
 export=subprocess.run([cli,'session','export',session],cwd=repo,stdout=f,stderr=err)
write('export-receipt.json',dict(exit_code=export.returncode,export=ident(base/'session-export.json')))
raise SystemExit(result.returncode)
