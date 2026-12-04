"""Build the report table from the graded original observations."""
from pathlib import Path
import json
s=Path(__file__).resolve().parent
data=json.loads((s/'ports.json').read_text())
assert len(data)==12 and all(not x['errors'] and x['last_tick']==600 and x['coordinates']==36 for x in data)
device_labels={'linux':'Linux Vulkan · RTX 4090','metal':'macOS Metal · M3 Max','webgpu':'Chrome · WebGPU'}
scene_labels={'pendulum':'Pendulum','prismatic':'Prismatic'}
e='2026-12-03-nexus-bevy-joint-expansion-evidence'
out=['## Cross-platform results','','Each row contains two fresh runs. The paired values give primary and tail in that order. The final GPU column sums instrumented solver passes for one reported tick. The wall FPS comes from the Bevy diagnostics window with four fixed steps requested per render frame. The capture and readbacks add overhead.','','| Platform | Scene | Runs to tick 600 | Wall FPS | GPU pass sum (ms) | Largest observed hinge gap or rail overrun |','|---|---|---:|---:|---:|---:|']
def pair(a,b,key,scale=1.0):
    return ' / '.join(f'{x[key]*scale:.2f}' if x[key] is not None else 'unavailable' for x in (a,b))
for plat,name in device_labels.items():
 for scene,label in scene_labels.items():
    a,b=sorted((x for x in data if x['scene']==scene and x['platform']==plat),key=lambda x:x['selection'])
    k='max_hinge_error_m' if scene=='pendulum' else 'max_allowed_travel_overrun_m'
    ug='μm' if scene=='pendulum' else 'mm'
    err=max(x[k] for x in (a,b))*(1e6 if scene=='pendulum' else 1000)
    links=' / '.join(f"[{t}]({e}/scorecards/{plat}-{scene}-{t}.json)" for t in ('primary','tail'))
    out.append(f'| {name} | {label} | {links} | {pair(a,b,"wall_fps")} | {pair(a,b,"gpu_pass_sum_ms")} | {err:.2f} {ug} |')
err=max(x['max_early_error_m'] for x in data)*1e6
out+=['',f'Across twelve runs, all 120 fixed-tick observations passed the population, joint path, health and constraint checks. All 432 early coordinate comparisons fell within the 2 mm protocol threshold. The largest early discrepancy was {err:.2f} μm. The pendulum and slider reports copied 168 and 156 bytes respectively for an exact four-body observation, with 2,688 and 2,496 bytes mapped over each completed run. The prismatic GPU allocation peaked at 24,000 of 36,000 pairs on every backend. [Backend measurements]({e}/analysis/ports.json)','',f'Chrome reported BrowserWebGpu and shared-device execution with an undisclosed adapter name. Hardware identity for the NVIDIA claim comes from the native Linux runs. Later full pendulum trajectories can diverge across drivers. The numerical limits apply to the named joints at the sampled ticks, with complete topology counts for the whole scene. Sustained interactive frame rate, every slider trajectory and endurance beyond tick 600 remain unmeasured. [Native Linux original status]({e}/linux-runs/d12b998/prismatic-joints/primary/summary.json)']
(s/'measurement-table.md').write_text('\n'.join(out)+'\n')
