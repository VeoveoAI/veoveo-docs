"""Display ranges of observed per-run quantiles without pooling distinct process executions."""
import argparse
import collections
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('report', type=Path, nargs='+')
args = parser.parse_args()
groups = collections.defaultdict(list)
for path in args.report:
    data = json.loads(path.read_text())
    for trial in data['trials']:
        if trial['sampling'] != 'cpu' or trial['measurements']['paused'].get('requested_render_frames'):
            continue
        if '-paused-' in trial['id']:
            continue
        key = tuple(trial[k] for k in ('platform','threading','profile','camera','culling'))
        groups[key].append(trial)

def ranges(rows, metric):
    entries = [r['measurements']['metrics'].get(metric, {}) for r in rows]
    entries = [x for x in entries if isinstance(x,dict) and x.get('samples')]
    if not entries:
        return None
    return {k:[min(x[k] for x in entries),max(x[k] for x in entries)]
            for k in ['samples','median_ms','p95_ms']}

measures = ['solver_step_per_tick','apply_minus_solver_per_tick','main_frame_schedule',
            'main_frame_start_interval','render_extract_commands_to_post_cleanup',
            'mesh_pose_preparation_and_encoding','group_encode_submit','group_post_submit_completion_wait']
summary = []
for key, rows in sorted(groups.items()):
    item = dict(zip(('platform','threading','profile','camera','culling'),key))
    item['trial_ids'] = [r['id'] for r in rows]
    item['quantile_ranges'] = {m:ranges(rows,m) for m in measures}
    summary.append(item)
print(json.dumps({'method':'Range of each per-execution quantile; milliseconds. Each process is a separate measurement.', 'groups':summary}, indent=2))
