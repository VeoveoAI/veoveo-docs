#!/usr/bin/env python3
"""Run immutable gallery binaries serially and preserve native MPM evidence.

This runner checks delivery and exact receipt boundaries. Use compare_mpm.py
for physical parity against the separately executed upstream witness.
"""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import struct
import subprocess
import sys
import time

from compare_mpm import EMITTERS, SCENES


MARKER = b"NEXUS_GALLERY_REPORT "
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
LEGACY_MEASUREMENTS = {"dam-break", "sand-emitter"}


def identity(path):
    if not path.is_file():
        return None
    digest = sha256()
    size = 0
    with path.open("rb") as source:
        while chunk := source.read(2**20):
            size += len(chunk)
            digest.update(chunk)
    return {"path": str(path), "bytes": size, "sha256": digest.hexdigest()}


def png_identity(path):
    info = identity(path)
    if info is None:
        return None
    with path.open("rb") as source:
        header = source.read(24)
        valid = (len(header) == 24 and header.startswith(PNG_SIGNATURE)
                 and header[8:16] == b"\0\0\0\x0dIHDR" and info["bytes"] >= 45)
        if valid:
            source.seek(-12, os.SEEK_END)
            valid = source.read(12) == b"\0\0\0\0IEND\xaeB\x60\x82"
    info["dimensions"] = list(struct.unpack(">II", header[16:24])) if valid else None
    return info


def write_json(path, data):
    with path.open("x", encoding="utf-8") as result:
        json.dump(data, result, indent=2, sort_keys=True, allow_nan=False)
        result.write("\n")


def finite_json(value):
    def reject(value):
        raise ValueError(f"non-finite JSON token {value}")
    return json.loads(value, parse_constant=reject)


def reports_in(path):
    reports, errors = [], []
    with path.open("rb") as source:
        for index, line in enumerate(source, 1):
            if line.startswith(MARKER):
                try:
                    payload = finite_json(line.removeprefix(MARKER))
                    if not isinstance(payload, dict):
                        raise ValueError("report is not an object")
                    reports.append(payload)
                except (ValueError, UnicodeError) as error:
                    errors.append(f"stdout line {index} has malformed report: {error}")
    return reports, errors


def parse_list(value):
    ticks = [int(piece) for piece in value.split(",")]
    if not ticks or ticks[0] < 1 or ticks != sorted(set(ticks)):
        raise ValueError("ticks must be positive, unique and strictly increasing")
    return ticks


def assignments(items, name, converter):
    result = {}
    for assignment in items:
        key, found, value = assignment.partition("=")
        if not found or not key or key in result:
            raise ValueError(f"{name} needs unique KEY=VALUE entries")
        result[key] = converter(value)
    return result


def positive(value):
    result = float(value)
    if not 0 < result < float("inf"):
        raise ValueError("must be finite and positive")
    return result


def scene_ticks(scene, args):
    if scene in args.scene_ticks:
        return args.scene_ticks[scene]
    if args.ticks is not None:
        return args.ticks
    if args.profile == "cap":
        interval, batch, cap = EMITTERS[scene]
        batches = (cap + batch - 1) // batch
        return [1 + (batches - 1)*interval, 1 + batches*interval]
    return [1, 60, 180, 300] if scene in ("hourglass", "erosion") else [1, 60, 180]


def device_errors(report, args):
    value = (report.get("diagnostics") or {}).get("device") or {}
    errors = []
    if value.get("wgpu_backend") != args.backend:
        errors.append(f"wrong or missing backend: {value.get('wgpu_backend')!r}")
    adapter = value.get("adapter")
    if not isinstance(adapter, str) or args.adapter.casefold() not in adapter.casefold():
        errors.append(f"wrong or missing adapter: {adapter!r}")
    return errors


def validate_receipt(report, ticks, args, capture, measurements):
    errors = device_errors(report, args)
    if not (report.get("complete") is True and "error" in report and report["error"] is None
            and report.get("shared_device") is True):
        errors.append(f"gallery terminal status did not complete on shared device: {report.get('error')!r}")
    if report.get("deterministic") is not (args.mode == "deterministic"):
        errors.append("reported deterministic mode differs from requested mode")
    if any(report.get(field) != ticks[-1] for field in ("target_tick", "authored_tick", "submitted_tick")):
        errors.append("target, authored and submitted terminal ticks differ")
    receipts = report.get("checkpoints") or ()
    if [receipt.get("tick") for receipt in receipts] != ticks:
        errors.append("received checkpoint sequence differs from requested ticks")
    for receipt in receipts:
        tick = receipt.get("tick")
        obs = receipt.get("observation") or {}
        if tick != obs.get("tick"):
            errors.append(f"tick {tick}: absent or stale GPU observation")
        if ("first_invalid_tick" not in obs or obs["first_invalid_tick"] is not None
                or obs.get("missing") or obs.get("discarded")):
            errors.append(f"tick {tick}: missing or invalid GPU health evidence")
        if measurements == "off" and (obs.get("particle_positions") or obs.get("particle_regions")):
            errors.append(f"tick {tick}: measurement opt-out still returned particle data")
    claimed = report.get("capture") or {}
    if (capture is None or not capture["dimensions"] or claimed.get("hud_excluded") is not True
            or claimed.get("tick") != ticks[-1] or claimed.get("png_bytes") != capture["bytes"]
            or [claimed.get("width"), claimed.get("height")] != capture["dimensions"]):
        errors.append("PNG is absent/incomplete or does not match the HUD-excluded Bevy capture receipt")
    return errors


def run(scene, variant, args):
    target = args.out / scene / variant
    target.mkdir(parents=True, exist_ok=False)
    binary = args.bin_dir / scene
    ticks = [] if variant == "idle" else scene_ticks(scene, args)
    capture = target / "capture.png"
    argv = [str(binary), "--deterministic", str(args.mode == "deterministic").lower()]
    if ticks:
        argv += ["--probe-ticks", ",".join(map(str, ticks)), "--fixed-per-frame",
                 str(args.fixed_per_frame), "--screenshot", str(capture)]
    if variant == "off":
        argv += ["--particle-measurements", "off"]
    data = {
        "scene": scene, "variant": variant, "revision": args.revision,
        "requested_backend": args.backend, "requested_adapter_contains": args.adapter,
        "hardware_label": args.hardware, "mode": args.mode, "ticks": ticks,
        "argv": argv, "working_directory": str(args.cwd), "environment_override_keys": sorted(args.env),
        "log_paths": {}, "returncode": None, "timed_out": False, "report": None,
    }
    if variant == "off" and scene in LEGACY_MEASUREMENTS:
        data.update(status="unmeasured", errors=["existing scene uses its own observation API"])
        write_json(target / "summary.json", data)
        return data
    errors = []
    started = time.monotonic()
    outlog, errlog = target / "stdout.log", target / "stderr.log"
    deadline = args.idle_seconds if variant == "idle" else args.scene_timeout.get(scene, args.timeout)
    data.update(started_utc=datetime.now(timezone.utc).isoformat(), deadline_s=deadline)
    try:
        data["binary"] = identity(binary)
        with outlog.open("wb") as stdout, errlog.open("wb") as stderr:
            result = subprocess.run(argv, cwd=args.cwd, env=os.environ | args.env,
                                    stdout=stdout, stderr=stderr, timeout=deadline, check=False)
        data["returncode"] = result.returncode
    except subprocess.TimeoutExpired:
        data["timed_out"] = True
    except OSError as error:
        errors.append(str(error))
    data["elapsed_s"] = time.monotonic() - started
    data["log_paths"] = {name: identity(path) for name, path in
                         (("stdout", outlog), ("stderr", errlog))}
    data["capture"] = png_identity(capture)
    outputs, parsing_errors = reports_in(outlog) if outlog.is_file() else ([], [])
    errors.extend(parsing_errors)
    if variant == "idle":
        # Without --probe-ticks, native ordinary mode has no machine-readable
        # terminal receipt. This arm verifies bounded process survival only.
        if not data["timed_out"]:
            errors.append(f"ordinary app exited before idle observation interval: {data['returncode']}")
        data["idle_coverage"] = {
            "runs_with_normal_interactive_clock": True,
            "process_survived_interval": data["timed_out"],
            "submitted_ticks": None, "readback_bytes": None, "scene_capture": None,
            "explanation": "native ordinary mode emits no terminal progress receipt",
        }
    else:
        if data["timed_out"] or data["returncode"] != 0:
            errors.append("finite app timed out or did not exit successfully")
        if len(outputs) != 1:
            errors.append(f"expected one native receipt, found {len(outputs)}")
        if outputs:
            data["report"] = outputs[-1]
            try:
                errors.extend(validate_receipt(data["report"], ticks, args, data["capture"], variant))
            except (KeyError, TypeError, AttributeError) as error:
                errors.append(f"malformed native receipt: {error}")
    data["errors"] = errors
    data["status"] = "fail" if errors else "idle_survived" if variant == "idle" else "pass"
    write_json(target / "summary.json", data)
    print(f"{scene} {variant} {data['status']} ({data['elapsed_s']:.2f}s)", flush=True)
    return data


def compare_opt_out(on, off):
    comparison = {"scene": on["scene"], "status": "unmeasured"}
    if on["status"] != "pass" or off["status"] != "pass":
        return comparison
    comparison["status"] = "pass"
    comparison["checkpoints"] = []
    for active, disabled in zip(on["report"]["checkpoints"], off["report"]["checkpoints"]):
        a, b = active["observation"], disabled["observation"]
        preserved = ("active_bodies", "active_colliders", "particles")
        same = all(type(active.get(k)) is int and active[k] == disabled.get(k) for k in preserved)
        on_bytes, off_bytes = a.get("readback_bytes"), b.get("readback_bytes")
        reduced = on_bytes - off_bytes if type(on_bytes) is int and type(off_bytes) is int else None
        comparison["checkpoints"].append({
            "tick": active["tick"], "on_bytes": on_bytes, "off_bytes": off_bytes,
            "saved_bytes": reduced, "counts_equal": same,
            "particle_probe_rows_on": len(a.get("particle_positions", ())) + len(a.get("particle_regions", ())),
        })
        if not same or reduced is None or reduced <= 0:
            comparison["status"] = "fail"
    return comparison


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="Fresh evidence directory.")
    parser.add_argument("--revision", required=True)
    parser.add_argument("--backend", required=True, help="Exact Bevy reported backend, e.g. Metal or Vulkan.")
    parser.add_argument("--adapter", required=True, help="Substring of actual adapter name.")
    parser.add_argument("--hardware", required=True, help="Explicit evidence label.")
    parser.add_argument("--scene", choices=SCENES, action="append", help="Repeat for subset, default all protocol scenes.")
    parser.add_argument("--profile", choices=("checkpoints", "cap"), default="checkpoints")
    parser.add_argument("--ticks", type=parse_list)
    parser.add_argument("--scene-ticks", action="append", default=[], metavar="SCENE=1,60,180")
    parser.add_argument("--fixed-per-frame", type=int, default=4)
    parser.add_argument("--timeout", type=positive, default=900.)
    parser.add_argument("--scene-timeout", action="append", default=[], metavar="SCENE=SECONDS")
    parser.add_argument("--mode", choices=("ordinary", "deterministic"), default="ordinary")
    parser.add_argument("--particle-opt-out", action="store_true", help="Run a matched finite measurement-off arm.")
    parser.add_argument("--idle-seconds", type=positive, help="Add bounded ordinary-process liveness arm.")
    parser.add_argument("--env", action="append", default=[], metavar="KEY=VALUE")
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    args = parser.parse_args()
    fallback = EMITTERS if args.profile == "cap" else SCENES
    args.scene = list(dict.fromkeys(args.scene or fallback))
    try:
        if args.profile == "cap" and not set(args.scene) <= EMITTERS.keys():
            raise ValueError("cap profile only supports the three emitter apps")
        if args.fixed_per_frame < 1:
            raise ValueError("expected a positive --fixed-per-frame")
        args.scene_ticks = assignments(args.scene_ticks, "--scene-ticks", parse_list)
        args.scene_timeout = assignments(args.scene_timeout, "--scene-timeout", positive)
        args.env = assignments(args.env, "--env", str)
        if not (args.scene_ticks.keys() | args.scene_timeout.keys()) <= set(args.scene):
            raise ValueError("scene overrides must be in the selected scene set")
    except ValueError as error:
        parser.error(str(error))
    args.out, args.bin_dir, args.cwd = (value.resolve() for value in (args.out, args.bin_dir, args.cwd))
    try:
        args.out.mkdir(parents=True, exist_ok=True)
        if any(args.out.iterdir()):
            raise ValueError(f"evidence directory is nonempty: {args.out}; choose a fresh attempt path")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    results, comparisons = [], []
    for scene in args.scene:
        initial = run(scene, "on", args)
        results.append(initial)
        if args.particle_opt_out:
            opt_out = run(scene, "off", args)
            results.append(opt_out)
            comparisons.append(compare_opt_out(initial, opt_out))
        if args.idle_seconds:
            results.append(run(scene, "idle", args))
    fail = any(result["status"] == "fail" for result in results + comparisons)
    rows = [{key: entry[key] for key in ("scene", "variant", "status", "errors", "timed_out")}
            for entry in results]
    write_json(args.out / "summary.json", {
        "status": "fail" if fail else "pass", "revision": args.revision, "host": platform.platform(),
        "backend": args.backend, "adapter_contains": args.adapter, "hardware": args.hardware,
        "mode": args.mode, "rows": rows, "opt_out_comparisons": comparisons,
    })
    return int(fail)


if __name__ == "__main__":
    sys.exit(main())
