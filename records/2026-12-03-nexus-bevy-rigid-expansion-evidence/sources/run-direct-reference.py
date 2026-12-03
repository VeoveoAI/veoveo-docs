#!/usr/bin/env python3
import argparse, datetime, hashlib, json, math, pathlib, struct, subprocess, time

ROOT=pathlib.Path('/tmp/nexus-bevy-rigid-expansion-2026-12-03')
EXPECTED=[1,2,3,60,120]
SCENES={
 'pyramid':{'dim':'3d','cli':'pyramid','bodies':42926,'colliders':42926,'capacity':170000,'names':['cube-base','cube-above','cube-middle','cube-apex']},
 'compound':{'dim':'2d','cli':'compound','bodies':4003,'colliders':12003,'capacity':40000,'names':['U-bottom','U-above','U-middle','U-top']},
}
def sha(b): return hashlib.sha256(b).hexdigest()
def parse_png(path):
    p=pathlib.Path(path)
    if not p.is_file(): return {'path':str(p),'exists':False}
    b=p.read_bytes(); ok=b.startswith(b'\x89PNG\r\n\x1a\n')
    return {'path':str(p),'exists':True,'bytes':len(b),'sha256':sha(b),'png_signature':ok,'dimensions':list(struct.unpack('>II',b[16:24])) if ok and len(b)>=24 else None}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('scene',choices=SCENES); ap.add_argument('repeat',type=int,choices=[1,2]); ap.add_argument('--timeout',type=int,default=900); args=ap.parse_args()
    spec=SCENES[args.scene]; out=ROOT/'reference-runs'/args.scene/f'repeat-{args.repeat:02d}'; out.mkdir(parents=True,exist_ok=False)
    binary=ROOT/'reference-artifacts'/('all_examples2' if spec['dim']=='2d' else 'all_examples3'); data=binary.read_bytes()
    if b'NEXUS_RIGID_EXPANSION' not in data: raise SystemExit('pinned binary missing rigid expansion marker')
    image=out/'capture.png'; argv=[str(binary),'--example',spec['cli'],'--headless','--run','--snapshot','122',str(image)]
    obj={'scenario':args.scene,'repeat':args.repeat,'upstream_commit':'c94e14bd1a8a20408a1fb159364b57a5347c0198','instrumented_commit':'e0945cfb7e04f75fac8b7c4c7d5b078ad0ba0f61','lock_sha256':'b65a95f52b2263504713f2bacedc49f6b1206f39eea1e413a4ca39ff30b198a4','binary':{'path':str(binary),'bytes':len(data),'sha256':sha(data)},'normal_viewer_defaults':True,'deterministic_flag':False,'expected_ticks':EXPECTED,'snapshot_frame':122,'command':argv,'timeout_s':args.timeout,'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    t=time.monotonic()
    try:
        p=subprocess.run(argv,cwd='/tmp/nexus-bevy-rigid-expansion-2026-12-03/upstream-observe',capture_output=True,text=True,timeout=args.timeout)
        rc=p.returncode;(out/'stdout.log').write_text(p.stdout);(out/'stderr.log').write_text(p.stderr)
    except subprocess.TimeoutExpired as e:
        obj['timed_out']=True;rc=None
        so=e.stdout or b''; se=e.stderr or b''
        (out/'stdout.log').write_bytes(so if isinstance(so,bytes) else so.encode())
        (out/'stderr.log').write_bytes(se if isinstance(se,bytes) else se.encode())
    obj['returncode']=rc;obj['elapsed_seconds']=round(time.monotonic()-t,3);obj['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    stdout=(out/'stdout.log').read_bytes();stderr=(out/'stderr.log').read_bytes(); rows=[];bad=[]
    for line in stdout.decode('utf8','replace').splitlines():
        if line.startswith('NEXUS_RIGID_EXPANSION '):
            try: rows.append(json.loads(line[len('NEXUS_RIGID_EXPANSION '):]))
            except Exception as e: bad.append('json_parse:'+str(e))
    errors=list(bad)
    if rc!=0: errors.append('nonzero_exit')
    if [r.get('tick') for r in rows]!=EXPECTED: errors.append('sample_ticks_mismatch')
    previous_capacity=0
    for r in rows:
        tick=r.get('tick')
        if r.get('bodies')!=spec['bodies'] or r.get('colliders')!=spec['colliders']: errors.append(f"counts_mismatch_tick_{tick}")
        capacity=r.get('pair_capacity'); demand=r.get('broad_pairs_gpu')
        if tick==1 and capacity!=spec['capacity']: errors.append(f"initial_capacity_mismatch_tick_{tick}")
        if not isinstance(capacity,int) or capacity<spec['capacity'] or capacity<previous_capacity: errors.append(f"invalid_capacity_growth_tick_{tick}")
        if not isinstance(demand,int) or demand<0 or demand>capacity: errors.append(f"gpu_pair_demand_exceeds_capacity_tick_{tick}")
        previous_capacity=capacity
        subjects=r.get('subjects',[])
        if [s.get('name') for s in subjects]!=spec['names']: errors.append(f"subject_order_mismatch_tick_{r.get('tick')}")
        for s in subjects:
            vals=s.get('translation',[])
            if not vals or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in vals): errors.append(f"nonfinite_translation_tick_{r.get('tick')}")
            rot=s.get('rotation',s.get('angle'))
            vals=rot if isinstance(rot,list) else [rot]
            if not vals or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in vals): errors.append(f"nonfinite_rotation_tick_{r.get('tick')}")
        if r.get('tick')==120 and not (isinstance(r.get('broad_pairs_gpu'),int) and r['broad_pairs_gpu']>0): errors.append('no_positive_gpu_pairs_tick_120')
    if not rows or not (rows[-1].get('tick')==120): errors.append('final_tick_120_missing')
    shot=parse_png(image)
    if not shot.get('png_signature') or shot.get('dimensions') is None: errors.append('invalid_snapshot_png')
    obj.update({'configured_pair_capacity':spec['capacity'],'actual_capacity_by_tick':[{'tick':r['tick'],'capacity':r['pair_capacity'],'gpu_pair_demand':r['broad_pairs_gpu']} for r in rows],'capacity_growth':any(r['pair_capacity']>spec['capacity'] for r in rows),'records':rows,'sample_count':len(rows),'screenshot':shot,'raw_stdout':{'path':str(out/'stdout.log'),'bytes':len(stdout),'sha256':sha(stdout)},'raw_stderr':{'path':str(out/'stderr.log'),'bytes':len(stderr),'sha256':sha(stderr)},'validation_errors':errors})
    (out/'summary.json').write_text(json.dumps(obj,indent=2)+'\n')
    print(json.dumps({'scenario':args.scene,'repeat':args.repeat,'exit':rc,'elapsed':obj['elapsed_seconds'],'ticks':[r.get('tick') for r in rows],'rows':rows,'screenshot':shot,'errors':errors,'summary':str(out/'summary.json')},indent=2))
    raise SystemExit(1 if errors else 0)
if __name__=='__main__':main()
