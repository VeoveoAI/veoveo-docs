"""Compare the independent solver and the Bevy Box pile on the same Chrome backend."""
from pathlib import Path
import hashlib
import json
import math

evidence = Path(__file__).resolve().parents[1]
out = evidence / "pile-variation" / "controlled"
solver_file = out / "browser-solver" / "status.json"
bevy_file = evidence / "full-chrome" / "box-pile-deterministic" / "summary.json"
solver = json.loads(solver_file.read_text())
bevy = json.loads(bevy_file.read_text())["status"]
assert solver["complete"] and not solver["error"] and solver["completed_tick"] == 600
assert bevy["complete"] and not bevy.get("error")
ticks = [1, 60, 240, 600]
identities = ["211", "1411", "2611", "3811"]
assert [p["tick"] for p in solver["checkpoints"]] == ticks
assert [p["tick"] for p in bevy["checkpoints"]] == ticks

def subtract(values, reference):
    return [x - y for x, y in zip(values, reference, strict=True)]

def largest(rows):
    return max(abs(value) for row in rows for value in row)

def rotation_error(q1, q2):
    # Quaternions q and -q describe the same spatial orientation.
    norm = math.sqrt(sum(v*v for v in q1) * sum(v*v for v in q2))
    cosine = abs(sum(a*b for a, b in zip(q1, q2, strict=True)) / norm)
    return 2 * math.acos(min(1.0, cosine))

points = []
for reference, app in zip(solver["checkpoints"], bevy["checkpoints"], strict=True):
    receipt = app["observation"]
    assert reference["active_bodies"] == app["active_bodies"] == 4001
    assert reference["pair_capacity"] == receipt["collision_pair_capacity"] == 130000
    assert reference["color_budget"] == 63 and reference["deterministic"]
    assert reference["coloring_converged"] and reference["pair_overflow"] == 0
    assert not receipt["missing"] and receipt["first_invalid_tick"] is None
    assert [p["identity"] for p in reference["poses"]] == identities
    bounds = [subtract(b, a) for a, b in zip(reference["body_origin_bounds"], receipt["body_origin_bounds"], strict=True)]
    translations = []
    angles = []
    for a, b in zip(reference["poses"], receipt["poses"], strict=True):
        translations.append(subtract(b["translation"], a["translation"]))
        angles.append(rotation_error(a["rotation"], b["rotation"]))
    points.append({
        "tick": app["tick"],
        "bound_differences_m": bounds,
        "translation_differences_m": translations,
        "max_bound_abs_m": largest(bounds),
        "max_translation_abs_m": largest(translations),
        "relative_orientation_angles_rad": angles,
        "upstream_pair_candidates": reference["pair_candidates"],
        "bevy_pair_candidates": receipt["collision_pairs"],
        "upstream_logical_bytes": reference["logical_readback_bytes"],
        "bevy_mapped_bytes": receipt["readback_bytes"],
    })

def file_identity(path):
    data = path.read_bytes()
    return {"path": str(path.relative_to(evidence)), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}

result = {
    "basis": "Chrome WebGPU on the same host. Same authored subjects and deterministic reservations. Upstream compute-only build includes the documented shader portability changes.",
    "inputs": [file_identity(solver_file), file_identity(bevy_file)],
    "subject_order": identities,
    "checkpoints": points,
}
(out / "same-browser-comparison.json").write_text(json.dumps(result, indent=2) + "\n")
