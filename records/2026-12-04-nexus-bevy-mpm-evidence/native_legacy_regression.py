#!/usr/bin/env python3
"""Run the fourteen previously published Nexus gallery routes on a native GPU."""

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path
import sys

from compare_mpm import bevy_report, number, vector, wrap
from native_mpm_matrix import assignments, identity, parse_list, positive, run, write_json


TERRAIN = (1, 2, 3, 15, 30, 60, 120, 240, 300, 600)
AUDIT = "nexus-bevy-integration-audit-2026-12-03/final-58b/native"
RIGID = "nexus-bevy-rigid-expansion-2026-12-03/native-runs-16593"
JOINTS = "nexus-bevy-joint-expansion-2026-12-03"
SHAPES = "nexus-bevy-interaction-terrain-2026-12-03"


@dataclass(frozen=True)
class Scene:
    ticks: tuple
    bodies: int
    colliders: int
    poses: int
    joint_counts: tuple = (0, 0, 0, 0)


SCENES = {
    "dynamic-insertion": Scene((1, 2, 3, 999, 1000), 50005, 50005, 4),
    "dynamic-insertion-2d": Scene((1, 2, 3, 799, 800), 20003, 20003, 4),
    "box-pile": Scene((1, 2, 60, 240, 600), 4001, 4001, 4),
    "pyramid": Scene((1, 2, 3, 20, 60, 120, 180, 240, 360, 480, 600), 42926, 42926, 4),
    "compound-colliders": Scene((1, 2, 3, 60, 120), 10005, 30005, 4),
    "compound-colliders-2d": Scene((1, 2, 3, 60, 120, 600), 4003, 12003, 4),
    "joint-lattice": Scene((1, 60, 120), 4096, 4096, 4, (8064, 0, 0, 0)),
    "joints": Scene((1, 60, 120, 300), 221, 221, 4, (162, 193, 26, 411)),
    "multibody-pendulum": Scene(TERRAIN, 21, 21, 4, (0, 20, 1, 26)),
    "prismatic-joints": Scene(TERRAIN, 132000, 132000, 4, (120000, 0, 0, 0)),
    "trimesh": Scene(TERRAIN, 14201, 14201, 4),
    "polyline": Scene(TERRAIN, 30001, 30001, 4),
    "dam-break": Scene((1, 60, 120, 240, 300, 600), 5, 5, 0),
    "sand-emitter": Scene((1, 11, 21, 1381, 1391), 5, 5, 0),
}


def expected_counts(scene, phase):
    spec = SCENES[scene]
    count = particles = 0
    if scene == "dynamic-insertion":
        count = min((phase + 1)//2 * 100, 50000) + 5
    elif scene == "dynamic-insertion-2d":
        count = min((phase + 1)//2 * 50, 20000) + 3
    elif scene == "dam-break":
        particles = 80000
    elif scene == "sand-emitter":
        particles = min(((phase - 1)//10 + 1)*1800, 250200)
    return [count or spec.bodies, count or spec.colliders, particles]


def validate_scene(scene, report):
    errors = []
    frames = report["checkpoints"]
    spec = SCENES[scene]
    positions = []
    for receipt in frames:
        tick = receipt["tick"]
        obs = receipt["observation"]
        bodies, colliders, particles = expected_counts(scene, tick)
        expected = {"active_bodies": bodies, "active_colliders": colliders, "particles": particles,
                    "impulse_joints": spec.joint_counts[0]}
        if "multibody_joints" in receipt:
            expected.update(zip(("multibody_joints", "multibodies", "multibody_dofs"), spec.joint_counts[1:]))
        if scene.startswith("dynamic-insertion"):
            expected.update(additions=bodies, removals=0)
        if any(receipt.get(field) != value for field, value in expected.items()):
            errors.append(f"tick {tick}: active-body, collider, particle, joint or insertion count mismatch")
        poses = obs.get("poses", [])
        if len(poses) != spec.poses or any(
            not (vector(p.get("translation"), 2) and number(p.get("angle"))
                 or vector(p.get("translation"), 3) and vector(p.get("rotation"), 4))
            for p in poses
        ):
            errors.append(f"tick {tick}: missing or non-finite selected body pose")
        positions.append([p.get("translation") for p in poses])
        if scene in ("trimesh", "polyline"):
            geometry = receipt.get("collision_geometry") or {}
            references = 601 if scene == "trimesh" else 7501
            if geometry.get("packed_shapes") != 6 or geometry.get("collider_references") != references:
                errors.append(f"tick {tick}: terrain geometry packing/reuse counters differ")
        if scene == "box-pile":
            mode = "coulomb" if tick == 1 else "simplified"
            if receipt.get("friction_model") != mode:
                errors.append(f"tick {tick}: Box pile friction transition differs")
            bounds = obs.get("body_origin_bounds")
            if (not isinstance(bounds, list) or len(bounds) != 2
                    or not all(vector(bound, 3) for bound in bounds) or min(bounds[0][2], bounds[1][2]) < -1e-6):
                errors.append(f"tick {tick}: invalid pile bounds or floor fall-through")
        if scene == "sand-emitter":
            rows = obs.get("particle_positions") or []
            if ([r.get("slot") for r in rows] != [0, particles - 1]
                    or any(not vector(r.get("translation"), 3) for r in rows)):
                errors.append(f"tick {tick}: invalid first/newest particle selection")
        if scene == "dam-break":
            surge = obs.get("surge") or {}
            extrema = (surge.get("minimum_x"), surge.get("maximum_x"))
            if (surge.get("particles") != particles or not all(map(number, extrema))
                    or not vector(surge.get("p99_bin"), 2) or not number(surge.get("bin_width"))):
                errors.append(f"tick {tick}: invalid surge receipt")
    if spec.poses and len(positions) > 1 and len({str(frame) for frame in positions}) == 1:
        errors.append("all selected positions are unchanged across checkpoints")
    if scene == "box-pile":
        interaction = report.get("interaction")
        if (not isinstance(interaction, dict)
                or any(interaction.get(field) != 0 for field in
                       ("pick_requests", "pick_completions", "pick_readback_bytes"))
                or "spring" not in interaction or interaction["spring"] is not None):
            errors.append("the no-input Box pile incurred grab work or lacked interaction diagnostics")
    return errors


def reference_path(scene, backend, mode):
    if scene in ("trimesh", "polyline"):
        if mode == "deterministic" and scene != "polyline":
            return None
        run_dir = "product-runs" if backend == "Metal" else "linux-runs"
        profile = "deterministic" if mode == "deterministic" else "full"
        return f"{SHAPES}/{run_dir}/e7480ac/{profile}/{scene}/summary.json"
    if scene in ("prismatic-joints", "multibody-pendulum") and mode == "ordinary":
        run_dir = "product-runs" if backend == "Metal" else "linux-runs"
        return f"{JOINTS}/{run_dir}/d12b998/{scene}/primary/summary.json"
    if backend != "Metal":
        return None
    if scene == "box-pile":
        # The ordinary archived 58b run predates the corrected first-tick
        # Coulomb phase. The 16593 control includes that phase but is deterministic.
        return f"{RIGID}/{scene}/summary.json" if mode == "deterministic" else None
    if mode == "ordinary":
        folder = RIGID if scene in ("pyramid", "compound-colliders-2d") else AUDIT
        return f"{folder}/{scene}/summary.json"
    return None


def orientation_delta(a, b):
    if not isinstance(a, list):
        return abs(wrap(a - b))
    n1, n2 = math.hypot(*a), math.hypot(*b)
    if not n1 or not n2:
        raise ValueError("zero-length rigid quaternion")
    a, b = [x/n1 for x in a], [x/n2 for x in b]
    difference = min(math.dist(a, b), math.dist(a, [-x for x in b]))
    return 4 * math.asin(min(1., difference / 2))


def compare_previous(scene, current, args):
    override = args.reference.get(scene)
    relative = reference_path(scene, args.backend, args.mode)
    path = override or (args.prior_root / relative if relative else None)
    result = {"status": "unmeasured", "matched": [], "limits": None}
    if not path or not path.is_file():
        result.update(reason="no earlier recorded receipt for this backend/mode",
                      candidate_path=str(path) if path else None)
        return result
    result["artifact"] = identity(path)
    try:
        earlier = bevy_report(json.loads(path.read_bytes()))
        if not earlier or not earlier.get("complete") or earlier.get("error") is not None:
            result["reason"] = "previous artifact has no complete report"
            return result
        device = lambda report: (report.get("diagnostics") or {}).get("device")
        if earlier.get("deterministic") is not current.get("deterministic") or device(earlier) != device(current):
            result.update(reason="different backend/adapter/solver mode",
                          earlier_device=device(earlier), current_device=device(current))
            return result
        previous_ticks = {cp["tick"]: cp for cp in earlier["checkpoints"]}
        for cp in current["checkpoints"]:
            tick = cp["tick"]
            past = previous_ticks.get(tick)
            if past is None:
                continue
            a, b = (row["observation"] for row in (past, cp))
            observed = {"tick": tick}
            fields = ("active_bodies", "active_colliders", "particles", "impulse_joints")
            observed["counts_match"] = all(cp.get(key) == past.get(key) for key in fields)
            if a["poses"] and len(a["poses"]) == len(b["poses"]) and all(
                p.get("name") == q.get("name") for p, q in zip(a["poses"], b["poses"])
            ):
                poses = list(zip(a["poses"], b["poses"]))
                observed["pose_pairs"] = len(poses)
                observed["max_position_delta"] = max(math.dist(p["translation"], q["translation"])
                                                     for p, q in poses)
                observed["max_angle_delta_rad"] = max(
                    orientation_delta(p.get("rotation", p.get("angle")), q.get("rotation", q.get("angle")))
                    for p, q in poses
                )
            if a.get("body_origin_bounds") and b.get("body_origin_bounds"):
                observed["max_origin_bound_delta"] = max(
                    math.dist(p, q) for p, q in zip(a["body_origin_bounds"], b["body_origin_bounds"])
                )
            if a.get("surge") and b.get("surge"):
                observed["surge_front_delta"] = abs(a["surge"]["maximum_x"] - b["surge"]["maximum_x"])
                x, y = a["surge"]["p99_bin"], b["surge"]["p99_bin"]
                observed["surge_p99_interval_separation"] = max(0., x[0]-y[1], y[0]-x[1])
            if a.get("particle_positions") and b.get("particle_positions"):
                old_slots = {row["slot"]: row["translation"] for row in a["particle_positions"]}
                new_slots = {row["slot"]: row["translation"] for row in b["particle_positions"]}
                if old_slots.keys() == new_slots.keys():
                    observed["max_particle_delta"] = max(
                        math.dist(old, new_slots[slot]) for slot, old in old_slots.items()
                    )
            result["matched"].append(observed)
        if result["matched"]:
            # The previously approved nondeterministic releases compared
            # multiple upstream repeats, not exact poses to one retained run.
            result["status"] = "observed"
            if any(not entry["counts_match"] for entry in result["matched"]):
                result["status"] = "fail"
            if args.mode == "deterministic" and scene in ("box-pile", "polyline"):
                tolerance = 1e-6
                result["limits"] = {"position_scene_units": tolerance, "angle_rad": tolerance}
                observed = result["matched"]
                if any("max_position_delta" not in row or "max_angle_delta_rad" not in row for row in observed):
                    result["status"] = "unmeasured"
                elif any(max(row["max_position_delta"], row["max_angle_delta_rad"],
                             row.get("max_origin_bound_delta", 0.)) > tolerance for row in observed):
                    result["status"] = "fail"
                elif result["status"] != "fail":
                    result["status"] = "pass"
        else:
            result["reason"] = "no common checkpoint ticks"
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as error:
        result.update(reason=f"could not interpret previous receipt: {error}", status="unmeasured")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--backend", choices=("Metal", "Vulkan"), required=True)
    parser.add_argument("--adapter", required=True)
    parser.add_argument("--hardware", required=True)
    parser.add_argument("--mode", choices=("ordinary", "deterministic"), default="ordinary")
    parser.add_argument("--scene", choices=SCENES, action="append")
    parser.add_argument("--scene-ticks", action="append", default=[])
    parser.add_argument("--scene-timeout", action="append", default=[])
    parser.add_argument("--timeout", type=positive, default=900.)
    parser.add_argument("--fixed-per-frame", type=int, default=4)
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    parser.add_argument("--env", action="append", default=[])
    parser.add_argument("--prior-root", type=Path, default=Path("/tmp"))
    parser.add_argument("--reference", action="append", default=[], metavar="SCENE=REPORT")
    args = parser.parse_args()
    try:
        args.scene = list(dict.fromkeys(args.scene or SCENES))
        args.scene_ticks = assignments(args.scene_ticks, "--scene-ticks", parse_list)
        args.scene_timeout = assignments(args.scene_timeout, "--scene-timeout", positive)
        args.reference = assignments(args.reference, "--reference", Path)
        args.env = assignments(args.env, "--env", str)
        if args.fixed_per_frame <= 0:
            raise ValueError("--fixed-per-frame must be positive")
        if not (args.scene_ticks.keys() | args.scene_timeout.keys() | args.reference.keys()) <= set(args.scene):
            raise ValueError("overrides must apply to selected cases")
    except ValueError as error:
        parser.error(str(error))
    args.out, args.bin_dir, args.cwd = (value.resolve() for value in (args.out, args.bin_dir, args.cwd))
    args.out.mkdir(parents=True, exist_ok=False)
    cases = []
    for scene in args.scene:
        # Native matrix supplies immutable process execution, identity and PNG checks.
        args.scene_ticks.setdefault(scene, list(SCENES[scene].ticks))
        data = run(scene, "on", args)
        current_passed = data["status"] == "pass"
        checks, history = [], None
        if current_passed:
            try:
                checks = validate_scene(scene, data["report"])
                history = compare_previous(scene, data["report"], args)
            except (ValueError, TypeError, KeyError, AttributeError) as error:
                checks = [f"could not interpret current scene-specific evidence: {error}"]
        case = {
            "scene": scene, "current": data["status"],
            "current_run": str(args.out / scene / "on" / "summary.json"),
            "current_errors": data["errors"] + checks, "prior_trajectory_comparison": history,
            "status": "fail" if not current_passed or checks or (history and history["status"] == "fail") else "pass",
        }
        if scene == "box-pile":
            case["live_grab"] = {"status": "unmeasured",
                "reason": "finite no-input control; requires independent actual-input hit/hold/release probe"}
        write_json(args.out / scene / "regression.json", case)
        print(f"{scene}: regression {case['status']}", flush=True)
        cases.append(case)
    failed = any(case["status"] != "pass" for case in cases)
    write_json(args.out / "summary.json", {
        "status": "fail" if failed else "pass",
        "scope": "prior route finite native behavior; retained receipts enter only as explicit control artifacts",
        "revision": args.revision, "backend": args.backend, "hardware": args.hardware,
        "mode": args.mode, "cases": cases,
    })
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
