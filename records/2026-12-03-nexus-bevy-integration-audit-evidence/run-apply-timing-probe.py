from pathlib import Path
import hashlib,json,os,shutil,subprocess,time
root=Path('/tmp/nexus-bevy-integration-audit-2026-12-03')
out=root/'box-apply-timing'
out.mkdir(parents=True,exist_ok=True)
src=root/'box-apply-timing-source-02dbc27'
target=Path('/Users/rozgo/VeoveoAI/nexus/target')
module=src/'crates/bevy_nexus3d/src/physics/apply_timing_probe.rs'
physics=src/'crates/bevy_nexus3d/src/physics.rs'
for p in (module,physics): os.utime(p,None)
cmd=['cargo','build','--locked','--release','-p','bevy_nexus3d','--features','gallery','--example','box-pile']
env={**os.environ,'CARGO_TARGET_DIR':str(target),'CARGO_BUILD_JOBS':'8'}
t0=time.monotonic()
with (out/'build.log').open('wb') as stream:
    build=subprocess.run(cmd,cwd=src,env=env,stdout=stream,stderr=subprocess.STDOUT,check=False)
build_seconds=round(time.monotonic()-t0,3)
if build.returncode: raise SystemExit(f'build failed {build.returncode}; see {out}/build.log')
source_binary=target/'release/examples/box-pile'
binary=out/'box-pile-apply-timing'
raw=source_binary.read_bytes()
if b'NEXUS_APPLY_TIMING' not in raw: raise SystemExit('stale binary: missing timing-probe marker')
shutil.copy2(source_binary,binary)
binary_identity={'path':str(binary),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
base={'source_commit':'02dbc27b108a7a04e83906fcec4ba84dd1e0862b','scratch_probe_commit':'0624c431628f9431aad43d5a5adf13ac13225cf4','scratch_module_sha256':hashlib.sha256(module.read_bytes()).hexdigest(),'build_command':cmd,'build_exit_code':build.returncode,'build_elapsed_seconds':build_seconds,'build_log':str(out/'build.log'),'binary':binary_identity,'scene':{'example':'Box pile 4k','dynamic_bodies':4000,'fixed_ground':1,'body_capacity':4001,'collision_pair_capacity':130000,'gravity':[0.0,0.0,-10.0],'solver_substeps':4,'friction_model':'Simplified','fixed_hz':60,'deterministic':False},'inputs':{'probe_ticks':[600],'fixed_per_frame':4,'probe_measures_ticks':'121..600 inclusive','warmup_ticks_excluded':120,'runs':3},'runs':[]}
summary=out/'summary.json'
summary.write_text(json.dumps(base,indent=2)+'\n')
for number in range(1,4):
    case=out/f'run-{number}'
    case.mkdir()
    run_cmd=[str(binary),'--probe-ticks','600','--fixed-per-frame','4']
    run_env={**os.environ,'NEXUS_APPLY_TIMING_PROBE':'1'}
    start=time.monotonic(); exit_code=None; error=None
    try:
        with (case/'stdout.log').open('wb') as stdout, (case/'stderr.log').open('wb') as stderr:
            result=subprocess.run(run_cmd,env=run_env,stdout=stdout,stderr=stderr,timeout=600,check=False)
        exit_code=result.returncode
    except subprocess.TimeoutExpired as exc:
        error=f'timeout after {exc.timeout}s'
    elapsed=round(time.monotonic()-start,3)
    stdout=(case/'stdout.log').read_text(errors='replace')
    timing_lines=[line for line in stdout.splitlines() if line.startswith('NEXUS_APPLY_TIMING ')]
    report_lines=[line for line in stdout.splitlines() if line.startswith('NEXUS_GALLERY_REPORT ')]
    timing=gallery=None
    if len(timing_lines)==1:
        timing=json.loads(timing_lines[0].split(' ',1)[1])
    else: error=error or f'expected one NEXUS_APPLY_TIMING, got {len(timing_lines)}'
    if len(report_lines)==1:
        gallery=json.loads(report_lines[0].split(' ',1)[1])
    else: error=error or f'expected one NEXUS_GALLERY_REPORT, got {len(report_lines)}'
    if exit_code!=0: error=error or f'child exit {exit_code}'
    row={'run':number,'command':run_cmd,'exit_code':exit_code,'elapsed_seconds':elapsed,'error':error,'stdout_log':str(case/'stdout.log'),'stderr_log':str(case/'stderr.log'),'stdout_bytes':(case/'stdout.log').stat().st_size,'stderr_bytes':(case/'stderr.log').stat().st_size,'timing':timing,'gallery_report':gallery}
    (case/'summary.json').write_text(json.dumps(row,indent=2)+'\n')
    base['runs'].append(row)
    summary.write_text(json.dumps(base,indent=2)+'\n')
    if error: raise SystemExit(f'run {number} failed: {error}; see {case}')
print(json.dumps({'build_elapsed_seconds':build_seconds,'binary':binary_identity,'runs':[{'run':r['run'],'exit_code':r['exit_code'],'elapsed_seconds':r['elapsed_seconds'],'apply':r['timing']['apply'],'solver_step':r['timing']['solver_step'],'adapter_residual_paired':r['timing']['adapter_residual_paired'],'adapter_share_of_apply_total_percent':r['timing']['adapter_share_of_apply_total_percent']} for r in base['runs']]},indent=2))
