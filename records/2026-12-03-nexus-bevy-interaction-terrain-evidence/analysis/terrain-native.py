"""Use a frozen binary to run both full scenes or both two-sphere witnesses on one hardware backend."""
import datetime as dt,hashlib,json,os,pathlib,platform,struct,subprocess,time
def identity(b):return dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
TICKS=[1,2,3,15,30,60,120,240,300,600]
def run(scene,source,exe,revision,dest,witness=False,deterministic=False):
    device='Vulkan' if platform.system()=='Linux' else 'Metal'
    dest.mkdir(parents=True,exist_ok=False);b=exe.read_bytes();png=dest/'capture.png';argv=[str(exe),'--probe-ticks',','.join(map(str,TICKS)),'--fixed-per-frame','4','--deterministic',('true' if deterministic else 'false'),'--screenshot',str(png)]
    start=dt.datetime.now(dt.timezone.utc).isoformat();mono=time.monotonic();errs=[];limit=False;env=dict(os.environ)
    if device=='Vulkan':env.update(DISPLAY=':0',XAUTHORITY='/run/user/1000/gdm/Xauthority',XDG_RUNTIME_DIR='/run/user/1000',VK_ICD_FILENAMES='/usr/share/vulkan/icd.d/nvidia_icd.json')
    with (dest/'stdout.log').open('wb') as so,(dest/'stderr.log').open('wb') as se:
        try:rc=subprocess.run(argv,stdout=so,stderr=se,cwd=source,env=env,timeout=900).returncode
        except subprocess.TimeoutExpired:rc=None;limit=True
    elapsed=time.monotonic()-mono;so=(dest/'stdout.log').read_bytes();se=(dest/'stderr.log').read_bytes()
    reports=[json.loads(x.split(b' ',1)[1]) for x in so.splitlines() if x.startswith((b'NEXUS_GALLERY_REPORT ',b'NEXUS_GALLERY2D_REPORT ',b'NEXUS_2D_GALLERY_REPORT '))]
    r=reports[-1] if reports else {};p=png.read_bytes() if png.exists() else b'';ok=p.startswith(b'\x89PNG\r\n\x1a\n')
    if rc!=0 or limit:errs.append('process/timeout')
    if len(reports)!=1 or not r.get('complete') or r.get('error') or not r.get('shared_device') or r.get('submitted_tick')!=600:errs.append('terminal report')
    device_info=r.get('diagnostics',{}).get('device',{})
    if device_info.get('wgpu_backend')!=device or (device=='Vulkan' and ('NVIDIA GeForce RTX 4090'!=device_info.get('adapter') or device_info.get('device_type')!='DiscreteGpu')):errs.append('GPU identity')
    if [cp.get('tick') for cp in r.get('checkpoints',[])]!=TICKS:errs.append('exact check ticks')
    n=3 if witness else (14201 if scene=='trimesh' else 30001)
    expected={'packed_shapes':1 if witness else 6,'collider_references':1 if witness else (601 if scene=='trimesh' else 7501)}
    for cp in r.get('checkpoints',[]):
        if [cp.get('active_bodies'),cp.get('active_colliders')]!=[n,n] or cp['observation'].get('first_invalid_tick') is not None:errs.append('counts/health on '+str(cp.get('tick')))
        g=cp.get('collision_geometry',{})
        if any(g.get(k)!=v for k,v in expected.items()):errs.append('geometry packing on '+str(cp.get('tick')))
    if not ok:errs.append('missing png')
    obj=dict(source_revision=revision,scene=scene,witness=witness,deterministic=deterministic,binary={'path':str(exe),**identity(b)},argv=argv,started_utc=start,elapsed_s=elapsed,returncode=rc,timed_out=limit,report=r,gpu_selection={k:env[k] for k in ('DISPLAY','VK_ICD_FILENAMES') if k in env},stdout=identity(so),stderr=identity(se),capture=dict(path=str(png),**identity(p),png=ok,dimensions=struct.unpack('>II',p[16:24]) if ok else None),validation_errors=list(dict.fromkeys(errs)))
    (dest/'summary.json').write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    print(scene,'witness' if witness else 'full',device,round(elapsed,2),rc,device_info,r.get('collision_geometry'),obj['validation_errors'][:3],flush=True)
    return not errs
