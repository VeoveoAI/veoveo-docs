"""Compare actual solver poses, velocities and contact partners against an unpulled repeat at identical ticks."""
import argparse, json, math, hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('pulled',type=Path);p.add_argument('control',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--selected',type=int);a=p.parse_args()
def load(path):
    if path.suffix=='.json':
        j=json.loads(path.read_text());v=j if isinstance(j,list) else j.get('trace',j.get('rows',j.get('traces',[])))
        return [x for x in v if 'sampled_bodies' in x]
    v=[]
    for line in path.read_text(errors='replace').splitlines():
        mark='NEXUS_PULL_TRACE '
        if mark not in line:continue
        try:v.append(json.loads(line.split(mark,1)[1]))
        except ValueError:continue
    return v
def dist(a,b):return math.dist(a,b)
def magnitude(v):return math.sqrt(sum(x*x for x in v))
def ident(f):return {'path':str(f),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
def rotation_diff(q,r):
 d=abs(sum(x*y for x,y in zip(q,r,strict=True)))/(magnitude(q)*magnitude(r));return 2*math.acos(max(0,min(1,d)))
def byslot(r):return {p['slot']:p for p in r['sampled_bodies']}
allrows=load(a.pulled);controls=load(a.control);active=[r for r in allrows if r['interaction'].get('spring') and (a.selected is None or r['selected']==a.selected)]
if not active:raise SystemExit('no actual spring records')
most=max(active,key=lambda r:r['interaction']['spring']['applied_ticks']);sp=most['interaction']['spring'];actor=most['selected'];rid=sp['request_id'];first=sp['first_applied_tick']
group=[r for r in allrows if r['selected']==actor and r['interaction'].get('pick',{}).get('request_id')==rid]
release=next((r['interaction']['spring']['released_tick'] for r in group if r['interaction'].get('spring') and r['interaction']['spring'].get('released_tick') is not None),None)
base={r['tick']:r for r in controls if r['selected']==actor};rows=[];neighbors={};claims=[];out=[]
for r in group:
    t=r['tick'];match=base.get(t)
    if match is None:continue
    a1,b1=byslot(r),byslot(match); data={}
    for k in a1.keys()&b1.keys():
        x,y=a1[k],b1[k]
        data[k]={'pos_delta_m':dist(x['p'],y['p']),'vel_delta_mps':dist(x['v'],y['v']),'angle_delta_rad':rotation_diff(x['q'],y['q']),'angular_velocity_delta_radps':dist(x['w'],y['w']),'actual_speed':magnitude(x['v']),'control_speed':magnitude(y['v']),'contact':k in r['contact_slots'],'control_contact':k in match['contact_slots']}
        if k!=actor:neighbors.setdefault(k,[]).append((t,data[k]))
    if actor in data:
        rows.append({'tick':t,'actor':data[actor],'actor_position':a1[actor]['p'],'contact_slots':r['contact_slots'],'control_contact_slots':match['contact_slots'],'real_sample_us':r.get('wall_us_before_diagnostic_read')})
for k,v in sorted(neighbors.items()):
    ct=[t for t,d in v if d['contact'] and t>=first and (release is None or t<=release+5)]
    if not ct:continue
    impacted=[(t,d) for t,d in v if ct[0]<=t<=ct[-1]+8]
    pre=[(t,d) for t,d in v if t<ct[0]]
    maxp=max(impacted,key=lambda x:x[1]['pos_delta_m']);maxv=max(impacted,key=lambda x:x[1]['vel_delta_mps'])
    initial=pre[0] if pre else impacted[0]
    claims.append({'slot':k,'contact_ticks':ct,'first_observed':initial,'pre_contact_samples':len(pre),'largest_pos_difference_m':maxp[1]['pos_delta_m'],'largest_velocity_difference_mps':maxv[1]['vel_delta_mps'],'position_tick':maxp[0],'velocity_tick':maxv[0],'evidence':[(t,d) for t,d in impacted if t in {ct[0],ct[-1],maxp[0],maxv[0]}]})
claims.sort(key=lambda x:(x['largest_velocity_difference_mps'],x['largest_pos_difference_m']),reverse=True)
errors=[]
if not rows:errors.append('no matching selected-body control ticks')
if not release:errors.append('missing actual release')
last=next((r for r in group if r['interaction'].get('spring') and r['interaction']['spring'].get('released_tick')),None)
if not any(r['actor']['pos_delta_m']>.02 and r['actor']['vel_delta_mps']>.1 for r in rows):errors.append('selected body shows no substantial controlled response')
if not claims or not any(d['largest_velocity_difference_mps']>.1 and d['largest_pos_difference_m']>.01 for d in claims):errors.append('no contact partner shows both motion and velocity response relative to control')
free=[r for r in rows if release and r['tick']>=release]
if len(free)<2 or dist(free[0]['actor_position'],free[-1]['actor_position'])<=.005:errors.append('no measurable selected-body free motion after release')
if last and not all(r['interaction']['spring']['applied_ticks']==last['interaction']['spring']['applied_ticks'] for r in group if r['tick']>=release and r['interaction'].get('spring')):errors.append('spring continued after reported release')
out=dict(source=ident(a.pulled),control=ident(a.control),selected=actor,request_id=rid,first_applied_tick=first,released_tick=release,pick=most['interaction']['pick'],pick_readback_bytes=most['interaction']['pick_readback_bytes'],diagnostic_only_bytes=most['diagnostic_only_bytes'],matched_ticks=len(rows),max_selected_pos_difference_m=max((r['actor']['pos_delta_m'] for r in rows),default=None),max_selected_velocity_difference_mps=max((r['actor']['vel_delta_mps'] for r in rows),default=None),free_motion_distance_m=dist(free[0]['actor_position'],free[-1]['actor_position']) if len(free)>1 else None,contact_partners=claims,rows=rows,errors=errors)
a.out.parent.mkdir(exist_ok=True,parents=True);a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print('selected',actor,'ticks',len(rows),'actual contacts',len(claims),'first',first,'release',release,'errors',errors)
raise SystemExit(bool(errors))
