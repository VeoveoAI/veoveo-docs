#!/usr/bin/env python3
import datetime,hashlib,json,os,pathlib,struct,subprocess,time
BASE=pathlib.Path('/tmp/nexus-bevy-joint-expansion-2026-12-03')
BIN=pathlib.Path('/home/rozgo/VeoveoAI-reference/target/release/examples')
SRC=BASE/'source-d12b998'
OUT=BASE/'linux-runs/d12b998'
TICKS=[1,2,3,15,30,60,120,240,300,600]
SCENES={'multibody-pendulum':(21,21),'prismatic-joints':(132000,132000)}
def sha(b):return hashlib.sha256(b).hexdigest()
for scene,counts in SCENES.items():
 for inspect in ('primary','tail'):
  out=OUT/scene/inspect;out.mkdir(parents=True,exist_ok=False); exe=BIN/scene; bb=exe.read_bytes();png=out/'capture.png';argv=[str(exe),'--probe-ticks',','.join(map(str,TICKS)),'--fixed-per-frame','4','--deterministic','false','--screenshot',str(png)]
  if inspect=='tail':argv+=['--inspect','tail']
  env=os.environ.copy();env.update({'DISPLAY':':0','XAUTHORITY':'/run/user/1000/gdm/Xauthority','XDG_RUNTIME_DIR':'/run/user/1000','VK_ICD_FILENAMES':'/usr/share/vulkan/icd.d/nvidia_icd.json'})
  start=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
  try:p=subprocess.run(argv,cwd=SRC,env=env,capture_output=True,timeout=1800);rc=p.returncode;so=p.stdout;se=p.stderr;timeout=False
  except subprocess.TimeoutExpired as e:rc=None;so=e.stdout or b'';se=e.stderr or b'';timeout=True
  (out/'stdout.log').write_bytes(so);(out/'stderr.log').write_bytes(se);reports=[json.loads(l.split(b' ',1)[1]) for l in so.splitlines() if l.startswith(b'NEXUS_GALLERY_REPORT ')]
  errors=[]
  if rc!=0:errors.append('nonzero_or_timeout')
  if len(reports)!=1:errors.append('report_count')
  r=reports[0] if reports else None
  if r:
   if r.get('complete') is not True or r.get('error') is not None:errors.append('incomplete_or_error')
   if any(r.get(k)!=600 for k in ('target_tick','authored_tick','submitted_tick')):errors.append('final_tick')
   if [x.get('tick') for x in r.get('checkpoints',[])]!=TICKS:errors.append('checkpoints')
   if (r.get('active_bodies'),r.get('active_colliders'))!=counts:errors.append('counts')
   if r.get('observation',{}).get('first_invalid_tick') is not None:errors.append('invalid')
   if r.get('diagnostics',{}).get('physics',{}).get('error') is not None:errors.append('physics_error')
  raw=png.read_bytes() if png.exists() else b'';ok=raw.startswith(b'\x89PNG\r\n\x1a\n');shot={'path':str(png),'bytes':len(raw),'sha256':sha(raw),'png':ok,'dimensions':list(struct.unpack('>II',raw[16:24])) if ok and len(raw)>24 else None}
  if not ok:errors.append('capture')
  obj={'scene':scene,'inspect':inspect,'source_revision':'d12b998bc98857c67d90a1f01969d28a54734067','binary':{'path':str(exe),'bytes':len(bb),'sha256':sha(bb)},'gpu_selection':{'DISPLAY':env['DISPLAY'],'VK_ICD_FILENAMES':env['VK_ICD_FILENAMES']},'argv':argv,'started_utc':start,'elapsed_s':round(time.monotonic()-t,3),'returncode':rc,'timed_out':timeout,'report':r,'capture':shot,'stdout':{'bytes':len(so),'sha256':sha(so)},'stderr':{'bytes':len(se),'sha256':sha(se)},'validation_errors':errors}
  (out/'summary.json').write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n');print(json.dumps({'scene':scene,'inspect':inspect,'exit':rc,'elapsed_s':obj['elapsed_s'],'checkpoints':[x.get('tick') for x in (r or {}).get('checkpoints',[])],'counts':[(r or {}).get('active_bodies'),(r or {}).get('active_colliders')],'gpu':(r or {}).get('diagnostics',{}).get('render'),'physics':(r or {}).get('diagnostics',{}).get('physics'),'capture':shot,'errors':errors}),flush=True)
