"""Verify the original direct and corrected Bevy browser samples after binary32 rounding."""

import hashlib
import json
import struct
from pathlib import Path

root = Path(__file__).resolve().parent
paths = [root / arm / "chrome-run.json" for arm in ("direct-coulomb-tick2", "friction-dec015")]
runs = [json.loads(p.read_text()) for p in paths]
assert runs[0]["chrome"] == runs[1]["chrome"] and runs[0]["targetId"] == runs[1]["targetId"]
rows = []
for run in runs:
    assert run["final"]["complete"] and not run["final"]["error"]
    assert [p["tick"] for p in run["final"]["checkpoints"]] == [1, 2, 60, 240, 600]

def words(point):
    values = [v for corner in point["body_origin_bounds"] for v in corner]
    for p in point["poses"]:
        values.extend(p["translation"])
        values.extend(p["rotation"])
    return struct.pack("<34f", *values)

for direct, bevy in zip(*(r["final"]["checkpoints"] for r in runs), strict=True):
    sample = bevy["observation"]
    assert direct["tick"] == bevy["tick"] == sample["tick"]
    assert [x["gpu_slot"] for x in direct["poses"]] == [211, 1411, 2611, 3811]
    assert not direct["pair_overflow"] and direct["coloring_converged"]
    assert not sample["missing"] and not sample["discarded"] and sample["first_invalid_tick"] is None
    lhs, rhs = words(direct), words(sample)
    assert lhs == rhs and direct["pair_candidates"] == sample["collision_pairs"]
    rows.append({"tick":direct["tick"], "pairs":direct["pair_candidates"], "binary32_words":34,
                 "little_endian_sha256":hashlib.sha256(lhs).hexdigest()})

print(json.dumps({"sources":{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  "ordering":"bounds[min xyz, max xyz], then selected slot order [translation xyz, quaternion xyzw]",
                  "direct_slots":[211,1411,2611,3811],"results":rows}, indent=2))
