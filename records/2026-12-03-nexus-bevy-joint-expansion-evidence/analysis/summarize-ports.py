"""Summarize the checked observations per device without mixing independent executions."""
import json
from pathlib import Path
s=Path(__file__).resolve().parent
out=[]
for p in sorted((s/'scorecards').glob('*.json')):
    if p.name.split('-')[0] not in {'linux','metal','webgpu'}:continue
    j=json.loads(p.read_text());r=json.loads(Path(j['port']['file']).read_text());app=r.get('report') or r.get('status') or r.get('final') or r
    o=app['observation'];diagnostics=app['diagnostics'];timings=diagnostics['physics'].get('gpu_solver_sample') or {};h=j['largest_absolute_by_metric'];
    out.append(dict(platform=j['platform'],scene=j['scene'],selection=j['selection'],device=j['device'],errors=j['errors'],last_tick=app['submitted_tick'],counts=j['checks'][-1]['counts'],coordinates=j['checked_early_coordinates'],max_early_error_m=j['worst_early_distance_outside_reference_m'],exact=j['all_three_binary32_equal'],max_hinge_error_m=(h.get('hinge_anchor_error_m') or [None])[0],max_cross_axis_m=(h.get('perpendicular_error_m') or [None])[0],max_allowed_travel_overrun_m=(h.get('outside_travel_m') or [None])[0],min_tip_y_or_slider_travel_m=j['minimum_tip_y_or_slider_travel_m'][0],peak_pairs=o['peak_collision_pairs'],effective_pair_capacity=o['collision_pair_capacity'],exact_bytes=o['readback_bytes'],mapped_bytes=app.get('mapped_readback_bytes'),wall_fps=diagnostics['bevy'].get('wall_fps'),gpu_tick=timings.get('tick'),gpu_pass_sum_ms=timings.get('pass_sum_ms'),gpu_passes=timings.get('pass_count'),gpu_unavailable=timings.get('unavailable'),elapsed_s=r.get('elapsed_s',r.get('elapsed_ms',0)/1000),report_source=j['port']))
print(json.dumps(out,indent=2,allow_nan=False))
