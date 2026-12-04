from pathlib import Path
import shutil, hashlib, json
root = Path('/tmp/nexus-bevy-joint-expansion-2026-12-03')
builds = root / 'builds'
out = builds / 'linux-nvidia-4090-final'
if out.exists(): shutil.rmtree(out)
out.mkdir(parents=True)
inputs = {
 'toolchain/cargo-gpu-install.log': builds/'linux-cargo-gpu-install.log',
 'toolchain/preflight-session.json': root/'preflight/linux-session.json',
 'toolchain/preflight-session.stdout.log': root/'preflight/linux-session.stdout.log',
 'toolchain/gpu-display-preflight.log': root/'preflight/linux-gpu-display.log',
 'build/build.log': builds/'linux-d12-build.log',
 'build/build.exit': builds/'linux-d12-build.exit',
 'build/transfer.log': builds/'linux-d12-transfer.log',
 'build/transfer.exit': builds/'linux-d12-transfer.exit',
 'build/source-archives.json': builds/'source-archives.json',
 'build/source-tar.sha256': None,
 'runs/binaries.sha256': root/'linux-runs/d12b998/binaries.sha256',
 'runs/runner.log': root/'linux-runs/d12b998/runner.log',
 'runs/runner.exit': root/'linux-runs/d12b998/runner.exit',
}
for rel, src in inputs.items():
    dest = out/rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src is None:
        dest.write_text('491a8b01f08b4c631e7b551101e401240b9057729c4a52c36d05299ae91ee75a  nexus-d12b998.tar\n')
    else:
        if not src.is_file(): raise SystemExit(f'missing required input: {src}')
        shutil.copy2(src, dest)
runs=[]
for scene in ('multibody-pendulum','prismatic-joints'):
    for phase in ('primary','tail'):
        srcdir=root/'linux-runs'/'d12b998'/scene/phase
        dstdir=out/'runs'/scene/phase
        dstdir.mkdir(parents=True,exist_ok=True)
        for name in ('summary.json','stdout.log','stderr.log','capture.png'):
            src=srcdir/name
            if not src.is_file(): raise SystemExit(f'missing required input: {src}')
            shutil.copy2(src,dstdir/name)
        envelope=json.loads((dstdir/'summary.json').read_text())
        report=envelope.get('report') or {}
        physics=(report.get('diagnostics') or {}).get('physics') or {}
        if envelope.get('returncode') != 0: raise SystemExit(f"nonzero run: {srcdir}, {envelope.get('returncode')}")
        if report.get('authored_tick') != 600 or physics.get('shared_device') is not True:
            raise SystemExit(f'incomplete/nonshared GPU run: {srcdir}')
        runs.append({
          'scene':scene,'phase':phase,'elapsed_s':envelope['elapsed_s'],'returncode':envelope['returncode'],
          'tick':report['authored_tick'],'bodies':report['active_bodies'],'colliders':report['active_colliders'],
          'multibody_joints':report['multibody_joints'],'impulse_joints':report['impulse_joints'],
          'configured_pair_capacity':physics['configured_pair_capacity'],
          'peak_pairs':physics['observation']['peak_pairs'],
          'first_invalid_tick':physics['observation']['first_invalid_tick'],
          'capture':envelope['capture']})
files=[]
for p in sorted(x for x in out.rglob('*') if x.is_file()):
    b=p.read_bytes()
    files.append({'path':str(p.relative_to(out)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
manifest={
 'purpose':'Archived remote Linux/NVIDIA final build, installed shader toolchain evidence, and four qualified native runs.',
 'host':'rozgo-sim-pc via existing SSH alias and RustDesk localhost forward; no transport configuration changed.',
 'source':{'revision':'d12b998bc98857c67d90a1f01969d28a54734067','archive':'../nexus-d12b998.tar','archive_sha256':'491a8b01f08b4c631e7b551101e401240b9057729c4a52c36d05299ae91ee75a'},
 'build':{'command':'cargo build --locked --release -p bevy_nexus3d --features gallery --example multibody-pendulum --example prismatic-joints','exit_code':0,'elapsed_s':69.84,'start_utc':'2026-12-04T00:13:01Z','end_utc':'2026-12-04T00:14:11Z','artifacts':{'multibody-pendulum':{'sha256':'2a99a393bfd11a63da1a832257920cd513bdf9b0ef77c481e54c6d2deaa0b5b4'},'prismatic-joints':{'sha256':'898f3cf7cba08e8b3fc41702b144f0a743bbdca6d3113332deb524465816a315'}}},
 'gpu':{'model':'NVIDIA GeForce RTX 4090','uuid':'GPU-e48180e9-79c0-aa9e-1276-6c5bc9b5eb01','pci':'0000:09:00.0','driver':'615.71.09','vulkan_icd':'/usr/share/vulkan/icd.d/nvidia_icd.json'},
 'runs':runs,'files':files}
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'archive':str(out),'file_count':len(files),'manifest_sha256':hashlib.sha256((out/'manifest.json').read_bytes()).hexdigest(),'runs':runs},indent=2))
