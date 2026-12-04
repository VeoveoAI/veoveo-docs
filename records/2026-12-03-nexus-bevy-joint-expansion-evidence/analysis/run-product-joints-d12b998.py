#!/usr/bin/env python3
import argparse, datetime, hashlib, json, pathlib, struct, subprocess, time
BASE=pathlib.Path('/tmp/nexus-bevy-joint-expansion-2026-12-03')
SRC=BASE/'nexus-d12b998'; BIN=BASE/'nexus-target-def08f5/release/examples'
SCENES={'multibody-pendulum':(21,21),'prismatic-joints':(132000,132000),'joints':(221,221)}
TICKS=[1,60,120,300] if 'joints' in __import__('sys').argv else [1,2,3,15,30,60,120,240,300,600]
def sha(b): return hashlib.sha256(b).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('scene',choices=SCENES);ap.add_argument('--inspect',choices=['primary','tail'],default='primary');a=ap.parse_args()
name=a.scene; expected=SCENES[name];out=BASE/'product-runs'/'d12b998'/name/a.inspect;out.mkdir(parents=True,exist_ok=False)
binary=BIN/name;raw=binary.read_bytes();png=out/'capture.png';argv=[str(binary),'--probe-ticks',','.join(map(str,TICKS)),'--fixed-per-frame','4','--deterministic','false','--screenshot',str(png)]
if a.inspect=='tail': argv+=['--inspect','tail']
started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic();p=subprocess.run(argv,cwd=SRC,capture_output=True,text=True,timeout=1800);elapsed=round(time.monotonic()-t,3)
(out/'stdout.log').write_text(p.stdout);(out/'stderr.log').write_text(p.stderr)
reports=[json.loads(x.split(' ',1)[1]) for x in p.stdout.splitlines() if x.startswith('NEXUS_GALLERY_REPORT ')]
errors=[]
if p.returncode:errors.append('nonzero_exit')
if len(reports)!=1:errors.append('report_count')
r=reports[0] if reports else None
if r:
 if r.get('complete') is not True or r.get('error') is not None:errors.append('incomplete_or_error')
 if any(r.get(k)!=TICKS[-1] for k in ('target_tick','authored_tick','submitted_tick')):errors.append('final_tick_mismatch')
 if [x.get('tick') for x in r.get('checkpoints',[])]!=TICKS:errors.append('checkpoint_ticks_mismatch')
 if r.get('active_bodies')!=expected[0] or r.get('active_colliders')!=expected[1]:errors.append('active_count_mismatch')
 for cp in r.get('checkpoints',[]):
  if cp.get('observation',{}).get('first_invalid_tick') is not None:errors.append('invalid_checkpoint_'+str(cp.get('tick')))
 if r.get('observation',{}).get('first_invalid_tick') is not None:errors.append('invalid_final_observation')
 if r.get('diagnostics',{}).get('physics',{}).get('error') is not None:errors.append('physics_error')
b=png.read_bytes() if png.exists() else b'';shot={'path':str(png),'bytes':len(b),'sha256':sha(b),'png':b.startswith(b'\x89PNG\r\n\x1a\n'),'dimensions':list(struct.unpack('>II',b[16:24])) if b.startswith(b'\x89PNG\r\n\x1a\n') and len(b)>24 else None}
if not shot['png']:errors.append('missing_or_invalid_capture')
so=p.stdout.encode();se=p.stderr.encode()
obj={'scene':name,'inspect':a.inspect,'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=SRC,text=True).strip(),'binary':{'path':str(binary),'bytes':len(raw),'sha256':sha(raw)},'argv':argv,'started_utc':started,'elapsed_s':elapsed,'exit_code':p.returncode,'expected_ticks':TICKS,'expected_counts':{'bodies':expected[0],'colliders':expected[1]},'report':r,'capture':shot,'stdout':{'path':str(out/'stdout.log'),'bytes':len(so),'sha256':sha(so)},'stderr':{'path':str(out/'stderr.log'),'bytes':len(se),'sha256':sha(se)},'validation_errors':errors}
(out/'summary.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps({'scene':name,'inspect':a.inspect,'exit':p.returncode,'elapsed_s':elapsed,'ticks':[x.get('tick') for x in (r or {}).get('checkpoints',[])],'counts':[(r or {}).get('active_bodies'),(r or {}).get('active_colliders')],'capacity':(r or {}).get('diagnostics',{}).get('physics',{}).get('pair_capacity'),'invalid':(r or {}).get('observation',{}).get('first_invalid_tick'),'capture':shot,'errors':errors,'summary':str(out/'summary.json')}),flush=True);raise SystemExit(bool(errors))
