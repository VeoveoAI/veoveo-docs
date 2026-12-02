#!/usr/bin/env python3
import json, math, pathlib, hashlib, subprocess, time, datetime, struct
root=pathlib.Path('/tmp/nexus-bevy-qualification-2026-12-02')
binary=pathlib.Path('/Users/rozgo/VeoveoAI/nexus/target/release/nexus-bevy-reference')
source_head=subprocess.check_output(['git','-C','/Users/rozgo/VeoveoAI/nexus','rev-parse','HEAD'],text=True).strip()
lock_sha=hashlib.sha256(pathlib.Path('/Users/rozgo/VeoveoAI/nexus/Cargo.lock').read_bytes()).hexdigest()
bin_sha=hashlib.sha256(binary.read_bytes()).hexdigest()

def parse_png(path):
    p=pathlib.Path(path)
    if not p.exists(): return None
    b=p.read_bytes()
    if b[:8]!=b'\x89PNG\r\n\x1a\n': return {'valid_png_signature':False,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
    w,h=struct.unpack('>II',b[16:24])
    return {'valid_png_signature':True,'width':w,'height':h,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def angle(q): return 2*math.atan2(q[2],q[3])
def rot(q,v):
    x,y,z,w=q;vx,vy,vz=v;tx=2*(y*vz-z*vy);ty=2*(z*vx-x*vz);tz=2*(x*vy-y*vx)
    return [vx+w*tx+(y*tz-z*ty),vy+w*ty+(z*tx-x*ty),vz+w*tz+(x*ty-y*tx)]
def analyze(report):
    obs=report.get('observations',[])
    samples=sorted([o for o in obs if o.get('tick')%60==0 and any(b.get('id')==66 for b in o.get('bodies',[]))],key=lambda o:o['tick'])
    motor=[];rawprev=None;tickprev=None;unwrapped=0
    for o in samples:
        b=next(b for b in o['bodies'] if b['id']==66); raw=angle(b['rotation_xyzw']);delta=0
        if rawprev is not None:
            delta=raw-rawprev
            while delta>math.pi:delta-=2*math.pi
            while delta< -math.pi:delta+=2*math.pi
            unwrapped+=delta
        off=rot(b['rotation_xyzw'],[-0.80,0,0]);world=[b['translation'][i]+off[i] for i in range(3)]
        drift=math.dist(world,[3.05,2.30,0.0])
        motor.append({'tick':o['tick'],'raw_angle_rad':raw,'unwrapped_angle_rad':unwrapped,'interval_angular_speed_rad_s':None if tickprev is None else delta/((o['tick']-tickprev)/60),'translation':b['translation'],'world_anchor':world,'world_anchor_drift_m':drift,'render_position_error_m':b.get('render_position_error_m'),'render_rotation_error':b.get('render_rotation_error'),'collision_pairs':o.get('collision_pairs'),'first_invalid_tick':o.get('first_invalid_tick')})
        rawprev=raw;tickprev=o['tick']
    b1=[]
    for o in sorted([o for o in obs if o.get('tick')%60==0],key=lambda o:o['tick']):
        b=next((b for b in o.get('bodies',[]) if b.get('id')==1),None)
        if b:b1.append({'tick':o['tick'],'y':b['translation'][1],'collision_pairs':o.get('collision_pairs')})
    errors=[b.get('render_position_error_m',0) for o in obs for b in o.get('bodies',[]) if b.get('render_position_error_m') is not None]
    rot_errors=[b.get('render_rotation_error',0) for o in obs for b in o.get('bodies',[]) if b.get('render_rotation_error') is not None]
    finite=all(math.isfinite(float(x)) for o in obs for b in o.get('bodies',[]) for x in (b.get('translation',[])+b.get('rotation_xyzw',[])+b.get('render_translation',[])+b.get('render_rotation_xyzw',[])))
    return {'motor_sample_count':len(motor),'motor_samples':motor,'average_angular_speed_rad_s':None if len(motor)<2 else (motor[-1]['unwrapped_angle_rad']-motor[0]['unwrapped_angle_rad'])/((motor[-1]['tick']-motor[0]['tick'])/60),'positive_interval_count':sum(1 for m in motor if (m.get('interval_angular_speed_rad_s') or 0)>0),'interval_speed_min':min([m['interval_angular_speed_rad_s'] for m in motor if m['interval_angular_speed_rad_s'] is not None],default=None),'interval_speed_max':max([m['interval_angular_speed_rad_s'] for m in motor if m['interval_angular_speed_rad_s'] is not None],default=None),'max_world_anchor_drift_m':max([m['world_anchor_drift_m'] for m in motor],default=None),'body1_gravity_samples':b1,'body1_drop_m':None if len(b1)<2 else b1[0]['y']-b1[-1]['y'],'finite_pose_data':finite,'max_render_position_error_m':max(errors,default=None),'max_render_rotation_error':max(rot_errors,default=None),'max_peak_collision_pairs':max((o.get('peak_collision_pairs',0) for o in obs),default=0),'invalid_observation_count':sum(1 for o in obs if o.get('first_invalid_tick') is not None),'observed_ticks':[o.get('tick') for o in obs]}

def one(scenario):
    log=root/f'native-probe-{scenario}-seventh.log'; reportpath=root/f'native-probe-{scenario}-seventh.json'; image=root/f'native-{scenario}-seventh.png'
    cmd=[str(binary),'--probe',scenario,'--screenshot',str(image)]
    start=datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z');t=time.monotonic()
    try:
        cp=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=600)
        code=cp.returncode; timed=False; output=cp.stdout
    except subprocess.TimeoutExpired as e:
        code=None;timed=True;output=(e.stdout.decode(errors='replace') if isinstance(e.stdout,bytes) else e.stdout or '')+'\nTIMEOUT after 600s\n'
    elapsed=time.monotonic()-t;log.write_text(output)
    report=None
    for line in output.splitlines():
        if line.startswith('NEXUS_BEVY_REPORT '):
            try: report=json.loads(line[len('NEXUS_BEVY_REPORT '):])
            except Exception as e: report={'parse_error':str(e),'raw':line}
    result={'scenario':scenario,'started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z'),'elapsed_seconds':elapsed,'exit_code':code,'timed_out':timed,'source_head':source_head,'lock_sha256':lock_sha,'binary_sha256':bin_sha,'command':cmd,'log_path':str(log),'log_bytes':log.stat().st_size,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'report':report,'screenshot':parse_png(image)}
    if report and not report.get('parse_error'): result['analysis']=analyze(report)
    reportpath.write_text(json.dumps(result,indent=2)+'\n')
    return result
results=[]
for scene in ['jointed-stack','reserved-slots']:
    r=one(scene);results.append(r)
    print(json.dumps({'scenario':scene,'exit_code':r['exit_code'],'elapsed_seconds':round(r['elapsed_seconds'],3),'phase':r.get('report',{}).get('phase'),'tick':r.get('report',{}).get('observed_tick'),'error':r.get('report',{}).get('error'),'screenshot':r.get('screenshot'),'analysis':{k:v for k,v in r.get('analysis',{}).items() if k not in ('motor_samples','body1_gravity_samples','observed_ticks')}},indent=2))
summary={'source_head':source_head,'lock_sha256':lock_sha,'binary_sha256':bin_sha,'results':[{k:v for k,v in r.items() if k not in ('report','analysis')}|{'phase':(r.get('report') or {}).get('phase'),'observed_tick':(r.get('report') or {}).get('observed_tick'),'error':(r.get('report') or {}).get('error'),'analysis':{k:v for k,v in r.get('analysis',{}).items() if k not in ('motor_samples','body1_gravity_samples','observed_ticks')}} for r in results]}
(root/'native-probes-seventh-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
