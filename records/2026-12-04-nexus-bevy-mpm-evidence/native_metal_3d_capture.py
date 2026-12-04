#!/usr/bin/env python3
"""Qualification-only Metal 3D capture trace, with one conditional diagnostic rerun."""

import argparse
from pathlib import Path
import os
import subprocess
import sys
import time

from native_mpm_matrix import finite_json, identity, png_identity, positive, reports_in, validate_receipt, write_json


SOURCE = "35ee3c000c99dd3552ce86877fde73e3725c5ac1"
TICKS = {"dynamic-insertion": [1, 2, 3, 999, 1000], "sand-emitter": [1, 11, 21, 1381, 1391]}
PREFIXES = {
    b"NEXUS_METAL_FRAME ": "frames",
    b"NEXUS_METAL_PIXELS ": "images",
    b"NEXUS_METAL_OCCLUSION ": "occlusion_events",
}


def correlate(frame, image):
    if frame.get("submitted_tick") != image.get("submitted_tick") or frame.get("request") != image.get("request"):
        return "unmeasured"
    windows = frame["extracted_windows"]
    if len(windows) != 1:
        return "unmeasured"
    window = windows[0]
    view = window.get("swapchain_texture_view")
    texture = window.get("swapchain_texture")
    same_size = (image.get("width"), image.get("height")) == (
        window.get("physical_width"), window.get("physical_height"))
    if not same_size or not isinstance(view, bool) or not isinstance(texture, bool):
        return "unmeasured"
    observed_rgba = image.get("first_raw_four_bytes")
    if image.get("nonzero_bytes") == 0 and observed_rgba == [0, 0, 0, 0] and view is False:
        return "missing_swapchain_view_with_zeroed_screenshot"
    if image.get("pixels_different_from_first", 0) > 0:
        return "nonuniform_readback"
    if view and texture and image.get("pixels_different_from_first") == 0 and observed_rgba:
        return "uniform_readback_despite_acquired_swapchain"
    return "unmeasured"


def execute(scene, args, binary, retry=False):
    ticks = TICKS[scene]
    case = args.out / scene / ("surface-ready-retry" if retry else "ordinary-capture-request")
    case.mkdir(parents=True)
    log_path = case / "combined.log"
    png_path = case / "capture.png"
    argv = [binary["path"], "--deterministic", "false", "--probe-ticks", ",".join(map(str, ticks)),
            "--fixed-per-frame", str(args.fixed_per_frame), "--screenshot", str(png_path)]
    if retry:
        argv += ["--wait-for-capture-surface", "true"]
    started = time.monotonic()
    errors = []
    result = {
        "scene": scene, "source_revision": SOURCE, "requested_ticks": ticks, "binary": binary,
        "argv": argv, "cwd": str(args.cwd), "elapsed_s": None, "returncode": None,
        "retry_waited_for_usable_prior_render_frame": retry, "regular_capture_gate_retained": True,
    }
    with log_path.open("xb") as log:
        try:
            result["returncode"] = subprocess.run(argv, cwd=args.cwd, stdout=log, stderr=subprocess.STDOUT,
                                                   timeout=args.timeout, check=False).returncode
        except (OSError, subprocess.TimeoutExpired) as error:
            errors.append(str(error))
    result["elapsed_s"] = time.monotonic() - started
    events = {key: [] for key in PREFIXES.values()}
    event_lines = {key: [] for key in PREFIXES.values()}
    for line_number, line in enumerate(log_path.read_bytes().splitlines(), 1):
        for prefix, key in PREFIXES.items():
            if line.startswith(prefix):
                try:
                    events[key].append(finite_json(line[len(prefix):]))
                    event_lines[key].append(line_number)
                except (TypeError, UnicodeError, ValueError) as error:
                    errors.append(f"{key}: unreadable observation: {error}")
    received, parse_errors = reports_in(log_path)
    errors.extend(parse_errors)
    report = received[-1] if received else None
    disposition = "unmeasured"
    last_occlusion = None
    if len(events["frames"]) == len(events["images"]) == 1:
        try:
            frame = events["frames"][0]
            window = (frame.get("main_primary_window") or {}).get("entity")
            for line_number, event in zip(event_lines["occlusion_events"], events["occlusion_events"]):
                if line_number < event_lines["frames"][0] and event.get("window") == window:
                    last_occlusion = event.get("occluded")
            disposition = correlate(frame, events["images"][0])
        except (ValueError, TypeError, AttributeError, KeyError) as error:
            errors.append(f"could not correlate screenshot with its render frame: {error}")
    else:
        errors.append("expected one same-request render frame and pixel observation")
    if len(received) != 1:
        errors.append(f"expected one exact finite gallery report, found {len(received)}")
    if result["returncode"] != 0:
        errors.append("app did not pass its original finite validity gate")
    capture = png_identity(png_path)
    if report:
        try:
            errors.extend(validate_receipt(report, ticks, args, capture, "on"))
        except (KeyError, TypeError, AttributeError) as error:
            errors.append(f"malformed gallery receipt: {error}")
    result.update(status="fail" if errors else "pass", errors=errors, classification=disposition,
                  last_occlusion_event_before_capture_frame=last_occlusion,
                  evidence_scope="scratch instrumentation, not an unmodified c46 capture",
                  report=report, screenshot=capture, combined_log=identity(log_path), **events)
    write_json(case / "summary.json", result)
    print(f"{scene}: {disposition}, exit {result['returncode']}, {result['elapsed_s']:.2f}s", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", required=True, type=Path)
    parser.add_argument("--cwd", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--scene", choices=TICKS, action="append")
    parser.add_argument("--timeout", type=positive, default=300.)
    parser.add_argument("--adapter", default="Apple M3 Max")
    parser.add_argument("--fixed-per-frame", type=int, default=4)
    parser.add_argument("--retry-unavailable", action="store_true",
                        help="Once per app, rerun only after an observed occlusion with a missing view and zeroed image.")
    args = parser.parse_args()
    if not 1 <= args.fixed_per_frame <= 16:
        parser.error("--fixed-per-frame must be in 1..16")
    args.backend, args.mode = "Metal", "ordinary"
    args.out, args.bin_dir, args.cwd = (path.resolve() for path in (args.out, args.bin_dir, args.cwd))
    scenes = list(dict.fromkeys(args.scene or TICKS))
    binaries = {}
    for scene in scenes:
        path = args.bin_dir / scene
        if not path.is_file() or b"NEXUS_METAL_FRAME " not in path.read_bytes():
            parser.error(f"expected a scratch discriminator executable: {path}")
        binaries[scene] = identity(path)
    args.out.mkdir(parents=True, exist_ok=True)
    if any(args.out.iterdir()):
        parser.error(f"evidence directory is not empty: {args.out}")
    results = []
    for scene in scenes:
        original = execute(scene, args, binaries[scene])
        retry = None
        if (args.retry_unavailable and original["status"] == "fail"
                and original["classification"] == "missing_swapchain_view_with_zeroed_screenshot"
                and original["last_occlusion_event_before_capture_frame"] is True):
            retry = execute(scene, args, binaries[scene], retry=True)
        results.append({
            "scene": scene, "first_attempt": original["status"],
            "first_attempt_classification": original["classification"],
            "observed_occluded_before_capture": original["last_occlusion_event_before_capture_frame"],
            "conditional_diagnostic_retry": retry["status"] if retry else "not_run",
        })
    passed = all(entry["first_attempt"] == "pass" for entry in results)
    write_json(args.out / "summary.json", {
        "source_revision": SOURCE, "status": "pass" if passed else "fail", "cases": results,
        "note": "Diagnostic reruns have separate evidence and never erase first-attempt failures.",
    })
    return int(not passed)


if __name__ == "__main__":
    sys.exit(main())
