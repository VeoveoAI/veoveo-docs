#!/usr/bin/env python3
"""Run the frozen upstream Nexus MPM witness, sequentially, on one native GPU."""

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from compare_mpm import BED, EMITTERS, REF, SCENES, integer, number, vector
from native_mpm_matrix import assignments, finite_json, identity, parse_list, png_identity, positive, write_json


MARKER = b"NEXUS_MPM_DIRECT "
PROBE_PREFIX = "NEXUS_MPM_PROBE_"
INSTRUMENTATION = ("src/lib.rs", "src/pipeline.rs", "src/mpm_probe.rs")
DRY = 91_244
# Source-derived authored group extents. Each range is on the original stable
# insertion order, selected before a full snapshot is moved to the host.
REGIONS = {
    "cohesion-sweep": {"weakest": (0, 12000), "strongest": (48000, 60000)},
    "snowballs": {"bank": (0, 96000), "blue": (96000, 98821),
                  "red": (98821, 110110), "green": (110110, 135555)},
    "snow": {"wall": (0, 172032), "low": (172032, 179185),
             "middle": (179185, 186338), "high": (186338, 193491)},
    "jelly-drop": {"softest": (0, 7153), "stiffest": (28612, 35765)},
    "erosion": {"dry": (0, DRY), "water": (DRY, "live")},
    "dam-break": {"population": (0, "live")},
}
RIGID_SLOTS = {"sand-2d": {"rotor-left": 3, "rotor-middle": 4}, "sand": {"rotor": 5}}


@dataclass(frozen=True)
class Scene:
    name: str
    bodies: int
    particles: int
    groups: tuple = ()


WITNESSES = {
    "cantilever-beam-2d": Scene("cantileverBeam", 1, 2_200),
    "cantilever-beam": Scene("cantileverBeam", 1, 44_000),
    "sand-2d": Scene("sand", 8, 490_000, (700,)*700),
    "sand": Scene("sand", 6, 202_500),
    "sand-emitter-2d": Scene("sandEmitter", 5, 0),
    "sand-emitter": Scene("sandEmitter", 5, 0),
    "elasticity": Scene("elasticity", 3, 490_000),
    "elastic-cut-2d": Scene("elasticCut", 8, 490_000),
    "elastic-cut": Scene("elasticCut", 4, 75_000),
    "dam-break": Scene("damBreak", 5, 80_000, (320,)*250),
    "cohesion-sweep": Scene("cohesionSweep", 1, 60_000, (12_000,)*5),
    "snowballs": Scene("snowballs", 3, 135_555, (96000, 2821, 11289, 25445)),
    "snow": Scene("snow", 1, 193_491, (172032, 7153, 7153, 7153)),
    "hourglass": Scene("hourglass", 7, 48_400, (220,)*220),
    "heightfield": Scene("heightfield", 1, 202_500),
    "erosion": Scene("erosion", 5, DRY, (55_814, 35_430)),
    "jelly-drop": Scene("jellyDrop", 1, 35_765, (7153,)*5),
}


def expected_live(scene, tick):
    base = WITNESSES[scene].particles
    if scene not in EMITTERS:
        return base
    interval, batch, cap = EMITTERS[scene]
    return base + min(1 + (tick-1)//interval, (cap+batch-1)//batch) * batch


def ticks_for(scene, args):
    if scene in args.scene_ticks:
        return args.scene_ticks[scene]
    if args.ticks is not None:
        return args.ticks
    if args.profile == "cap":
        interval, batch, cap = EMITTERS[scene]
        batches = (cap+batch-1)//batch
        return [1 + (batches-1)*interval, 1 + batches*interval]
    return [1, 60, 180, 300] if scene in ("hourglass", "erosion") else [1, 60, 180]


def selectors(scene):
    _, _, configured_slots, configured_regions = SCENES[scene]
    ranges = {name: (0, "live") for name in configured_regions}
    ranges.update(REGIONS.get(scene, {}))
    slots = {}
    for name, slot in configured_slots.items():
        if slot == "region_start":
            slot = ranges[name][0]
        elif slot == "stable":
            slot = {"dry-jet": 46385, "dry-outer": 86591}[name]
        slots[name] = "last" if slot is None else slot
    return slots, ranges, RIGID_SLOTS.get(scene, {})


def encode_selectors(scene, ticks):
    slots, ranges, rigid = selectors(scene)
    details = {
        "NEXUS_MPM_DIRECT_PROBE": "1",
        "NEXUS_MPM_PROBE_SCENE": scene,
        "NEXUS_MPM_PROBE_TICKS": ",".join(map(str, ticks)),
        "NEXUS_MPM_PROBE_SLOTS": ";".join(f"{name}:{slot}" for name, slot in slots.items()),
        "NEXUS_MPM_PROBE_REGIONS": ";".join(f"{name}:{a}:{b}" for name, (a, b) in ranges.items()),
        "NEXUS_MPM_PROBE_RIGID_SLOTS": ";".join(f"{name}:{slot}" for name, slot in rigid.items()),
    }
    if scene == "hourglass":
        details["NEXUS_MPM_PROBE_BELOW_Y"] = "0"
    return details


def unique_names(rows):
    names = {}
    for row in rows:
        name = row["name"]
        if name in names:
            raise ValueError(f"duplicate observation name {name!r}")
        names[name] = row
    return names


def validate_rows(scene, ticks, rows, backend):
    errors = []
    spec = WITNESSES[scene]
    dim = SCENES[scene][0]
    sizes = {"WebGPU": "Wgsl", "Metal": "Spirv", "CUDA": "Ptx"}
    if [row.get("tick") for row in rows] != ticks:
        errors.append("missing, duplicate or unexpected direct witness checkpoint sequence")
    slots, ranges, rigid = selectors(scene)
    for row in rows:
        tick = row["tick"]
        expected = expected_live(scene, tick)
        if (row["scene"], row["backend"], row["backend_target"]) != (scene, backend, sizes[backend]):
            errors.append(f"tick {tick}: direct scene/compute backend mismatch")
        if (row["active_bodies"], row["active_colliders"], row["live_particles"]) != (
                spec.bodies, spec.bodies, expected):
            errors.append(f"tick {tick}: actual body/collider/particle counts differ from authored sizes")
        if not (0 < row["logical_position_bytes"] <= row["mapped_position_bytes"]
                and row["mapped_property_bytes"] > 0
                and row["property_capacity"] >= expected and row["position_capacity"] >= expected
                and integer(row["particle_readback_elapsed_us"])):
            errors.append(f"tick {tick}: inconsistent mapped-byte and capacity measurements")
        group_rows = row["material_groups"]
        histogram = {group["group_id"]: group["count"] for group in group_rows}
        wanted = dict(enumerate(spec.groups or (expected,)))
        if scene == "erosion":
            wanted[2] = expected - DRY
        if len(histogram) != len(group_rows) or histogram != wanted:
            errors.append(f"tick {tick}: material/group population mismatch")
        measured = unique_names(row["slots"])
        if measured.keys() != slots.keys() or any(
                name not in measured
                or measured[name]["slot"] != (expected-1 if slot == "last" else slot)
                or not vector(measured[name]["translation"], dim)
                for name, slot in slots.items()):
            errors.append(f"tick {tick}: missing or changed stable particle slots")
        measured = unique_names(row["regions"])
        if measured.keys() != ranges.keys():
            errors.append(f"tick {tick}: region selection mismatch")
        for name, (start, end) in ranges.items():
            region = measured.get(name, {})
            if end == "live":
                end = expected
            if (region.get("start"), region.get("end"), region.get("count"),
                    region.get("finite_count")) != (start, end, end-start, end-start):
                errors.append(f"tick {tick}: {name} range, live count or finite count mismatch")
            low, high = region.get("min"), region.get("max")
            if (not vector(low, dim) or not vector(high, dim)
                    or any(a > b for a, b in zip(low, high))):
                errors.append(f"tick {tick}: malformed {name} extrema")
            if scene == "hourglass":
                below = region.get("below_plane")
                if not integer(below) or not 0 <= below <= expected:
                    errors.append(f"tick {tick}: absent/invalid y<0 count")
            if scene == "dam-break" and not number(region.get("p99_x")):
                errors.append(f"tick {tick}: absent or nonfinite physical p99 x")
        measured = unique_names(row["rigid_slots"])
        if measured.keys() != rigid.keys() or any(
                name not in measured or measured[name]["slot"] != slot
                or not vector(measured[name]["translation"], dim)
                or (not number(measured[name]["rotation"]) if dim == 2
                    else not vector(measured[name]["rotation"], 4))
                for name, slot in rigid.items()):
            errors.append(f"tick {tick}: rotor slot or pose mismatch")
    return errors


def launch(argv, cwd, env, limit, log, progress):
    started = time.monotonic()
    rows, errors = [], []
    status = {"returncode": None, "timed_out": False, "elapsed_s": None}
    pending = b""
    read_error = None
    with log.open("xb") as stdout, log.open("rb") as tail, progress.open("x", encoding="utf-8") as trace:
        try:
            with subprocess.Popen(argv, cwd=cwd, env=env, stdout=stdout, stderr=subprocess.STDOUT) as proc:
                while True:
                    pending += tail.read()
                    lines = pending.split(b"\n")
                    pending = lines.pop()
                    if proc.poll() is not None and pending:
                        lines.append(pending)
                        pending = b""
                    for line in lines:
                        if not line.startswith(MARKER):
                            continue
                        try:
                            record = finite_json(line.removeprefix(MARKER))
                            if not isinstance(record, dict):
                                raise ValueError("expected a JSON observation object")
                        except (ValueError, UnicodeError) as error:
                            errors.append(f"unparseable direct receipt: {error}")
                            continue
                        rows.append(record)
                        trace.write(json.dumps({"tick": record.get("tick"),
                                               "elapsed_s_at_log_collection": round(time.monotonic()-started, 3),
                                               "particle_readback_elapsed_us": record.get("particle_readback_elapsed_us")}) + "\n")
                        trace.flush()
                    if proc.poll() is not None:
                        # A final line may arrive between tail.read() and process exit.
                        if not tail.read(1):
                            break
                        tail.seek(-1, os.SEEK_CUR)
                        continue
                    remain = limit - (time.monotonic() - started)
                    if remain <= 0:
                        status["timed_out"] = True
                        proc.terminate()
                        try:
                            proc.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            proc.kill()
                            proc.wait()
                        continue
                    time.sleep(min(.25, remain))
                status["returncode"] = proc.returncode
        except OSError as error:
            read_error = str(error)
    status["elapsed_s"] = time.monotonic() - started
    if status["timed_out"] or status["returncode"] != 0:
        errors.append(f"direct process did not exit normally: {status['returncode']}")
    if read_error:
        errors.append(read_error)
    return rows, status, errors


def run_scene(scene, args, binary):
    dest = args.out / scene
    dest.mkdir()
    ticks = ticks_for(scene, args)
    opts = encode_selectors(scene, ticks)
    env = {key: value for key, value in (os.environ | args.env).items()
           if not (key.startswith(PROBE_PREFIX) or key == "NEXUS_MPM_DIRECT_PROBE")}
    env.update(opts)
    requested_frame = ticks[-1] + args.snapshot_margin
    capture = dest / "capture.png"
    log = dest / "combined.log"
    progress = dest / "progress.ndjson"
    argv = [str(binary["path"]), "--example", WITNESSES[scene].name, "--headless", "--run",
            "--snapshot", str(requested_frame), str(capture)]
    if args.mode == "deterministic":
        argv.append("--deterministic")
    backend_flag = {"CUDA": "--cuda", "Metal": "--metal"}.get(args.expected_solver_backend)
    if backend_flag:
        argv.append(backend_flag)
    start = datetime.now(timezone.utc).isoformat()
    limit = args.scene_timeout.get(scene, args.timeout)
    rows, process, errors = launch(argv, args.cwd, env, limit, log, progress)
    try:
        errors.extend(validate_rows(scene, ticks, rows, args.expected_solver_backend))
    except (ValueError, TypeError, KeyError, AttributeError) as error:
        errors.append(f"malformed output shape: {error}")
    raw = dest / "checkpoints.ndjson"
    with raw.open("x", encoding="utf-8") as receipts:
        for row in rows:
            receipts.write(json.dumps(row, allow_nan=False, sort_keys=True) + "\n")
    image = png_identity(capture)
    image_status = "available" if image and image["dimensions"] else "unmeasured"
    if args.require_capture and image_status != "available":
        errors.append("required physical viewer PNG missing or malformed")
    acquired_backend = sorted({row["backend"] for row in rows if isinstance(row.get("backend"), str)})
    result = {
        "scene": scene, "status": "fail" if errors else "pass",
        "errors": errors, "requested_ticks": ticks, "checkpoints": rows,
        "reference_revision": REF, "instrumentation": args.source_identities,
        "hardware_label": args.hardware, "hardware_identity_basis": "operator-provided host/GPU label",
        "expected_solver_backend": args.expected_solver_backend, "observed_solver_backends": acquired_backend,
        "deterministic": args.mode == "deterministic", "deterministic_basis": "upstream CLI flag",
        "argv": argv, "binary": binary, "cwd": str(args.cwd), "probe_env": opts,
        "env_override_keys": sorted(args.env), "started_at_utc": start, "timeout_s": limit, **process,
        "combined_log": identity(log), "time_progress": identity(progress), "named_ndjson": identity(raw),
        "capture": image, "capture_status": image_status, "requested_viewer_snapshot_frame": requested_frame,
        "capture_tick": None, "capture_note": "Viewer frame counter, independent of exact simulation receipts.",
    }
    write_json(dest / "summary.json", result)
    print(f"{scene}: {result['status']} {process['elapsed_s']:.2f}s ticks {[row.get('tick') for row in rows]}", flush=True)
    return {"scene": scene, "status": result["status"], "showcase": str(dest / "summary.json"),
            "capture_status": image_status, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", required=True, type=Path)
    parser.add_argument("--cwd", type=Path, required=True, help="Frozen upstream witness checkout.")
    parser.add_argument("--build-manifest", type=Path, help="Frozen builder manifest with expected binary hashes.")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--hardware", required=True, help="Explicit physical GPU/OS/backend context.")
    parser.add_argument("--expected-solver-backend", choices=("WebGPU", "Metal", "CUDA"), default="WebGPU")
    parser.add_argument("--scene", choices=SCENES, action="append")
    parser.add_argument("--profile", choices=("checkpoints", "cap"), default="checkpoints")
    parser.add_argument("--mode", choices=("ordinary", "deterministic"), default="ordinary")
    parser.add_argument("--ticks", type=parse_list)
    parser.add_argument("--scene-ticks", action="append", default=[], metavar="SLUG=TICKS")
    parser.add_argument("--scene-timeout", action="append", default=[], metavar="SLUG=SECONDS")
    parser.add_argument("--timeout", type=positive, default=900.)
    parser.add_argument("--snapshot-margin", type=int, default=2)
    parser.add_argument("--require-capture", action="store_true")
    parser.add_argument("--env", action="append", default=[], metavar="KEY=VALUE")
    args = parser.parse_args()
    fallback = EMITTERS if args.profile == "cap" else SCENES
    args.scene = list(dict.fromkeys(args.scene or fallback))
    args.out, args.bin_dir, args.cwd = (value.resolve() for value in (args.out, args.bin_dir, args.cwd))
    try:
        if args.profile == "cap" and not set(args.scene) <= EMITTERS.keys():
            raise ValueError("cap profile applies only to emitters")
        if args.snapshot_margin < 1:
            raise ValueError("--snapshot-margin must keep viewer alive through the last solver receipt")
        args.scene_ticks = assignments(args.scene_ticks, "--scene-ticks", parse_list)
        args.scene_timeout = assignments(args.scene_timeout, "--scene-timeout", positive)
        args.env = assignments(args.env, "--env", str)
        if not (args.scene_ticks.keys() | args.scene_timeout.keys()) <= set(args.scene):
            raise ValueError("scene overrides must apply to selected scenes")
        if any(key.startswith(PROBE_PREFIX) or key == "NEXUS_MPM_DIRECT_PROBE" for key in args.env):
            raise ValueError("probe configuration comes from the registered scene and ticks")
        args.source_identities = [identity(args.cwd / source) for source in INSTRUMENTATION]
        if None in args.source_identities:
            raise ValueError("frozen witness checkout is missing its instrumentation source")
        binaries = {dim: identity(args.bin_dir / f"all_examples{dim}")
                    for dim in {SCENES[scene][0] for scene in args.scene}}
        if None in binaries.values():
            raise ValueError("missing required all_examples2 or all_examples3 binary")
        if args.build_manifest:
            manifest = finite_json(args.build_manifest.read_bytes())
            if manifest["base_revision"] != REF or manifest["exit_code"] != 0:
                raise ValueError("builder manifest does not identify a successful upstream reference build")
            expected = {Path(item["path"]).name: item["sha256"] for item in manifest["binaries"]}
            if any(expected.get(Path(item["path"]).name) != item["sha256"] for item in binaries.values()):
                raise ValueError("runner binary identity does not match the builder manifest")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    try:
        args.out.mkdir(parents=True, exist_ok=True)
        if any(args.out.iterdir()):
            raise ValueError(f"evidence directory is nonempty: {args.out}; choose a fresh attempt path")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    results = [run_scene(scene, args, binaries[SCENES[scene][0]]) for scene in args.scene]
    failed = any(result["status"] != "pass" for result in results)
    write_json(args.out / "summary.json", {
        "status": "fail" if failed else "pass", "reference_revision": REF, "mode": args.mode,
        "profile": args.profile, "host": platform.platform(), "hardware_label": args.hardware,
        "solver_backend": args.expected_solver_backend,
        "build_manifest": identity(args.build_manifest) if args.build_manifest else None, "cases": results,
    })
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
