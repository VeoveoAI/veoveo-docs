"""Compare one Bevy gallery run with independent executions of the upstream scene."""
import argparse
import hashlib
import json
import math
from pathlib import Path

SCENES = {
    "dynamic-insertion": ("dynamic-insertion", [1, 2, 3, 999, 1000]),
    "box-pile": ("Box pile (4k)", [1, 60, 240, 600]),
    "joints": ("joints-multibody", [1, 60, 120, 300]),
    "joints-revolute": ("joints-revolute-limit", [1, 60, 120, 300]),
    "dam-break": ("dam-break-2d", [1, 60, 120, 240, 300, 600]),
    "sand-emitter": ("sand-emitter", [1, 11, 21, 1381, 1391]),
    "joint-lattice": ("Joint lattice 64x64 (4k)", [1, 60, 120]),
}


def sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def add(a, b):
    return [x + y for x, y in zip(a, b, strict=True)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]]


def relative_rotation(parent, child):
    # Quaternion conjugate(parent) times child; inputs are unit xyzw rotations.
    u = [-v for v in parent[:3]]
    v = child[:3]
    vector = add(add([parent[3]*x for x in v], [child[3]*x for x in u]), cross(u, v))
    q = [*vector, parent[3]*child[3] - dot(u, v)]
    length = math.sqrt(dot(q, q))
    return [x/length for x in q]


def rotation_distance(a, b):
    cosine = abs(dot(a, b)) / math.sqrt(dot(a, a)*dot(b, b))
    return 2*math.acos(max(0.0, min(1.0, cosine)))


def rotate(q, v):
    u = q[:3]
    uv = cross(u, v)
    return add(v, [2*x for x in add([q[3]*k for k in uv], cross(u, uv))])


def joint_metrics(poses):
    by_name = {p["name"]: p for p in poses}
    base, slider = (by_name[k] for k in ("actuated prismatic base", "actuated prismatic first link"))
    axis = rotate(base["rotation"], [2**-0.5, 2**-0.5, 0])
    pivot = add(base["translation"], rotate(base["rotation"], [0, 0, 2]))
    delta = sub(slider["translation"], pivot)
    axial = dot(delta, axis)
    perpendicular = math.dist(delta, [axial*x for x in axis])
    base, link = (by_name[k] for k in ("limited spherical base", "limited spherical first link"))
    anchor = add(link["translation"], rotate(link["rotation"], [0, 0, -3]))
    return axial, perpendicular, math.dist(anchor, base["translation"]), relative_rotation(base["rotation"], link["rotation"])


def revolute_metrics(parent, child, local_parent, local_child):
    qa = parent["rotation"]
    qb = child["rotation"]
    # Z and W of the relative rotation conjugate(qa) * qb.
    z = qa[3]*qb[2] - qa[2]*qb[3] - qa[0]*qb[1] + qa[1]*qb[0]
    w = dot(qa, qb)
    angle = (2*math.atan2(z, w) + math.pi) % math.tau - math.pi
    a = add(parent["translation"], rotate(qa, local_parent))
    b = add(child["translation"], rotate(qb, local_child))
    return angle, math.dist(a, b)


def center_separation(poses):
    def anchor(p, local_y):
        a = p["angle"]
        return add(p["translation"], [-local_y*math.sin(a), local_y*math.cos(a)])
    return math.dist(anchor(poses["center lower"], 0.5), anchor(poses["center upper"], -0.5))


def source_file(path):
    raw = path.read_bytes()
    return {"name": path.name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def reference(path, name, ticks):
    rows = {}
    for line in path.read_text(errors="replace").splitlines():
        _, prefix, payload = line.partition("NEXUS_MATCH ")
        if prefix:
            sample = json.loads(payload)
            if sample["scenario"] == name:
                t = sample["tick"]
                if t in rows:
                    raise ValueError(f"{path} duplicate tick {t}")
                rows[t] = sample
    if sorted(rows) != ticks:
        raise ValueError(f"{path} expected {ticks}, received {sorted(rows)}")
    return rows


def observations(tick, scene, port, refs):
    rows = []
    o = port["observation"]
    if o["tick"] != tick or o.get("first_invalid_tick") is not None or o.get("missing") or o.get("discarded"):
        raise ValueError(f"unusable physical observation at tick {tick}")

    def metric(name, value, samples, margin):
        if not all(math.isfinite(x) for x in [value, *samples]):
            raise ValueError(f"nonfinite {name}")
        lo, hi = min(samples), max(samples)
        item = {"quantity": name, "upstream": samples, "upstream_range": [lo, hi], "bevy": value}
        if margin is not None:
            lower, upper = lo - margin, hi + margin
            item.update(margin=margin, accepted=[lower, upper], passed=lower <= value <= upper)
        rows.append(item)

    def position(key, value, samples, margin):
        for i, coordinate in enumerate("xyz"[:len(value)]):
            metric(f"{key}.{coordinate}_m", value[i], [p[i] for p in samples], margin)

    for key in ("active_bodies", "particles", "impulse_joints", "multibodies", "multibody_dofs", "gpu_rigid_impulse_joints"):
        if all(key in r for r in refs):
            metric(key, port[key], [r[key] for r in refs], 0)
    # Independently check authored invariants as well as measured reference counts.
    expected = {
        "dynamic-insertion": {"active_bodies": 5 + min(50_000, 100 * ((tick + 1) // 2))},
        "box-pile": {"active_bodies": 4001},
        "joints": {"active_bodies": 221, "impulse_joints": 162, "multibody_joints": 193},
        "joints-revolute": {"active_bodies": 221, "impulse_joints": 162, "multibody_joints": 193},
        "dam-break": {"active_bodies": 5, "particles": 80_000},
        "sand-emitter": {"active_bodies": 5, "particles": min(139, (tick-1)//10 + 1)*1800},
        "joint-lattice": {"active_bodies": 4096, "gpu_rigid_impulse_joints": 8064},
    }[scene]
    for key, target in expected.items():
        rows.append({"quantity": "authored." + key, "expected": target, "bevy": port[key], "passed": port[key] == target})
    if scene in ("dynamic-insertion", "box-pile"):
        names = (["emitted-0", "emitted-1", "emitted-2", "emitted-3"] if scene == "dynamic-insertion"
                 else ["211", "1411", "2611", "3811"])
        margin = 0.001 if (tick <= 3 if scene == "dynamic-insertion" else tick == 1) else None
        ref_poses = [{p["identity"]: p["translation"] for p in r["poses"]} for r in refs]
        for name, pose in zip(names, o["poses"], strict=True):
            position(name, pose["translation"], [r[name] for r in ref_poses], margin)
        if scene == "box-pile":
            for i, bound in enumerate(("minimum", "maximum")):
                position(bound, o["body_origin_bounds"][i], [r["body_origin_bounds"][i] for r in refs],
                         None if tick == 1 else 1.0)
    elif scene == "joints":
        axial, perp, anchor, orientation = joint_metrics(o["poses"])
        metric("prismatic.travel_m", axial, [r["slider"]["axial_m"] for r in refs], 0.02)
        metric("prismatic.perpendicular_m", perp, [r["slider"]["perpendicular_m"] for r in refs], 0.02)
        metric("spherical.anchor_separation_m", anchor, [r["spherical"]["anchor_error_m"] for r in refs], 0.02)
        upstream_rotations = [r["spherical"]["relative_rotation"] for r in refs]
        rows.append({"quantity": "spherical.relative_rotation_xyzw", "bevy": orientation,
                     "upstream": upstream_rotations,
                     "distance_to_each_reference_rad": [rotation_distance(orientation, q) for q in upstream_rotations]})
        # This particular spherical joint sets limits on LinX and LinY.
        # The signed angle of the actual limited revolute assembly is a separate probe.
    elif scene == "joints-revolute":
        by_name = {p["name"]: p for p in o["poses"]}
        base, first, second = (by_name["limited revolute " + key] for key in ("base", "first platform", "second platform"))
        for key, parent, child in (("first_joint", base, first), ("second_joint", first, second)):
            rj = [r[key] for r in refs]
            anchors = [(r["anchor_parent_local"], r["anchor_child_local"]) for r in rj]
            if any(a != anchors[0] for a in anchors) or any(r["limits_rad"] != [-0.2, 0.2] for r in rj):
                raise ValueError("upstream revolute joint configuration changed")
            angle, distance = revolute_metrics(parent, child, *anchors[0])
            metric(key + ".signed_local_z_rad", angle, [r["signed_local_z_rad"] for r in rj], 0.02)
            metric(key + ".anchor_separation_m", distance, [r["anchor_separation_m"] for r in rj], 0.02)
    elif scene == "joint-lattice":
        poses = {p["name"]: p for p in o["poses"]}
        ref_poses = [{p["identity"]: p for p in r["poses"]} for r in refs]
        for pin in ("left pin", "right pin"):
            position(pin, poses[pin]["translation"], [p[pin]["translation"] for p in ref_poses], 0.0001)
        metric("center.weld_separation_m", center_separation(poses), [r["center_weld"]["separation_m"] for r in refs], 0.02)
    elif scene == "dam-break":
        surge = o["surge"]
        metric("histogram_particles", surge["particles"], [r["particles"] for r in refs], 0)
        # The port reports an interval containing the percentile. Test the shortest distance
        # between that interval and the upstream range against one cell.
        samples = [r["x_p99"] for r in refs]
        lo, hi = surge["p99_bin"]
        if not (0 < hi - lo <= 0.05001 and math.isclose(surge["bin_width"], 0.05, abs_tol=1e-6)):
            raise ValueError(f"unexpected histogram resolution {lo}, {hi}")
        lower, upper = min(samples), max(samples)
        if not all(map(math.isfinite, [*samples, lo, hi])):
            raise ValueError("nonfinite surge measurement")
        gap = max(0.0, lower - hi, lo - upper)
        rows.append({"quantity": "surge.x_p99_m", "bevy_interval": [lo, hi], "upstream": samples,
                     "upstream_range": [lower, upper], "margin": 0.2, "accepted": [lower - 0.2, upper + 0.2],
                     "interval_distance_m": gap, "passed": gap <= 0.2})
        metric("surge.maximum_x_m", surge["maximum_x"], [r["position_bounds"][1][0] for r in refs], None)
    elif scene == "sand-emitter":
        expected_slots = [0, port["particles"] - 1]
        actual = o["particle_positions"]
        if [p["slot"] for p in actual] != expected_slots:
            raise ValueError(f"wrong Bevy particle slots at {tick}")
        for i, slot in enumerate(expected_slots):
            if any(r["particle_positions"][i]["slot"] != slot for r in refs):
                raise ValueError(f"wrong upstream particle slot at {tick}")
            # Check early free flight of both particles. At the final emission, the new
            # particle starts at the emitter height while slot zero has already contacted the floor.
            free = tick in (1, 11, 21) or (i == 1 and tick == 1381)
            position(f"particle[{slot}]", actual[i]["translation"],
                     [r["particle_positions"][i]["translation"] for r in refs], 0.001 if free else None)
    return {"tick": tick, "physics_readback_bytes": o["readback_bytes"],
            "upstream_logical_readback_bytes": [r.get("logical_readback_bytes") for r in refs], "quantities": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=list(SCENES), required=True)
    parser.add_argument("--upstream", type=Path, nargs="+", required=True)
    parser.add_argument("--port", type=Path, required=True)
    parser.add_argument("--platform", choices=["native", "chrome"], required=True)
    args = parser.parse_args()
    if len(set(p.resolve() for p in args.upstream)) < 2:
        raise ValueError("at least two independent upstream executions are required")
    name, ticks = SCENES[args.scene]
    refs = [reference(p, name, ticks) for p in args.upstream]
    data = json.loads(args.port.read_text())
    run = data.get("report") or data.get("status") or data
    if (run.get("error") or data.get("validation_errors") or data.get("assertion_failures")
            or data.get("pass") is False or not run["complete"] or not run["shared_device"]):
        raise ValueError("incomplete, unvalidated or failed port run")
    points = run["checkpoints"]
    if [p["tick"] for p in points] != ticks or run["submitted_tick"] != ticks[-1]:
        raise ValueError(f"unexpected checkpoints or final tick for {args.port}")
    comparisons = [observations(p["tick"], args.scene, p, [r[p["tick"]] for r in refs]) for p in points]
    graded = [m for c in comparisons for m in c["quantities"] if "passed" in m]
    errors = sum(not m["passed"] for m in graded)
    output = {"scene": args.scene, "platform": args.platform, "reference_inputs": [source_file(p) for p in args.upstream],
              "port_input": source_file(args.port), "checked_scalars": len(graded), "out_of_tolerance": errors,
              "mapped_readback_bytes": run["mapped_readback_bytes"], "checkpoints": comparisons}
    print(json.dumps(output, indent=2, allow_nan=False))
    return int(errors != 0)


if __name__ == "__main__":
    raise SystemExit(main())
