from pathlib import Path
import hashlib,json,os,shutil,subprocess,sys,time
root=Path(__file__).resolve().parent
src=root/'upstream-color'
out=root/'upstream-color-qualification';out.mkdir(exist_ok=True)
rev='9eb8adccf882a7ffd14f0c209bb8ac6cd4b1bd85'
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==rev
target=root/'upstream-playback-target'
binary=out/'color-pyramid-direct'
def ident(p):
 b=p.read_bytes();return dict(name=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def logged(tag,argv,env):
 so=out/f'{tag}.out.log';se=out/f'{tag}.err.log';t=time.monotonic()
 with so.open('wb') as a,se.open('wb') as e:
  p=subprocess.run(argv,cwd=src,env=env,stdout=a,stderr=e,timeout=1200)
 r={'source':rev,'argv':argv,'seconds':time.monotonic()-t,'exit':p.returncode,'stdout':ident(so),'stderr':ident(se)}
 (out/f'{tag}.json').write_text(json.dumps(r,indent=2)+'\n')
 if p.returncode:raise SystemExit(f'{tag} exited {p.returncode}')
 return r,so
env=os.environ.copy();env['CARGO_TARGET_DIR']=str(target);env.pop('NEXUS_COLOR_FIXED_63',None)
if sys.argv[1]=='build':
 r,so=logged('build',['cargo','build','--locked','--release','-p','nexus_examples_3d','--bin','all_examples3'],env)
 shutil.copy2(target/'release/all_examples3',binary)
 assert b'NEXUS_COLOR_TRACE' in binary.read_bytes()
 print(json.dumps(ident(binary)),flush=True)
elif sys.argv[1]=='run':
 for fixed in (False,True):
  d=env.copy();tag='fixed63' if fixed else 'adaptive'
  if fixed:d['NEXUS_COLOR_FIXED_63']='1'
  shot=out/f'{tag}.png'
  r,so=logged(tag,[str(binary),'--example','pyramid','--headless','--run','--snapshot','122',str(shot)],d)
  rows=[json.loads(line.split(' ',1)[1]) for line in so.read_text().splitlines() if line.startswith('NEXUS_COLOR_TRACE ')]
  assert [row['tick'] for row in rows]==list(range(1,121))
  r.update(binary=ident(binary),screenshot=ident(shot),fixed=fixed,rows=rows,zero_flag_ticks=[row['tick'] for row in rows if row['flag']==0])
  (out/f'{tag}.json').write_text(json.dumps(r,indent=2)+'\n');print(tag,r['seconds'],r['zero_flag_ticks'],flush=True)
else:raise SystemExit('supply build or run')
