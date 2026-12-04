from pathlib import Path
import subprocess, json, hashlib, time, datetime, sys
base=Path('/tmp/nexus-bevy-interaction-terrain-2026-12-03')
out=base/'reference-runs'/'stock-trimesh-c94-joint-binary'
out.mkdir(parents=True,exist_ok=False)
bin=Path('/tmp/nexus-bevy-joint-expansion-2026-12-03/reference-runs/artifacts/all_examples3')
source='deed9598f818a9c28e46a023003bb47603dfe0e3'
lock='b65a95f52b2263504713f2bacedc49f6b1206f39eea1e413a4ca39ff30b198a4'
sha=hashlib.sha256(bin.read_bytes()).hexdigest()
argv=[str(bin),'--example','trimesh','--headless','--run','--snapshot','122',str(out/'capture.png')]
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
t0=time.monotonic()
try:
    p=subprocess.run(argv,cwd='/tmp/nexus-bevy-joint-expansion-2026-12-03/upstream-observe',capture_output=True,text=True,timeout=240)
    rc=p.returncode; stdout=p.stdout; stderr=p.stderr; timeout=False
except subprocess.TimeoutExpired as e:
    rc=124; stdout=e.stdout or ''; stderr=e.stderr or ''; timeout=True
elapsed=time.monotonic()-t0
(out/'stdout.log').write_text(stdout if isinstance(stdout,str) else stdout.decode('utf8','replace'))
(out/'stderr.log').write_text(stderr if isinstance(stderr,str) else stderr.decode('utf8','replace'))
png=out/'capture.png'
summary={'source_revision':source,'binary_sha256':sha,'binary_bytes':bin.stat().st_size,'lock_sha256':lock,'argv':argv,'cwd':'/tmp/nexus-bevy-joint-expansion-2026-12-03/upstream-observe','started_utc':start,'elapsed_s':round(elapsed,3),'returncode':rc,'timed_out':timeout,'capture':None}
if png.exists():
    b=png.read_bytes(); summary['capture']={'path':str(png),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'png':b.startswith(b'\x89PNG\r\n\x1a\n')}
summary['stdout_bytes']=(out/'stdout.log').stat().st_size; summary['stderr_bytes']=(out/'stderr.log').stat().st_size
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
