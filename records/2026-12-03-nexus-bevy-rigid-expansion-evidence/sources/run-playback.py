#!/usr/bin/env python3
import argparse,datetime,hashlib,json,math,pathlib,struct,subprocess,time
ROOT=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03');TICKS=[1,2,3,60,120,180,240,360,480,600]
SCENES={'pyramid':{'dim':'3d','binary':'all_examples3','bodies':42926,'colliders':42926,'capacity':170000,'names':['cube-base','cube-above','cube-middle','cube-apex']},'compound':{'dim':'2d','binary':'all_examples2','bodies':4003,'colliders':12003,'capacity':40000,'names':['U-bottom','U-above','U-middle','U-top']}}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 a=argparse.ArgumentParser();a.add_argument('scene',choices=SCENES);a.add_argument('--timeout',type=int,default=1200);args=a.parse_args();spec=SCENES[args.scene];out=ROOT/'playback-runs'/args.scene;out.mkdir(parents=True,exist_ok=False);binary=ROOT/'upstream-playback-artifacts'/spec['binary'];b=binary.read_bytes();
 if b'NEXUS_RIGID_PLAYBACK' not in b or b'NEXUS_RIGID_EXPANSION' not in b:raise SystemExit('pinned playback artifact markers missing')
 image=out/'capture.png';argv=[str(binary),'--example',args.scene,'--headless','--run','--snapshot','602',str(image)];obj={'scene':args.scene,'source_revision':'7319eed4a9fd61a446c528ed726650f0e34e6ad9','binary':{'path':str(binary),'bytes':len(b),'sha256':sha(b)},'expected_ticks':TICKS,'snapshot_frame':602,'command':argv,'timeout_s':args.timeout,'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};t=time.monotonic()
 try:p=subprocess.run(argv,cwd=str(ROOT/'upstream-playback'),capture_output=True,text=True,timeout=args.timeout);rc=p.returncode;(out/'stdout.log').write_text(p.stdout);(out/'stderr.log').write_text(p.stderr)
 except subprocess.TimeoutExpired as e:rc=None;obj['timeout']=True;(out/'stdout.log').write_text((e.stdout or b'').decode('utf8','replace'));(out/'stderr.log').write_text((e.stderr or b'').decode('utf8','replace'))
 obj['returncode']=rc;obj['elapsed_s']=round(time.monotonic()-t,3);obj['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();stdout=(out/'stdout.log').read_bytes();stderr=(out/'stderr.log').read_bytes();rows=[];peaks=[]
 for line in stdout.decode('utf8','replace').splitlines():
  if line.startswith('NEXUS_RIGID_EXPANSION '):rows.append(json.loads(line.split(' ',1)[1]))
  elif line.startswith('NEXUS_RIGID_PLAYBACK '):
   parts=dict(x.split('=',1) for x in line.split()[1:]);peaks.append({'tick':int(parts['tick']),'peak_cpu_feedback':int(parts['peak_cpu_feedback'])})
 errors=[]
 if rc!=0:errors.append('process_nonzero')
 if [r.get('tick') for r in rows]!=TICKS:errors.append('sample_ticks_mismatch')
 if [p['tick'] for p in peaks]!=TICKS:errors.append('playback_ticks_mismatch')
 for r in rows:
  if r.get('bodies')!=spec['bodies'] or r.get('colliders')!=spec['colliders']:errors.append(f"counts_tick_{r.get('tick')}")
  cap=r.get('pair_capacity');demand=r.get('broad_pairs_gpu')
  if not isinstance(cap,int) or cap<spec['capacity'] or not isinstance(demand,int) or demand>cap:errors.append(f"capacity_demand_tick_{r.get('tick')}")
  if r.get('tick')==1 and cap!=spec['capacity']:errors.append('initial_capacity_mismatch')
  if [s.get('name') for s in r.get('subjects',[]) if [s.get('name') for s in r.get('subjects',[])]]!=spec['names']:errors.append(f"subjects_tick_{r.get('tick')}")
  for s in r.get('subjects',[]):
   vals=s.get('translation',[])+s.get('rotation',[]) if 'rotation' in s else s.get('translation',[])+[s.get('angle')]
   if not vals or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in vals):errors.append(f"nonfinite_tick_{r.get('tick')}")
 image_bytes=image.read_bytes() if image.exists() else b'';shot={'path':str(image),'bytes':len(image_bytes),'sha256':sha(image_bytes),'png':image_bytes.startswith(b'\x89PNG\r\n\x1a\n'),'dimensions':struct.unpack('>II',image_bytes[16:24]) if len(image_bytes)>24 and image_bytes.startswith(b'\x89PNG\r\n\x1a\n') else None}
 if not shot['png'] or shot['dimensions']!=(1600,1200):errors.append('snapshot_invalid')
 obj.update({'records':rows,'cumulative_cpu_pair_feedback':peaks,'screenshot':shot,'raw_stdout':{'path':str(out/'stdout.log'),'bytes':len(stdout),'sha256':sha(stdout)},'raw_stderr':{'path':str(out/'stderr.log'),'bytes':len(stderr),'sha256':sha(stderr)},'initial_capacity':spec['capacity'],'capacity_growth':any(r['pair_capacity']>spec['capacity'] for r in rows),'validation_errors':errors});(out/'summary.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps({'scene':args.scene,'exit':rc,'elapsed':obj['elapsed_s'],'ticks':[r['tick'] for r in rows],'capacity':[(r['tick'],r['pair_capacity'],r['broad_pairs_gpu']) for r in rows],'peaks':peaks,'screenshot':shot,'errors':errors,'summary':str(out/'summary.json')},indent=2));raise SystemExit(1 if errors else 0)
if __name__=='__main__':main()
