#!/usr/bin/env python3
import argparse,datetime,hashlib,json,math,pathlib,struct,subprocess,time
ROOT=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03');BIN=ROOT/'nexus-target-011ac/release/examples'
CASES=[('dynamic-insertion-2d',[1,2,3,799,800],20003,20003,None),('dam-break',[1,60,120,240,300,600],5,5,80000),('joint-lattice',[1,60,120],4096,4096,None)]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--scene',choices=[c[0] for c in CASES]);a=ap.parse_args()
 for name,ticks,bodies,colliders,particles in [c for c in CASES if not a.scene or c[0]==a.scene]:
  out=ROOT/'native-runs-5422'/name;out.mkdir(parents=True,exist_ok=False);binary=BIN/name;b=binary.read_bytes();png=out/'capture.png';argv=[str(binary),'--probe-ticks',','.join(map(str,ticks)),'--fixed-per-frame','4','--deterministic','false','--screenshot',str(png)];started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic();p=subprocess.run(argv,cwd=ROOT/'nexus-5422',capture_output=True,text=True,timeout=3600);(out/'stdout.log').write_text(p.stdout);(out/'stderr.log').write_text(p.stderr);reports=[json.loads(x.split(' ',1)[1]) for x in p.stdout.splitlines() if x.startswith('NEXUS_GALLERY_REPORT ')];errors=[]
  if p.returncode:errors.append('process_nonzero')
  if len(reports)!=1:errors.append('report_count')
  r=reports[0] if reports else None
  if r:
   if r.get('complete') is not True or r.get('error') is not None:errors.append('incomplete_or_error')
   if r.get('target_tick')!=ticks[-1] or r.get('authored_tick')!=ticks[-1] or r.get('submitted_tick')!=ticks[-1]:errors.append('final_tick_mismatch')
   if [x.get('tick') for x in r.get('checkpoints',[])]!=ticks:errors.append('checkpoint_ticks_mismatch')
   if r.get('active_bodies')!=bodies or r.get('active_colliders')!=colliders:errors.append('counts_mismatch')
   if particles is not None and r.get('particles')!=particles:errors.append('particle_count_mismatch')
   if r.get('observation',{}).get('first_invalid_tick') is not None:errors.append('invalid_physics')
  raw=png.read_bytes() if png.exists() else b'';shot={'path':str(png),'bytes':len(raw),'sha256':sha(raw),'png':raw.startswith(b'\x89PNG\r\n\x1a\n'),'dimensions':struct.unpack('>II',raw[16:24]) if len(raw)>24 and raw.startswith(b'\x89PNG\r\n\x1a\n') else None}
  if not shot['png'] or shot['dimensions'] not in ((1200,780),(2400,1560)):errors.append('invalid_capture')
  obj={'scene':name,'source_revision':'5422fbca04fd0c8f27564b3177a25351914b7e7d','binary':{'path':str(binary),'bytes':len(b),'sha256':sha(b)},'argv':argv,'started_utc':started,'elapsed_s':round(time.monotonic()-t,3),'exit_code':p.returncode,'expected_ticks':ticks,'expected_counts':{'bodies':bodies,'colliders':colliders,'particles':particles},'report':r,'capture':shot,'stdout':{'path':str(out/'stdout.log'),'bytes':len(p.stdout.encode()),'sha256':sha(p.stdout.encode())},'stderr':{'path':str(out/'stderr.log'),'bytes':len(p.stderr.encode()),'sha256':sha(p.stderr.encode())},'validation_errors':errors};(out/'summary.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps({'scene':name,'exit':p.returncode,'elapsed':obj['elapsed_s'],'ticks':[x.get('tick') for x in (r or {}).get('checkpoints',[])],'counts':[r.get('active_bodies'),r.get('active_colliders'),r.get('particles')] if r else None,'capture':shot,'errors':errors,'summary':str(out/'summary.json')}),flush=True)
  if errors:raise SystemExit(1)
if __name__=='__main__':main()
