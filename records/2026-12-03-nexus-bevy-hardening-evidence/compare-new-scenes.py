"""Compare exact public gallery observations with two independently launched Dimforge runs."""

import argparse
import hashlib
import json
import math
from pathlib import Path


def identity(path):
    raw = path.read_bytes()
    return {"file": path.name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_port(path, ticks):
    data = json.loads(path.read_text())
    run = data.get("report") or data.get("status") or data
    require(not data.get("validation_errors") and not data.get("assertion_failures")
            and data.get("pass") is not False, f"{path}: failed launch")
    require(run["complete"] and not run.get("error") and run["shared_device"]
            and run["submitted_tick"] == ticks[-1], f"{path}: incomplete execution")
    points = run["checkpoints"]
    require([p["tick"] for p in points] == ticks, f"{path}: checkpoint ticks")
    for p in points:
        sample = p["observation"]
        require(sample["tick"] == p["tick"] and sample["first_invalid_tick"] is None
                and not sample.get("invalid_reason") and not sample.get("discarded")
                and not sample["missing"], f"{path}: invalid sample {p['tick']}")
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", required=True, choices=["planar", "compound"])
    parser.add_argument("--port", type=Path, required=True)
    parser.add_argument("--walls", type=Path, required=True)
    parser.add_argument("--reference", type=Path, nargs=2, required=True)
    args = parser.parse_args()
    planar = args.scene == "planar"
    ticks = [1, 2, 3, 799, 800] if planar else [1, 2, 3, 60, 120]
    counts = [53, 53, 103, 20_003, 20_003] if planar else [10_005] * 5
    names = {"emitted-0", "emitted-1", "emitted-25", "emitted-49"} if planar else {
        "U-bottom", "U-above", "U-middle", "U-top"}
    walls = {"floor", "right-wall", "left-wall"} if planar else {
        "floor", "east-wall", "west-wall", "north-wall"}
    dim = 2 if planar else 3
    port = read_port(args.port, ticks)
    wall_data = json.loads(args.walls.read_text())
    wall_run = wall_data.get("report") or wall_data.get("status") or wall_data
    wall_ticks = [p["tick"] for p in wall_run["checkpoints"]]
    require(wall_ticks and all(t in ticks for t in wall_ticks), "unmatched wall tick")
    wall_points = read_port(args.walls, wall_ticks)
    require(len(set(p.resolve() for p in args.reference)) == 2, "two independent inputs required")
    inputs = [json.loads(p.read_text()) for p in args.reference]
    for source in inputs:
        require(not source["validation_errors"] and source["exit_code"] == 0
                and [p["tick"] for p in source["receipts"]] == ticks, "incomplete direct run")
    require(inputs[0]["started_utc"] != inputs[1]["started_utc"], "duplicate direct run")
    comparisons = []
    failures = []
    graded = 0
    max_difference = 0
    origin = [0.0] * dim

    for wall in wall_points:
        p = wall["observation"]["poses"]
        require({r["name"] for r in p} == walls and len(p) == len(walls), "incorrect wall selection")
        for r in p:
            if r["translation"] != origin:
                failures.append([wall["tick"], r["name"], "fixed wall origin", r["translation"]])

    for index, point in enumerate(port):
        tick = point["tick"]
        expected_bodies = counts[index]
        expected_colliders = expected_bodies if planar else 30_005
        references = [s["receipts"][index] for s in inputs]
        if ([point["active_bodies"], point["active_colliders"]] != [expected_bodies, expected_colliders]
                or any([r["bodies"], r["colliders"]] != [expected_bodies, expected_colliders] for r in references)):
            failures.append([tick, "population", expected_bodies, expected_colliders])
        if not planar:
            require(point["observation"]["collision_pair_capacity"] == 280_000, "compound pair capacity")
        observed = {r["name"]: r for r in point["observation"]["poses"]}
        require(set(observed) == names and len(point["observation"]["poses"]) == 4, "missing port subjects")
        direct = [{r["name"]: r for r in sample["subjects"]} for sample in references]
        for by_name in direct:
            require(set(by_name) == names.union(walls if planar else set()), "missing direct subjects")
            if planar:
                require(all(by_name[w]["translation"] == origin for w in walls), "direct wall origin")
            else:
                for n in names:
                    offsets = sorted(by_name[n]["local_offsets"])
                    require(offsets == [[-2.0, 2.0, 0.0], [0.0, 0.0, 0.0], [2.0, 2.0, 0.0]], "upstream U offsets")
        detail = {}
        for name in sorted(names):
            free = tick <= 3 or (not planar and name in {"U-middle", "U-top"})
            pos = observed[name]["translation"]
            upstream = [r[name]["translation"] for r in direct]
            require(all(len(v) == dim and all(math.isfinite(x) for x in v) for v in [pos, *upstream]), "invalid pose")
            delta = [max(min(a,b)-actual, actual-max(a,b), 0.0)
                     for actual,a,b in zip(pos,*upstream,strict=True)]
            if free:
                graded += dim
                max_difference = max(max_difference, *delta)
                if max(delta) > 0.001:
                    failures.append([tick,name,"free flight",delta])
            if planar:
                require(observed[name]["created_tick"] == 1, "wrong first incarnation")
            detail[name] = {"graded_free_flight":free,"port_m":pos,"direct_m":upstream,"outside_range_m":delta}
            if not planar:
                q = observed[name]["rotation"]
                require(len(q) == 4 and all(math.isfinite(x) for x in q) and abs(sum(x*x for x in q)-1)<0.001,"non-unit orientation")
                detail[name]["port_rotation_xyzw"] = q
        comparisons.append({"tick":tick,"bodies":point["active_bodies"],"colliders":point["active_colliders"],
                            "mapped_sample_bytes":point["observation"]["readback_bytes"],"subjects":detail})
    print(json.dumps({"scene":args.scene,"inputs":[identity(p) for p in [args.port,args.walls,*args.reference]],
                      "wall_ticks":wall_ticks,"fixed_origin_names":sorted(walls),"margin_m":0.001,
                      "graded_translation_coordinates":graded,"largest_distance_outside_reference_range_m":max_difference,
                      "checks":comparisons,"failed":failures}, indent=2,allow_nan=False))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
