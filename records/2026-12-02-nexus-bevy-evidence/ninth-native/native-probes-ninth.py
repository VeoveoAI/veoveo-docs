#!/usr/bin/env python3
"""Run native Bevy probes with live logs and foreground only the spawned probe window."""
import datetime, hashlib, json, math, os, pathlib, selectors, signal, struct, subprocess, time
root=pathlib.Path('/tmp/nexus-bevy-qualification-2026-12-02')
repo=pathlib.Path('/Users/rozgo/VeoveoAI/nexus')
binary=repo/'target/release/nexus-bevy-reference'
source_snapshot=root/'source-snapshot-ninth-freeze.txt'
suffix=os.environ.get('NEXUS_PROBE_SUFFIX','eighth')
source_head=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
lock_sha=hashlib.sha256((repo/'Cargo.lock').read_bytes()).hexdigest()
bin_sha=hashlib.sha256(binary.read_bytes()).hexdigest()

def osascript(script,timeout=3):
    try:
        cp=subprocess.run(['osascript','-e','tell application "System Events" to '+script],capture_output=True,text=True,timeout=timeout)
        return {'exit_code':cp.returncode,'stdout':cp.stdout.strip(),'stderr':cp.stderr.strip()}
    except Exception as e:return {'error':str(e)}

def probe_window(pid):
    # Query only this process ID; do not enumerate or touch owner windows.
    return osascript(f'count of windows of first process whose unix id is {pid}')

def activate_window(pid):
    # Native accessibility activation, scoped to the newly spawned probe PID.
    return osascript(f'set frontmost of first process whose unix id is {pid} to true')

def png_info(path):
    p=pathlib.Path(path)
    if not p.exists():return None
    b=p.read_bytes()
    if b[:8]!=b'\x89PNG\r\n\x1a\n':return {'valid_png_signature':False,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
    w,h=struct.unpack('>II',b[16:24])
    return {'valid_png_signature':True,'width':w,'height':h,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def quat_rotate(q,v):
    x,y,z,w=q;vx,vy,vz=v;tx=2*(y*vz-z*vy);ty=2*(z*vx-x*vz);tz=2*(x*vy-y*vx)
    return [vx+w*tx+(y*tz-z*ty),vy+w*ty+(z*tx-x*tz),vz+w*tz+(x*ty-y*tx)]

def analyze(report):
    obs=report.get('observations',[])
    # Keep the latest body sample for each actual physics tick; multiple selections
    # can report the same tick and must not create a zero-duration angular interval.
    hinge_by_tick={}
    for o in obs:
        if any(b.get('id')==66 for b in o.get('bodies',[])):
            hinge_by_tick[o.get('tick',0)]=o
    hinge=[hinge_by_tick[tick] for tick in sorted(hinge_by_tick)]
    motor=[];last_raw=None;last_tick=None;unwrapped=0
    for o in hinge:
        body=next(b for b in o['bodies'] if b['id']==66);q=body['rotation_xyzw'];raw=2*math.atan2(q[2],q[3]);delta=None
        if last_raw is not None:
            delta=raw-last_raw
            while delta>math.pi:delta-=2*math.pi
            while delta< -math.pi:delta+=2*math.pi
            unwrapped+=delta
        offset=quat_rotate(q,[-0.80,0.0,0.0]);anchor=[body['translation'][i]+offset[i] for i in range(3)]
        motor.append({'tick':o.get('tick'),'raw_z_angle_rad':raw,'unwrapped_z_angle_rad':unwrapped,'delta_rad':delta,'interval_speed_rad_s':None if delta is None else delta/((o['tick']-last_tick)/60),'arm_translation':body['translation'],'world_anchor':anchor,'anchor_drift_m':math.dist(anchor,[3.05,2.30,0.0]),'render_position_error_m':body.get('render_position_error_m'),'render_rotation_error':body.get('render_rotation_error'),'collision_pairs':o.get('collision_pairs'),'first_invalid_tick':o.get('first_invalid_tick')})
        last_raw=raw;last_tick=o.get('tick')
    body1_by_tick={}
    for o in obs:
        body=next((b for b in o.get('bodies',[]) if b.get('id')==1),None)
        if body:body1_by_tick[o.get('tick')]=({'tick':o.get('tick'),'y':body['translation'][1],'collision_pairs':o.get('collision_pairs')})
    body1=[body1_by_tick[tick] for tick in sorted(body1_by_tick)]
    positions=[b.get('render_position_error_m') for o in obs for b in o.get('bodies',[]) if b.get('render_position_error_m') is not None]
    rotations=[b.get('render_rotation_error') for o in obs for b in o.get('bodies',[]) if b.get('render_rotation_error') is not None]
    finite=all(math.isfinite(float(v)) for o in obs for b in o.get('bodies',[]) for v in b.get('translation',[])+b.get('rotation_xyzw',[])+b.get('render_translation',[])+b.get('render_rotation_xyzw',[]))
    metrics=report.get('metrics',{})
    return {'observation_count':len(obs),'observed_ticks':[o.get('tick') for o in obs],'motor_observation_count':len(motor),'motor_observations':motor,'mean_angular_speed_rad_s':None if len(motor)<2 else (motor[-1]['unwrapped_z_angle_rad']-motor[0]['unwrapped_z_angle_rad'])/((motor[-1]['tick']-motor[0]['tick'])/60),'mean_speed_over_finite_intervals_rad_s':None if not any(m.get('interval_speed_rad_s') is not None for m in motor) else sum(m['interval_speed_rad_s'] for m in motor if m.get('interval_speed_rad_s') is not None)/sum(1 for m in motor if m.get('interval_speed_rad_s') is not None),'max_world_anchor_drift_m':max((m['anchor_drift_m'] for m in motor),default=None),'body1_samples':body1,'body1_drop_m':None if len(body1)<2 else body1[0]['y']-body1[-1]['y'],'finite_pose_data':finite,'max_render_position_error_m':max(positions,default=None),'max_render_rotation_error':max(rotations,default=None),'max_peak_collision_pairs':max((o.get('peak_collision_pairs',0) for o in obs),default=0),'invalid_observation_count':sum(1 for o in obs if o.get('first_invalid_tick') is not None),'gpu_timing':{k:metrics.get(k) for k in ('gpu_physics_ms','gpu_physics_tick','gpu_conversion_ms','gpu_conversion_tick','gpu_conversion_clock','gpu_draw_ms','gpu_draw_tick','gpu_draw_clock','gpu_timestamp_readback_bytes')}}

def run_case(scenario):
    log=root/f'native-probe-{scenario}-{suffix}.log';image=root/f'native-{scenario}-{suffix}.png';report_path=root/f'native-probe-{scenario}-{suffix}.json'
    cmd=[str(binary),'--probe',scenario,'--screenshot',str(image)]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z');t0=time.monotonic();lines=[];report=None;activation=[];timed_out=False;exit_code=None
    p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
    selector=selectors.DefaultSelector();selector.register(p.stdout,selectors.EVENT_READ);eof=False
    progress_path=root/f'native-probe-{scenario}-{suffix}.progress.jsonl';progress_file=progress_path.open('w');progress_records=[]
    activated=False;activate_deadline=t0+25
    with log.open('w') as stream:
        stream.write(f'command={json.dumps(cmd)}\npid={p.pid}\nstarted_utc={started}\n');stream.flush()
        while True:
            elapsed=time.monotonic()-t0
            if not activated and time.monotonic()<activate_deadline:
                w=probe_window(p.pid)
                if w.get('exit_code')==0 and w.get('stdout','').strip().isdigit() and int(w['stdout'].strip())>0:
                    a=activate_window(p.pid);post=probe_window(p.pid)
                    frontmost=osascript(f'frontmost of first process whose unix id is {p.pid}')
                    visible=osascript(f'visible of first process whose unix id is {p.pid}')
                    if frontmost.get('stdout','').lower()!='true':
                        a=activate_window(p.pid);frontmost=osascript(f'frontmost of first process whose unix id is {p.pid}')
                    titles=osascript(f'get title of every window of first process whose unix id is {p.pid}')
                    minimized=osascript(f'get value of attribute "AXMinimized" of window 1 of first process whose unix id is {p.pid}')
                    restore=None
                    if minimized.get('stdout','').lower()=='true':
                        restore=osascript(f'set value of attribute "AXMinimized" of window 1 of first process whose unix id is {p.pid} to false')
                    activation.append({'elapsed_seconds':elapsed,'window_count_before':w,'activation':a,'window_count_after':post,'frontmost_after':frontmost,'visible_after':visible,'window_titles':titles,'minimized_before':minimized,'restore_if_minimized':restore})
                    activated=True
            events=selector.select(timeout=0.15)
            for key,_ in events:
                line=key.fileobj.readline()
                if line:
                    lines.append(line);stream.write(line);stream.flush()
                    if line.startswith('NEXUS_BEVY_PROGRESS '):
                        try:
                            progress=json.loads(line[len('NEXUS_BEVY_PROGRESS '):])
                            progress_records.append(progress)
                            progress_file.write(json.dumps(progress,separators=(',',':'))+'\n')
                            progress_file.flush()
                        except Exception:
                            progress_file.write(json.dumps({'parse_error':True,'raw':line})+'\n')
                            progress_file.flush()
                    if line.startswith('NEXUS_BEVY_REPORT '):
                        try:report=json.loads(line[len('NEXUS_BEVY_REPORT '):])
                        except Exception as e:report={'parse_error':str(e),'raw':line}
                else:
                    eof=True
                    try:selector.unregister(key.fileobj)
                    except Exception:pass
            code=p.poll()
            if code is not None and eof:exit_code=code;break
            if elapsed>600:
                timed_out=True;p.send_signal(signal.SIGTERM)
                try:exit_code=p.wait(timeout=5)
                except subprocess.TimeoutExpired:p.kill();exit_code=p.wait(timeout=5)
                stream.write('\nHARNESS_TIMEOUT=600s\n');stream.flush();break
        selector.close();progress_file.close()
    text=''.join(lines)
    result={'scenario':scenario,'started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z'),'elapsed_seconds':time.monotonic()-t0,'exit_code':exit_code,'timed_out':timed_out,'pid':p.pid,'command':cmd,'visibility_intervention':activation,'window_activation_attempted':bool(activation),'source_head':source_head,'source_snapshot':str(source_snapshot),'lock_sha256':lock_sha,'binary_sha256':bin_sha,'log_path':str(log),'log_bytes':log.stat().st_size,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'progress_path':str(progress_path),'progress_records':len(progress_records),'progress_bytes':progress_path.stat().st_size,'progress_sha256':hashlib.sha256(progress_path.read_bytes()).hexdigest(),'progress_tail':progress_records[-1] if progress_records else None,'report':report,'screenshot':png_info(image)}
    # Persist raw report, terminal metadata, process exit code, and screenshot identity
    # before analysis so a later harness defect cannot erase runtime evidence.
    report_path.write_text(json.dumps(result,indent=2)+'\n')
    if report and 'parse_error' not in report:result['analysis']=analyze(report)
    report_path.write_text(json.dumps(result,indent=2)+'\n')
    return result

results=[]
for scenario in ['jointed-stack','reserved-slots']:
    r=run_case(scenario);results.append(r)
    a=r.get('analysis',{});report=r.get('report') or {}
    print(json.dumps({'scenario':scenario,'exit_code':r['exit_code'],'elapsed_seconds':round(r['elapsed_seconds'],3),'visibility_elapsed_seconds':r['visibility_intervention'][0]['elapsed_seconds'] if r['visibility_intervention'] else None,'activation':r['visibility_intervention'][0]['activation'] if r['visibility_intervention'] else None,'phase':report.get('phase'),'submitted_tick':report.get('submitted_tick'),'observed_tick':report.get('observed_tick'),'last_draw_tick':report.get('last_draw_tick'),'error':report.get('error'),'screenshot':r.get('screenshot'),'analysis':{k:v for k,v in a.items() if k not in ('motor_observations','body1_samples','observed_ticks')}},indent=2))
summary={'source_head':source_head,'source_snapshot':str(source_snapshot),'lock_sha256':lock_sha,'binary_sha256':bin_sha,'scenarios':[{k:v for k,v in r.items() if k not in ('report','analysis')}|{'phase':(r.get('report') or {}).get('phase'),'submitted_tick':(r.get('report') or {}).get('submitted_tick'),'observed_tick':(r.get('report') or {}).get('observed_tick'),'last_draw_tick':(r.get('report') or {}).get('last_draw_tick'),'error':(r.get('report') or {}).get('error'),'analysis':{k:v for k,v in r.get('analysis',{}).items() if k not in ('motor_observations','body1_samples','observed_ticks')}} for r in results]}
(root/f'native-probes-{suffix}-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
