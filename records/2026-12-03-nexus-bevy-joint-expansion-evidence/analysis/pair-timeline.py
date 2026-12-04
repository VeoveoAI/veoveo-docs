"""Extract excursions and allocation history from the independent every-tick GPU probe."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent
src = root/'reference-runs/pairs-direct/raw-pair-rows.txt'
rows = [json.loads(line.removeprefix('NEXUS_JOINT_PAIR_PEAK ')) for line in src.read_text().splitlines()]
assert [r['tick'] for r in rows] == list(range(1, 601))
changes = [r for i,r in enumerate(rows) if i == 0 or r['allocation'] != rows[i-1]['allocation']]
peak = max(r['gpu_pairs'] for r in rows)
result = {'count':len(rows),'max_gpu_pairs':peak,'first_nonzero':next(r for r in rows if r['gpu_pairs']),'first_above_4096':next(r for r in rows if r['gpu_pairs']>4096),'ticks_at_peak':[r['tick'] for r in rows if r['gpu_pairs']==peak],'allocation_changes':changes,'maximum_feedback':max(r['feedback'] for r in rows),'last':rows[-1]}
assert peak==24000 and result['first_above_4096']['tick']==85 and changes[-1]['allocation']==36000
(root/'scorecards/pair-timeline.json').write_text(json.dumps(result,indent=2)+'\n')
