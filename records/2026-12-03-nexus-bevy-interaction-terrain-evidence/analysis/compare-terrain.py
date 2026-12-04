"""Grade public fixed-tick Bevy poses against two runs of the original Nexus scenes."""
from pathlib import Path
import argparse,hashlib,json,math,runpy,struct
s=Path(__file__).resolve().parent;surf=runpy.run_path(str(s/'terrain-surface.py'))
ticks=[1,2,3,15,30,60,120,240,300,600]
def file_info(p):return dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def bits(f):return struct.pack('<f',f)
def quat_rotate(q,v):
    x,y,z,w=q;u=(x,y,z)
    t=[2*x for x in surf['cross'](u,v)]
    return tuple(a+w*b+c for a,b,c in zip(v,t,surf['cross'](u,t),strict=True))
def support(p,faces,dim):
    x=p['translation'];name=p['name'];h=surf['surface_sample'](x,faces,name=='terrain-ball' or 'probe-' in name)
    if h['height_m'] is None or name not in ('terrain-box','terrain-cylinder'):return h
    diff=.0001;origin=h['height_m'];slope=[]
    for k in ([0] if dim==2 else [0,2]):
        y=list(x);y[k]+=diff;v=surf['height'](y,faces)
        if v is None:return h
        slope.append((v-origin)/diff)
    n=(-slope[0],1.) if dim==2 else (-slope[0],1.,-slope[1]);nn=math.sqrt(surf['dot'](n,n));n=tuple(a/nn for a in n)
    if dim==2:
        a=p.get('angle',p.get('rotation'));c=math.cos(a);ss=math.sin(a)
        rad=.5*(abs(c*n[0]+ss*n[1])+abs(-ss*n[0]+c*n[1]))
    elif name=='terrain-cylinder':
        axis=quat_rotate(p['rotation'],(0,1,0));cosine=min(1.,abs(surf['dot'](axis,n)))
        rad=.5*(cosine+math.sqrt(1-cosine*cosine))
    else:rad=.5*sum(abs(surf['dot'](quat_rotate(p['rotation'],v),n)) for v in ((1,0,0),(0,1,0),(0,0,1)))
    h['support_gap_to_local_plane_m']=h['vertical_m']*n[1]-rad-(.4 if dim==2 else 0.)
    return h
def main():
    ap=argparse.ArgumentParser();ap.add_argument('scene',choices=['trimesh','polyline']);ap.add_argument('platform',choices=['metal','webgpu','linux']);ap.add_argument('summary',type=Path);ap.add_argument('--basis',choices=['stock','capacity','deterministic','witness'],default='stock');ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    dim=3 if a.scene=='trimesh' else 2;d=s/'reference-runs'/a.scene
    inputs={'stock':[('repeat-01-expanded-verified' if dim==3 else 'repeat-01'),'repeat-02'],'capacity':['capacity-repeat-01','capacity-repeat-02'],'deterministic':['deterministic-repeat-01','deterministic-repeat-02'],'witness':['witness-enabled']}[a.basis]
    paths=[d/i/'summary.json' for i in inputs];refs=[json.loads(p.read_text()) for p in paths]
    for r in refs:assert not r['validation_errors'] and r['returncode']==0
    geometry=refs[0]['geometry'];assert all(z['geometry']==geometry for z in refs)
    faces=surf['prepare'](geometry);w=json.loads(a.summary.read_text());app=w.get('report') or w.get('status') or w.get('final') or w
    errors=[];early=[];detailed=[]
    def test(ok,err):
        if not ok:errors.append(err)
    dev=app['diagnostics']['device'];test(w.get('returncode',w.get('exit_code',0))==0 and not w.get('timed_out') and w.get('pass',True) and not w.get('validation_errors') and not w.get('assertion_failures'),'run wrapper')
    test(app['complete'] and app['shared_device'] and not app['error'] and app['submitted_tick']==600,'completed app')
    test(dev['wgpu_backend']=={'metal':'Metal','webgpu':'BrowserWebGpu','linux':'Vulkan'}[a.platform],'backend')
    if a.platform=='linux':test(dev['device_type']=='DiscreteGpu' and 'NVIDIA' in (dev['adapter'] or ''),'NVIDIA device')
    cpoints=app['checkpoints'];test([p['tick'] for p in cpoints]==ticks,'exact requested ticks')
    counts=3 if a.basis=='witness' else {2:30001,3:14201}[dim]
    same=0;coords=0;maxerr=0.;ball_min=float('inf');late_ball=[];actual_hit_support=[]
    max_pairs=0;cap=app['diagnostics']['physics']['configured_pair_capacity'];readbacks=set()
    for i,cp in enumerate(cpoints):
        t=cp['tick'];obs=cp['observation'];direct=[r['observations'][i] for r in refs];assert all(r['tick']==t for r in direct)
        test(cp['active_bodies']==counts and cp['active_colliders']==counts and cp['impulse_joints']==cp['particles']==0,f'{t} topology')
        test(obs['tick']==t and not obs['missing'] and not obs.get('discarded',[]) and obs.get('first_invalid_tick') is None and not obs.get('invalid_reason'),f'{t} observation health')
        readbacks.add(obs['readback_bytes']);peak=obs.get('peak_pairs',obs.get('peak_collision_pairs'));max_pairs=max(max_pairs,peak);test(peak<=cap,f'{t} pair demand')
        ours={p['name']:p for p in obs['poses']};theirs=[{p['name']:p for p in q['subjects']} for q in direct];test(all(z.keys()==ours.keys() for z in theirs),f'{t} selection');assert len(ours)==(2 if a.basis=='witness' else 4)
        data=[]
        for name,p in sorted(ours.items()):
            q=[z[name] for z in theirs];pos=p['translation'];rot=p.get('angle',p.get('rotation'));rs=rot if isinstance(rot,list) else [rot];test(len(pos)==dim and all(math.isfinite(x) for x in [*pos,*rs]),f'{t} {name} finite')
            if dim==3:test(abs(math.sqrt(sum(x*x for x in rs))-1.)<=.001,f'{t} {name} quaternion')
            if t<=3:
                for k,v in enumerate(pos):
                    ref=[x['translation'][k] for x in q];err=max(0.,min(ref)-v,v-max(ref));maxerr=max(maxerr,err);coords+=1;same+=int(all(bits(v)==bits(a) for a in ref));test(err<=.002,f'{t} {name}.{k} early {err:.6g} m');early.append(dict(tick=t,name=name,axis=k,value=v,ref=ref,outside_m=err))
            met=support(p,faces,dim);mref=[support(x,faces,dim) for x in q];test(met['height_m'] is not None,f'{t} {name} inside terrain footprint')
            if met.get('ball_clearance_m') is not None:
                c=met['ball_clearance_m'];ball_min=min(ball_min,c)
                if t>=120:
                    late_ball.append((t,name,c));test(c>=min(0.,min(y['ball_clearance_m'] for y in mref))-.10,f'{t} {name} terrain penetration {c:.4f}')
            if name=={2:'terrain-box',3:'terrain-cylinder'}[dim] and t>=120 and all(x['ground_contact'] for x in q):
                actual_hit_support.append(dict(tick=t,name=name,bevy_gap_m=met.get('support_gap_to_local_plane_m'),direct_gaps_m=[x.get('support_gap_to_local_plane_m') for x in mref]))
            data.append(dict(name=name,translation=pos,rotation=rot,bevy=met,direct=mref,direct_ground_contact=[x['ground_contact'] for x in q]))
        detailed.append(dict(tick=t,bodies=counts,peak_pairs=peak,readback_bytes=obs['readback_bytes'],direct_ground_contacts=[x['ground_contact_bodies'] for x in direct],subjects=data))
    test(max_pairs>0,'physical pair activity')
    if a.basis=='witness':
        for p in sorted({n for _,n,_ in late_ball}):test(any(abs(c)<.1 for _,n,c in late_ball if n==p),f'{p} no late isolated floor support')
    else:
        test(bool(actual_hit_support),'original named floor contacts')
        if actual_hit_support:
            test(any(z['bevy_gap_m'] is not None and min(abs(z['bevy_gap_m']-d) for d in z['direct_gaps_m'])<=.10 for z in actual_hit_support),'no named support-plane sample within .10 m of direct')
        test(all(detailed[0]['subjects'][k]['translation'][1]-min(v['subjects'][k]['translation'][1] for v in detailed)>.05 for k in range(4)),'fall under gravity')
    result=dict(scene=a.scene,platform=a.platform,basis=a.basis,device=dev,source=file_info(a.summary),controls=[file_info(p) for p in paths],counts=counts,rows=len(detailed),early_coordinates=coords,binary32_equal=same,early_max_outside_reference_m=maxerr,readback_sizes=sorted(readbacks),mapped_bytes=app['mapped_readback_bytes'],pair_peak=max_pairs,pair_capacity=cap,minimum_sphere_clearance_m=ball_min,support_samples=actual_hit_support,final_sphere_clearances_m=[(n,v) for t,n,v in late_ball if t==600],early=early,checkpoints=detailed,errors=errors)
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(a.platform,a.scene,a.basis,coords,maxerr,max_pairs,errors[:8]);return bool(errors)
if __name__=='__main__':raise SystemExit(main())
