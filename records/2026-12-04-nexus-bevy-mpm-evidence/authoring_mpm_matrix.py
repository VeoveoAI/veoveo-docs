#!/usr/bin/env python3
"""Score the two disposable CPU-only sealed-input witness executables.

Direct reference readback independently establishes observed GPU group counts.
Launch points come from the pinned upstream callback formula, not post-step
particle positions. This runner never invokes the renderer or solver.
"""

import argparse
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import time

from compare_mpm import EMITTERS, SCENES, vector
from direct_mpm_matrix import DRY, WITNESSES, expected_live
from native_mpm_matrix import finite_json, identity, write_json


MARKER = b"NEXUS_MPM_AUTHORING "
DONE = b"NEXUS_MPM_AUTHORING_DONE "
SOURCE = "2a9cccc4e900897e6561ffd8358ed2ab526604e7"
# Source model variants in upstream solver/particle_model.rs. Group IDs below
# remain independent, including same material across many visual groups.
MODELS = {
    "cantilever-beam-2d": 1, "cantilever-beam": 1,
    "sand-2d": 2, "sand": 2, "sand-emitter-2d": 2, "sand-emitter": 2,
    "elasticity": 0, "elastic-cut-2d": 0, "elastic-cut": 0,
    "dam-break": 4, "cohesion-sweep": 2, "snowballs": 5,
    "snow": 5, "hourglass": 2, "heightfield": 2, "erosion": 2, "jelly-drop": 1,
}


def f32(value):
    return struct.unpack("<f", struct.pack("<f", value))[0]


def checkpoints(scene, cap):
    ticks = [1, 60, 180, 300] if scene in ("hourglass", "erosion") else [1, 60, 180]
    if cap and scene in EMITTERS:
        every, batch, limit = EMITTERS[scene]
        bulk = (limit + batch - 1)//batch
        ticks.extend([1 + (bulk-1)*every, 1 + bulk*every])
    return ticks


def prior_expected_batches(scene, tick):
    spec = WITNESSES[scene]
    initial = [spec.particles] if tick == 1 and spec.particles else []
    if scene not in EMITTERS:
        return initial
    every, batch, cap = EMITTERS[scene]
    advance = tick - 1
    return initial + ([batch] if advance % every == 0 and advance//every * batch < cap else [])


def formula(scene, t):
    """Evaluate the registered c46 parent upstream's exact pre-step constants."""
    if scene == "sand-emitter-2d":
        center = [f32(40. + f32(30. * f32(math.sin(f32(t*f32(.9)))))), 55.]
        spacing, left, right = f32(.1), [-60, -10], [59, 9]
        velocity, friction = [0., -12.], 1.
    elif scene == "sand-emitter":
        angle = f32(t*1.5)
        center = [f32(10. * f32(math.cos(angle))), 40., f32(10. * f32(math.sin(angle)))]
        spacing, left, right = .5, [-15, -1, -15], [14, 0, 14]
        velocity, friction = [0., -8., 0.], 1.
    else:
        center = [f32(8. * f32(math.sin(f32(t*f32(1.35))))), 26., 4.]
        spacing, left, right = f32(.3), [-5, 0, -5], [5, 1, 5]
        velocity, friction = [0., -14., 0.], f32(.05)
    points = [[f32(c + f32(i*spacing)) for c, i in zip(center, end)] for end in (left, right)]
    return center, points, velocity, friction


def parse_log(log):
    rows, done = [], []
    for line in log.read_bytes().splitlines():
        if line.startswith(MARKER):
            rows.append(finite_json(line[len(MARKER):]))
        elif line.startswith(DONE):
            done.append(finite_json(line[len(DONE):]))
    return rows, done


def expected_groups(scene, count):
    spec = WITNESSES[scene]
    values = dict(enumerate(spec.groups or (count,)))
    if scene == "erosion":
        values[2] = count - DRY
    return [{"group_id": gid, "count": value} for gid, value in sorted(values.items())]


def compare_direct(scene, rows, directory, ticks):
    if directory is None:
        return {"status": "unmeasured", "reason": "direct GPU group artifact not supplied"}
    path = directory / scene / "summary.json"
    if not path.is_file():
        return {"status": "unmeasured", "reason": "direct GPU group artifact missing", "path": str(path)}
    witness = finite_json(path.read_bytes())
    source = {checkpoint["tick"]: checkpoint for checkpoint in witness["checkpoints"]}
    compare = []
    for row in rows:
        tick = row["tick"]
        direct = source.get(tick)
        if tick not in ticks or not row["checkpoint"] or direct is None:
            continue
        compare.append({"tick": tick, "same_render_groups": direct["material_groups"] == row["render_groups"],
                        "same_count": direct["live_particles"] == row["particles_after"]})
    ok = witness.get("status") == "pass" and all(
        row["same_render_groups"] and row["same_count"] for row in compare
    )
    missing = sorted(set(ticks) - {row["tick"] for row in compare})
    status = "pass" if compare and ok and not missing else "fail" if not ok else "unmeasured"
    return {"status": status, "artifact": identity(path), "compared_checkpoints": compare,
            "requested_ticks_missing_in_this_reference": missing,
            "direct_backend": witness.get("observed_solver_backends"),
            "direct_hardware": witness.get("hardware_label")}


def score(scene, rows, done, targets):
    errors = []
    last = targets[-1]
    dim = SCENES[scene][0]
    expected_rows = [tick for tick in range(1, last+1) if tick in targets or prior_expected_batches(scene, tick)]
    if [row["tick"] for row in rows] != expected_rows:
        errors.append("missing or unexpected sealed batch/checkpoint ticks")
    if len(done) != 1 or done[0].get("sealed_ticks") != last or done[0].get("gpu_submitted") is not False:
        errors.append("missing CPU-only terminal witness")
    emissions = []
    before = 0
    t = 0.
    last_tick = 1
    all_model_words = set()
    for row in rows:
        tick = row["tick"]
        while last_tick < tick:
            t = f32(t + f32(1. / 60.))
            last_tick += 1
        expected = expected_live(scene, tick)
        batches = row["batches_in_sealed_order"]
        want = prior_expected_batches(scene, tick)
        if ((row["scene"], row["dimension"]) != (scene, dim)
                or row["qualification"] != "cpu_sealed_fixed_input" or row["gpu_submitted"] is not False
                or row["checkpoint"] is not (tick in targets)):
            errors.append(f"tick {tick}: wrong witness scope/identity")
        if (row["particles_before"] != before or row["particles_after"] != expected
                or row["configured_particle_capacity"] < expected
                or row["particles_emitted"] != sum(want)
                or [batch["particle_count"] for batch in batches] != want):
            errors.append(f"tick {tick}: group-independent batch admission or phase mismatch")
        before = row["particles_after"]
        if row["render_groups"] != expected_groups(scene, expected):
            errors.append(f"tick {tick}: source-derived sorted render group populations differ")
        for index, batch in enumerate(batches):
            is_launch = scene in EMITTERS and index == len(batches) - 1
            is_water = is_launch and scene == "erosion"
            tag = 4 if is_water else MODELS[scene]
            friction = f32(.05) if is_water else 1.
            damping = 2. if scene == "cantilever-beam" else 0.
            cohorts = batch["cohorts"]
            if sum(cohort["count"] for cohort in cohorts) != batch["particle_count"]:
                errors.append(f"tick {tick}: cohort sizes do not exhaust authored batch")
            for cohort in cohorts:
                if (cohort["constitutive_model_tag"] != tag
                        or len(cohort["constitutive_model_words"]) != 24
                        or abs(cohort["boundary_friction"] - friction) > 1e-7
                        or cohort["damping"] != damping):
                    errors.append(f"tick {tick}: material model or initial per-particle override differs")
            all_model_words.update((cohort["constitutive_model_tag"], tuple(cohort["constitutive_model_words"]))
                                   for cohort in cohorts)
            if not is_launch:
                continue
            center, points, velocity, friction = formula(scene, t)
            endpoints = [batch["first"], batch["last"]]
            translations = [endpoint["translation"] for endpoint in endpoints]
            finite = all(vector(point, dim) for point in translations)
            deltas = [math.dist(actual, want) for actual, want in zip(translations, points)] if finite else []
            ok = (len(deltas) == 2 and max(deltas) <= 5e-5
                  and all(endpoint["velocity"] == velocity and abs(endpoint["boundary_friction"]-friction) <= 1e-7
                          for endpoint in endpoints))
            emissions.append({
                "tick": tick, "phase_step_before_solve": tick - 1,
                "upstream_formula_center": center, "upstream_formula_endpoints": points,
                "sealed_translation": translations,
                "sealed_velocity": [endpoint["velocity"] for endpoint in endpoints],
                "sealed_boundary_friction": [endpoint["boundary_friction"] for endpoint in endpoints],
                "endpoint_error_scene_units": deltas, "endpoint_limit_scene_units": 5e-5, "pass": ok,
            })
            if not ok:
                errors.append(f"tick {tick}: sealed emitter position, velocity or override differs from direct callback")
    construct_count = {"erosion": 2, "cohesion-sweep": 5, "jelly-drop": 5}.get(scene, 1)
    if len(all_model_words) != construct_count:
        errors.append(f"unexpected distinct constitutive payload count, expected {construct_count}")
    cap = None
    if scene in EMITTERS:
        every, batch, hard_cap = EMITTERS[scene]
        accepted = 1 + ((hard_cap + batch - 1)//batch - 1)*every
        skip = accepted + every
        end_rows = {row["tick"]: row for row in rows}
        if skip in end_rows and accepted in end_rows:
            a, b = end_rows[accepted], end_rows[skip]
            actual = [a["particles_before"], a["particles_emitted"], a["particles_after"],
                      b["particles_emitted"], b["particles_after"]]
            dry = DRY if scene == "erosion" else 0
            expected = expected_live(scene, accepted)
            is_cap = actual == [expected-batch, batch, expected, 0, expected] \
                and expected - dry >= hard_cap and expected - dry - batch < hard_cap
            cap = {"status": "pass" if is_cap else "fail", "last_accepted_tick": accepted,
                   "first_skipped_tick": skip, "reported_counts": actual,
                   "count_precondition_excludes_dry_particles": scene == "erosion",
                   "scope": "sealed fixed input, no GPU acceptance claim"}
            if not is_cap:
                errors.append("last whole batch / first skip did not match cap predicate")
    return errors, emissions, cap


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--direct-dir", type=Path)
    parser.add_argument("--cap-direct-dir", type=Path)
    parser.add_argument("--require-direct", action="store_true")
    parser.add_argument("--scene", choices=SCENES, action="append")
    parser.add_argument("--no-cap", action="store_true")
    args = parser.parse_args()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    scenes = list(dict.fromkeys(args.scene or SCENES))
    binaries = {}
    for dim in {SCENES[scene][0] for scene in scenes}:
        executable = (args.bin_dir / f"gallery-{dim}d").resolve()
        if not executable.is_file() or DONE not in executable.read_bytes():
            parser.error(f"{executable} lacks the qualification-only authoring marker")
        binaries[dim] = identity(executable)
    failures = []
    for scene in scenes:
        case = args.out / scene
        case.mkdir()
        targets = checkpoints(scene, not args.no_cap)
        binary = binaries[SCENES[scene][0]]
        argv = [] if binary is None else [binary["path"], "--scene", scene, "--authoring-ticks",
                                           ",".join(map(str, targets))]
        log = case / "combined.log"
        errors = []
        started = time.monotonic()
        code = None
        with log.open("xb") as log_file:
            try:
                if not argv:
                    raise ValueError("missing qualification gallery executable")
                code = subprocess.run(argv, stdout=log_file, stderr=subprocess.STDOUT,
                                      timeout=180, check=False).returncode
            except (ValueError, OSError, subprocess.TimeoutExpired) as error:
                errors.append(str(error))
        result = {"scene": scene, "source_overlay": SOURCE, "argv": argv, "binary": binary,
                  "elapsed_s": time.monotonic()-started, "returncode": code, "raw_log": identity(log)}
        if code != 0:
            errors.append("CPU witness timed out or did not exit successfully")
        try:
            rows, done = parse_log(log)
            issues, emissions, cap = score(scene, rows, done, targets)
            errors.extend(issues)
            direct = compare_direct(scene, rows, args.direct_dir, checkpoints(scene, False))
            cap_ticks = [cap["last_accepted_tick"], cap["first_skipped_tick"]] if cap else []
            cap_direct = compare_direct(scene, rows, args.cap_direct_dir, cap_ticks) if cap else None
            if (direct["status"] == "fail" or cap_direct and cap_direct["status"] == "fail"
                    or args.require_direct and (direct["status"] != "pass"
                                                or args.cap_direct_dir and cap and cap_direct["status"] != "pass")):
                errors.append("actual direct GPU render-group comparison did not pass")
            result.update(rows=rows, terminal=done, launch_formula_comparison=emissions,
                          authoring_cap=cap, direct_gpu_render_groups=direct, direct_gpu_cap_groups=cap_direct)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            errors.append(f"malformed witness artifacts: {error}")
        result.update(errors=errors, status="fail" if errors else "pass")
        write_json(case / "summary.json", result)
        failures.extend([scene] if errors else [])
        print(f"{scene}: {result['status']}", flush=True)
    write_json(args.out / "summary.json", {
        "source_overlay": SOURCE, "scenes": scenes, "failures": failures,
        "status": "fail" if failures else "pass", "scope": "CPU input sealing only",
    })
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
