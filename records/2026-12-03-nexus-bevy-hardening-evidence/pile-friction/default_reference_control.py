"""Grade independent direct Nexus executions against the original two-run default envelope."""

import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
reference = root.parents[1] / "2026-12-02-nexus-bevy-gallery-evidence/upstream-runs/box-pile"

def read(index):
    log = reference / f"repeat-{index:02}/combined.log"
    content = log.read_bytes()
    data = {}
    for line in content.decode().splitlines():
        if "NEXUS_MATCH " in line:
            row = json.loads(line.split("NEXUS_MATCH ",1)[1])
            if row["tick"] in [240, 600]:
                data[row["tick"]] = row["body_origin_bounds"]
    assert set(data) == {240,600}
    return hashlib.sha256(content).hexdigest(), data

samples = [read(i) for i in range(1,15)]
out = []
for repeat, (identity, points) in enumerate(samples[2:],start=3):
    misses = []
    scored = 0
    for tick, pairs in points.items():
        for extent, values in enumerate(pairs):
            for axis, position in enumerate(values):
                a,b = [r[1][tick][extent][axis] for r in samples[:2]]
                scored += 1
                over = max(min(a,b)-1.0-position, position-max(a,b)-1.0, 0.0)
                if over:
                    misses.append({"tick":tick,"extremum":["minimum","maximum"][extent],"axis":"xyz"[axis],
                                   "direct_m":position,"beyond_original_margin_m":over})
    out.append({"direct_run":repeat,"input_sha256":identity,"graded":scored,"outside":misses})

print(json.dumps({"original_reference_sha256":[s[0] for s in samples[:2]],"predeclared_margin_m":1.0,
                  "late_ticks":[240,600],"held_out_direct_runs":len(out),
                  "direct_runs_outside_original_envelope":sum(bool(r["outside"]) for r in out),
                  "scalar_misses":sum(len(r["outside"]) for r in out),
                  "largest_miss_m":max(m["beyond_original_margin_m"] for r in out for m in r["outside"]),
                  "results":out},indent=2))
