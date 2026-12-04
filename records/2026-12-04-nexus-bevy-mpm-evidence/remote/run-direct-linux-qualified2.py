#!/usr/bin/env python3
import datetime, hashlib, json, os, pathlib, subprocess, time
base=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
src=base/'upstream-523fe-direct'
target=pathlib.Path('/home/rozgo/VeoveoAI-reference/target')
out=base/'direct-wgpu-linux-runs-qualified2'
build=base/'direct-wgpu-linux-build-qualified2'
out.mkdir(parents=True,exist_ok=True); build.mkdir(parents=True,exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def run(label, argv, cwd, logfile, env=None):
 start=time.time(); meta={'label':label,'argv':argv,'cwd':str(cwd),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'env':env or {}}
 e=os.environ.copy(); e.update(env or {}); e['CARGO_TARGET_DIR']=str(target); e['PATH']='/home/rozgo/.cargo/bin:'+e.get('PATH','')
 with open(logfile,'wb') as f: p=subprocess.run(argv,cwd=cwd,env=e,stdout=f,stderr=subprocess.STDOUT)
 meta.update(exit_code=p.returncode,elapsed_s=time.time()-start,log=str(logfile),log_bytes=logfile.stat().st_size,ended_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
 logfile.with_suffix('.json').write_text(json.dumps(meta,indent=2)+'\n'); return meta
meta={'source_head':'523fe683f1a173b607bde9c219efc8a55f13127b','source_bundle_sha256':sha(base/'upstream-523fe-instrumented-src.tar.gz'),'runner_sha256':sha(src/'direct_mpm_matrix.py'),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'target':str(target),'stages':[]}
meta['stages'].append(run('build',['cargo','build','--locked','--release','-p','nexus_examples_2d','-p','nexus_examples_3d','--bins'],src,build/'cargo-build.log'))
if meta['stages'][-1]['exit_code']==0:
 bins=target/'release'; manifest={'base_revision':meta['source_head'],'exit_code':0,'target':'x86_64-unknown-linux-gnu','solver_backend':'WebGPU','binaries':[]}
 for name in ('all_examples2','all_examples3'):
  p=bins/name
  entry={'path':str(p),'exists':p.is_file()}
  if p.is_file(): entry.update(bytes=p.stat().st_size,sha256=sha(p))
  manifest['binaries'].append(entry)
 (build/'summary.json').write_text(json.dumps(manifest,indent=2)+'\n')
 if not all(x['exists'] for x in manifest['binaries']): raise SystemExit('missing expected direct binary')
 meta['stages'].append(run('direct-matrix',['python3','-B',str(src/'direct_mpm_matrix.py'),'--bin-dir',str(bins),'--cwd',str(src),'--build-manifest',str(build/'summary.json'),'--out',str(out),'--hardware','RTX 4090 Linux Vulkan (native wgpu/WebGPU)','--expected-solver-backend','WebGPU','--require-capture'],src,base/'direct-wgpu-linux-qualified2.log'))
meta['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
meta['status']='pass' if all(s['exit_code']==0 for s in meta['stages']) else 'fail'
(base/'direct-wgpu-linux-qualified2.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
raise SystemExit(0 if meta['status']=='pass' else 1)
