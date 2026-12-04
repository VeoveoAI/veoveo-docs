import datetime,hashlib,json,os,pathlib,subprocess,time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
repo=root/'source-c46'
relative=pathlib.Path('crates/bevy_nexus3d/web/package-gallery.sh')
script=repo/relative
overlay=root/'source-35345'/relative
out=root/'packages-c46-35345actual'
log=root/'package-c46-35345actual.log'
meta=root/'package-c46-35345actual.json'
if out.exists(): raise SystemExit('fresh output already exists')
original=script.read_bytes();overlay_bytes=overlay.read_bytes()
source=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
original_sha=hashlib.sha256(original).hexdigest();overlay_sha=hashlib.sha256(overlay_bytes).hexdigest()
record={'source_revision':source,'overlay_revision':'35345d967bb2b6903425a4b7e2cd4af521385d5a','overlay_file':str(relative),'original_shell_sha256':original_sha,'overlay_shell_sha256':overlay_sha,'target_cache':'/tmp/nexus-bevy-joint-expansion-2026-12-03/nexus-target-def08f5','argv':['sh',str(script),str(out)],'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
t0=time.monotonic();script.write_bytes(overlay_bytes)
try:
 with log.open('wb') as f:
  p=subprocess.run(record['argv'],cwd=repo,env=os.environ|{'CARGO_TARGET_DIR':record['target_cache']},stdout=f,stderr=subprocess.STDOUT)
 record['exit_code']=p.returncode
finally:
 script.write_bytes(original)
record['elapsed_s']=time.monotonic()-t0
record['restored_shell_sha256']=hashlib.sha256(script.read_bytes()).hexdigest()
record['git_status_after']=subprocess.check_output(['git','-C',str(repo),'status','--short'],text=True)
if out.exists():
 files=sorted(x for x in out.rglob('*') if x.is_file())
 record['output_files']=len(files);record['output_bytes']=sum(x.stat().st_size for x in files)
 record['tree_sha256']=hashlib.sha256(''.join(f'{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.relative_to(out).as_posix()}\n' for x in files).encode()).hexdigest()
meta.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
raise SystemExit(record['exit_code'])
