"""Compare matched wet, dry and optional repeat dry independent consumer receipts."""

import argparse
import json
import math
from pathlib import Path


def load(path):
    marker = "EXTERNAL_EROSION "
    rows = [json.loads(line.split(marker, 1)[1]) for line in path.read_text().splitlines() if marker in line]
    if [row["tick"] for row in rows] != [1, 61, 63, 180, 300]:
        raise ValueError(f"incomplete checkpoints in {path}")
    return rows


def compare(a, b):
    def tracers(row):
        return {p["name"]: p for p in row["particle_samples"] if p["name"].startswith("sand-")}

    a_points, b_points = tracers(a), tracers(b)
    if a_points.keys() != b_points.keys() or len(a_points) != 2:
        raise ValueError("expected the jet and outer dry-sand witness in each run")
    displacement = {}
    for name, pa in a_points.items():
        pb = b_points[name]
        if pa["slot"] != pb["slot"]:
            raise ValueError(f"mismatched particle identities for {name}")
        displacement[name] = math.dist(pa["translation"], pb["translation"])
    region = lambda row: next(r for r in row["regions"] if r["name"] == "dry-sand")
    ra, rb = region(a), region(b)
    if ra["finite_count"] != rb["finite_count"] or ra["finite_count"] != a["sand"]:
        raise ValueError("dry-sand population differs between runs")
    return {
        "tracer_distances_m": displacement,
        "difference_in_dry_sand_above_8m": ra["below_plane"] - rb["below_plane"],
        "dry_population": a["sand"],
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("wet", type=Path)
    cli.add_argument("dry", type=Path)
    cli.add_argument("dry_repeat", type=Path, nargs="?")
    args = cli.parse_args()
    wet, dry = load(args.wet), load(args.dry)
    repeat = load(args.dry_repeat) if args.dry_repeat else None
    results = []
    for i, (w, d) in enumerate(zip(wet, dry, strict=True)):
        if d["water"] != 0 or w["water"] != ((w["tick"] + 2) // 3) * 242:
            raise ValueError("injection control does not match its label")
        if d["device"] != w["device"] or not w["device"]:
            raise ValueError("hardware identity missing or different")
        result = {"tick": w["tick"], "wet_minus_dry": compare(w, d)}
        if repeat:
            r = repeat[i]
            if r["device"] != d["device"] or r["water"] != 0:
                raise ValueError("dry repeat differs in hardware or input")
            noise = compare(d, r)
            result["dry_repeat_difference"] = noise
            name = "sand-under-jet"
            result["jet_effect_above_dry_repeat_and_quarter_cell"] = (
                result["wet_minus_dry"]["tracer_distances_m"][name]
                > max(0.15, 2 * noise["tracer_distances_m"][name])
            )
        results.append(result)
    print(json.dumps(results, indent=2, allow_nan=False))
