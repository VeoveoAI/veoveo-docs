#!/usr/bin/env python3
import argparse,datetime,hashlib,json,math,pathlib,struct,subprocess,time
ROOT=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03')
SRC=ROOT/'nexus-16593'
BIN=ROOT/'nexus-target-16593/release/examples'
OUT=ROOT/'native-runs-16593'
CASES=[
 ('pyramid',[1,2,3,20,60,120,180,240,360,480,600],42926,42926,None),
 ('box-pile',[1,2,60,240,600],4001,4001,None),
 ('compound-colliders-2d',[1,2,3,60,120,600,1200,1800],4003,12003,None),
]
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--scene',choices=[x[0] for x in CASES]);parser.add_argument('--deterministic',choices=['true','false'],default='false');args=parser.parse_args()
 for name,ticks,bodies,colliders,particles in CASES:
  if args.scene and name!=args.scene: continue
  out=OUT/name;out.mkdir(parents=True,exist_ok=False)
  binary=BIN/name;b=binary.read_bytes();png=out/'capture.png'
  argv=[str(binary),'--probe-ticks',','.join(map(str,ticks)),'--fixed-per-frame','4','--deterministic',args.deterministic,'--screenshot',str(png)]
  started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
  p=subprocess.run(argv,cwd=SRC,capture_output=True,text=True,timeout=2400)
  (out/'stdout.log').write_text(p.stdout);(out/'stderr.log').write_text(p.stderr)
  reports=[json.loads(x.split(' ',1)[1]) for x in p.stdout.splitlines() if x.startswith('NEXUS_GALLERY_REPORT ')]
  errors=[]
  if p.returncode: errors.append('process_nonzero')
  if len(reports)!=1: errors.append('report_count')
  r=reports[0] if reports else None
  if r:
   if r.get('complete') is not True or r.get('error') is not None: errors.append('incomplete_or_error')
   if any(r.get(k)!=ticks[-1] for k in ('target_tick','authored_tick','submitted_tick')): errors.append('final_tick_mismatch')
   if [x.get('tick') for x in r.get('checkpoints',[])]!=ticks: errors.append('checkpoint_ticks_mismatch')
   if r.get('active_bodies')!=bodies or r.get('active_colliders')!=colliders: errors.append('active_count_mismatch')
   if particles is not None and r.get('particles')!=particles: errors.append('particle_count_mismatch')
   for cp in r.get('checkpoints',[]):
    obs=cp.get('observation',{})
    if obs.get('first_invalid_tick') is not None: errors.append('invalid_checkpoint_'+str(cp.get('tick')))
   if r.get('observation',{}).get('first_invalid_tick') is not None: errors.append('invalid_final_observation')
   if r.get('diagnostics',{}).get('physics',{}).get('error') is not None: errors.append('physics_error')
  raw=png.read_bytes() if png.exists() else b''
  shot={'path':str(png),'bytes':len(raw),'sha256':sha(raw),'png':raw.startswith(b'\x89PNG\r\n\x1a\n'),'dimensions':struct.unpack('>II',raw[16:24]) if raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>24 else None}
  if not shot['png'] or shot['dimensions'] not in ((1200,780),(2400,1560)): errors.append('invalid_capture')
  stdout=p.stdout.encode();stderr=p.stderr.encode()
  obj={'scene':name,'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=SRC,text=True).strip(),'binary':{'path':str(binary),'bytes':len(b),'sha256':sha(b)},'argv':argv,'started_utc':started,'elapsed_s':round(time.monotonic()-t,3),'exit_code':p.returncode,'expected_ticks':ticks,'expected_counts':{'bodies':bodies,'colliders':colliders,'particles':particles},'report':r,'capture':shot,'stdout':{'path':str(out/'stdout.log'),'bytes':len(stdout),'sha256':sha(stdout)},'stderr':{'path':str(out/'stderr.log'),'bytes':len(stderr),'sha256':sha(stderr)},'validation_errors':errors}
  (out/'summary.json').write_text(json.dumps(obj,indent=2)+'\n')
  print(json.dumps({'scene':name,'exit':p.returncode,'elapsed':obj['elapsed_s'],'checkpoints':[x.get('tick') for x in (r or {}).get('checkpoints',[])],'capture':shot,'invalid':(r or {}).get('observation',{}).get('first_invalid_tick'),'performance':(r or {}).get('diagnostics',{}).get('bevy',{}),'errors':errors,'summary':str(out/'summary.json')}),flush=True)
  if errors: raise SystemExit(1)
if __name__=='__main__': main()
