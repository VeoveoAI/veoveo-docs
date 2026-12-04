"""Grade fixed-tick joint poses from the running Bevy application and original Nexus viewer."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct

TICKS=[1,2,3,15,30,60,120,240,300,600]
FAR=(116.,380.,228.)
ZERO=(0.,0.,0.)

def delta(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def scale(a,s):return [x*s for x in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def length(a):return math.sqrt(dot(a,a))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def rotate(q,v):
    vec=q[:3]; a=scale(cross(vec,v),2.0);return add(v,add(scale(a,q[3]),cross(vec,a)))
def offset(pose,vec):return add(pose['translation'],rotate(pose['rotation'],vec))
def rotation_gap(a,b):return 2*math.acos(max(0.,min(1.,abs(dot(a,b))/(length(a)*length(b)))))
def angle(a,b):return math.acos(max(-1.,min(1.,dot(a,b)/(length(a)*length(b)))))
def identity(f):return {'file':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
def outside(v,refs):return max(min(refs)-v, v-max(refs),0.)

def numbers(scene,selection):
    if scene=='pendulum': return [0,1,2,20] if selection=='primary' else [17,18,19,20]
    return [0,1,2,3]

def names(scene,selection,ns,reference=False):
    if scene=='pendulum':return ['pendulum-root' if n==0 else 'pendulum-tip' if n==20 else f'pendulum-link-{n}' for n in ns]
    prefix='prismatic' if selection=='primary' else 'prismatic-far' if reference else 'prismatic-tail'
    return [f'{prefix}-anchor' if n==0 else f'{prefix}-link-{n}' for n in ns]

def metrics(scene,selection,poses):
    result={}
    for n,p in poses.items():
        result[f'{n}/orientation_norm_error']=abs(1-length(p['rotation']))
        if scene=='pendulum':result[f'{n}/out_of_plane_m']=abs(p['translation'][2])
        if n==0:
            origin=FAR if scene=='prismatic' and selection=='tail' else ZERO
            result['0/fixed_position_error_m']=length(delta(p['translation'],origin));result['0/fixed_rotation_error_rad']=rotation_gap(p['rotation'],[0,0,0,1])
        if n-1 not in poses:continue
        parent=poses[n-1]; child=p
        if scene=='pendulum':
            parent_anchor=ZERO if n==1 else (1.6,0,0)
            result[f'{n}/hinge_anchor_error_m']=length(delta(offset(child,(-1.6,0.,0.)),offset(parent,parent_anchor)))
            result[f'{n}/hinge_axis_error_rad']=angle(rotate(parent['rotation'],(0,0,1)),rotate(child['rotation'],(0,0,1)))
        else:
            ax=math.sqrt(.5);v=rotate(parent['rotation'],(ax if n%2 else -ax,ax,0));v=scale(v,1/length(v))
            d=delta(offset(child,(0,0,-1)),parent['translation']);s=dot(d,v)
            result[f'{n}/travel_m']=s
            result[f'{n}/outside_travel_m']=max(-2-s,s,0.)
            result[f'{n}/perpendicular_error_m']=length(delta(d,scale(v,s)))
            result[f'{n}/relative_rotation_rad']=rotation_gap(parent['rotation'],child['rotation'])
    return result

def main():
    ap=argparse.ArgumentParser();ap.add_argument('scene',choices=['pendulum','prismatic']);ap.add_argument('selection',choices=['primary','tail']);ap.add_argument('platform',choices=['metal','webgpu','linux']);ap.add_argument('port',type=Path);ap.add_argument('references',nargs=2,type=Path);a=ap.parse_args()
    ns=numbers(a.scene,a.selection); src_names=names(a.scene,a.selection,ns,True);dst_names=names(a.scene,a.selection,ns);errors=[];rows=[];early=0;identical=0;max_early=0;largest={};movement=[[],[],[]];
    def check(label,expr):
        if not expr:errors.append(label)
    wrapper=json.loads(a.port.read_text());r=wrapper.get('report') or wrapper.get('status') or wrapper.get('final') or wrapper
    check('successful runner',wrapper.get('exit_code',wrapper.get('returncode',0))==0 and not wrapper.get('validation_errors') and not wrapper.get('assertion_failures') and wrapper.get('pass',True))
    check('healthy app',r['complete'] and not r['error'] and r['shared_device'] and not r['deterministic'] and r['submitted_tick']==600)
    d=r['diagnostics']['device'];check('backend',d['wgpu_backend']=={'metal':'Metal','webgpu':'BrowserWebGpu','linux':'Vulkan'}[a.platform]);
    if a.platform=='linux':check('native NVIDIA discrete GPU','nvidia' in (d['adapter'] or '').lower() and d['device_type']=='DiscreteGpu')
    direct=[]
    for f in a.references:
        w=json.loads(f.read_text()); recs=w.get('records') or w.get('rows') or w.get('receipts');assert recs is not None,f
        assert not w.get('validation_errors') and w.get('returncode',w.get('exit_code',0))==0 and [p['tick'] for p in recs]==TICKS,f
        direct.append({p['tick']:p for p in recs})
    check('exact checkpoints',[p['tick'] for p in r['checkpoints']]==TICKS)
    expected_counts=((21,21,0,1,20,26) if a.scene=='pendulum' else (132000,132000,120000,0,0,0))
    for cp in r['checkpoints']:
        t=cp['tick'];obs=cp['observation'];src=[x[t] for x in direct];check(f'{t} complete observation',obs['tick']==t and not obs['discarded'] and not obs['missing'] and obs['first_invalid_tick'] is None and not obs['invalid_reason']);
        check(f'{t} required selection',len(obs['poses'])==len(ns) and {p['name'] for p in obs['poses']}==set(dst_names));
        ckeys=('impulse_joints','multibodies','multibody_joints','multibody_dofs'); counts=tuple(cp[k] for k in ('active_bodies','active_colliders',*ckeys));check(f'{t} topology',counts==expected_counts)
        check(f'{t} solver path',cp['gpu_rigid_impulse_joints']==expected_counts[2] and all(cp['gpu_multibody_dof_slots_per_batch']==x['gpu_multibody_dof_slots'] for x in src) and (a.scene!='pendulum' or cp['gpu_multibody_dof_slots_per_batch']==20))
        for j,x in enumerate(src):
            check(f'{t} upstream counts {j}',tuple(x[k] for k in ('bodies','colliders',*ckeys))==expected_counts and x['gpu_impulse_joints']==expected_counts[2]);
        sets=[]
        for arr,labels in [(obs['poses'],dst_names),*[(x['subjects'],src_names) for x in src]]:
            byname={p['name']:p for p in arr};ps={n:byname[name] for n,name in zip(ns,labels,strict=True)};assert all(all(math.isfinite(v) for v in (*p['translation'],*p['rotation'])) and abs(length(p['rotation'])-1)<.001 for p in ps.values());sets.append(ps)
        early_details=[]
        if t<=3:
            for n in ns:
                for axis in range(3):
                    v,*vs=[z[n]['translation'][axis] for z in sets]; err=outside(v,vs);early+=1;identical+=int(all(struct.pack('<f',v)==struct.pack('<f',w) for w in vs));max_early=max(max_early,err);check(f'{t} {n}/{axis} early translation',err<=.002);early_details.append({'body':n,'axis':axis,'bevy_m':v,'direct_m':vs,'outside_direct_m':err})
        measured=[metrics(a.scene,a.selection,z) for z in sets]; detail={}
        for k,v in measured[0].items():
            vs=[z[k] for z in measured[1:]];rule=k.split('/')[1];allowed=.03;maxima=largest.setdefault(rule,[0.,0.,0.]);
            for j,vv in enumerate([v,*vs]):maxima[j]=max(maxima[j],abs(vv))
            if rule in ('fixed_position_error_m','fixed_rotation_error_rad','out_of_plane_m'):check(f'{t} {k} invariant',max([v,*vs])<=.002)
            if rule not in ('travel_m','orientation_norm_error'):check(f'{t} {k} violation within direct envelope',v<=max(vs)+allowed)
            detail[k]={'bevy':v,'direct':vs}
        for j,z in enumerate(sets):movement[j].append(z[20]['translation'][1] if a.scene=='pendulum' else min(v for k,v in measured[j].items() if k.endswith('/travel_m')))
        if a.scene=='pendulum':check(f'{t} filtered bodies',obs['collision_pairs']==0 and obs['multibody_contacts']['peak_demand']==0 and all(x['broad_pairs_gpu']==0 for x in src))
        rows.append({'tick':t,'counts':list(counts),'pose_subjects':dst_names,'named_poses_m_xyzw':[{str(n):[p['translation'],p['rotation']] for n,p in z.items()} for z in sets],'bevy_pairs':obs['collision_pairs'],'bevy_peak_pairs':obs['peak_collision_pairs'],'direct_pairs':[x['broad_pairs_gpu'] for x in src],'readback_bytes':obs['readback_bytes'],'metrics':detail,'early_translation':early_details})
    miny=[min(x) for x in movement]; check('gravity produces measurable motion',max(miny)<(-.25 if a.scene=='pendulum' else -.02));print(json.dumps(dict(scene=a.scene,platform=a.platform,selection=a.selection,port=identity(a.port),upstream=[identity(f) for f in a.references],device=d,checked_early_coordinates=early,all_three_binary32_equal=identical,worst_early_distance_outside_reference_m=max_early,minimum_tip_y_or_slider_travel_m=miny,largest_absolute_by_metric=largest,checks=rows,errors=errors),indent=2,allow_nan=False));return bool(errors)
if __name__=='__main__':raise SystemExit(main())
