#!/usr/bin/env python3
"""Audit absolute mesh timestamps without altering benchmark receipts."""

import argparse
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
import statistics
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "benchmark-report"))
from report import file_identity, receipt_file

LIVE = [1, *range(60, 601, 60)]
PAUSED = [1, 30, 60, 90, 120]
BEVY = [f"{host}{mode}-presented-gpu" for host in ("native-single", "native-multi", "chrome-wasm")
        for mode in ("", "-paused")]
DIRECT = ["native-direct-gpu", "chrome-direct-gpu"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def stats(values):
    values = sorted(values)
    return {"samples": len(values), "median_ms": statistics.median(values) if values else None,
            "p95_ms": values[math.ceil(len(values) * .95) - 1] if values else None}


def mesh_row(sample, stage, key):
    raw = sample["raw"]
    start, end = int(raw["begin"]), int(raw["end"])
    period = raw["period_ns"]
    reason = raw["unavailable_reason"]
    reported = sample["ms"]
    require(start >= 0 and end >= 0 and math.isfinite(period) and period > 0,
            f"invalid raw timestamp: {sample}")
    if end > start:
        expected = (end - start) * period / 1_000_000
        require(isinstance(reported, (int, float)) and math.isclose(reported, expected),
                f"duration inconsistent with raw timestamps: {sample}")
        require(reason is None, f"unexpected unavailable reason: {sample}")
    else:
        require(reported is None and bool(reason), f"nonpositive endpoints marked available: {sample}")
    return {"stage": stage, "index": sample[key], "raw": raw, "reported_ms": reported,
            "qualified_ms": reported, "unavailable_reason": reason}


def mesh_audit(payload, paused):
    bench = payload["benchmark"]
    live_samples = bench["mesh_pose_gpu_pass"]["samples"]
    require([sample["tick"] for sample in live_samples] == LIVE, "unexpected live tick sequence")
    rows = [mesh_row(sample, "live", "tick") for sample in live_samples]
    if paused:
        window = bench["paused_window"]
        require(window["solver_tick"] == 600 and window["render_frames"] == 120
                and window["exact_after_observation_matches_before"] is True,
                "paused window failed exact-tick check")
        samples = window["mesh_gpu_pass"]["samples"]
        require([sample["paused_frame"] for sample in samples] == PAUSED, "unexpected paused frame sequence")
        require(all(sample["solver_tick"] == 600 for sample in samples), "a paused sample advanced physics")
        rows.extend(mesh_row(sample, "paused", "paused_frame") for sample in samples)
    found = defaultdict(list)
    for row in rows:
        raw = row["raw"]
        if row["reported_ms"] is not None:
            found[(raw["begin"], raw["end"], raw["period_ns"])].append(row)
    repeated = []
    for (begin, end, period), entries in found.items():
        if len(entries) > 1:
            members = []
            for row in entries:
                row["qualified_ms"] = None
                row["unavailable_reason"] = "same positive absolute timestamp interval used by multiple sample tags"
                members.append({"stage": row["stage"], "index": row["index"]})
            repeated.append({"begin": begin, "end": end, "period_ns": period, "members": members})
    usable = lambda row: row["qualified_ms"] is not None
    return {
        "samples": rows,
        "timestamp_interval_duplicates": repeated,
        "classification": dict(Counter(row["unavailable_reason"] or "qualified" for row in rows)),
        "live_warm_ms": stats(row["qualified_ms"] for row in rows
                              if row["stage"] == "live" and row["index"] > 120 and usable(row)),
        "paused_ms": stats(row["qualified_ms"] for row in rows if row["stage"] == "paused" and usable(row)),
    }


def bevy_solver_audit(payload):
    samples = {}
    for receipt in [*payload["checkpoints"], payload]:
        step = receipt.get("gpu_step_timing")
        if step is None:
            continue
        tick = step["tick"]
        require(step == samples.setdefault(tick, step), f"solver step {tick} has conflicting aggregate samples")
    return {"samples": len(samples), "raw_endpoints_present": False,
            "rows": list(samples.values()), "terminal": payload.get("gpu_step_timing")}


def matrix_audit(root):
    counts = Counter()
    cases = {}
    for name in [*BEVY, *DIRECT]:
        path = root / name
        summary = json.loads((path / "summary.json").read_text())
        identity = file_identity(path / "stdout.log")
        require(identity["sha256"] == summary["raw_stdout"]["sha256"]
                and identity["bytes"] == summary["raw_stdout"]["bytes"], f"raw receipt identity mismatch: {path}")
        _, payload = receipt_file(path / "stdout.log")
        require(payload == summary["report"], f"summary differs from raw receipt: {path}")
        require(summary["exit_code"] == 0 and payload["complete"] is True and payload["error"] is None,
                f"failed benchmark receipt: {path}")
        row = {"raw_receipt": identity, "binary_or_wasm_assets": summary["assets"]}
        if name in BEVY:
            row["mesh"] = mesh_audit(payload, "-paused-" in name)
            counts.update(row["mesh"]["classification"])
            row["solver"] = bevy_solver_audit(payload)
        else:
            samples = payload["benchmark"]["gpu_solver_samples"]
            require([sample["tick"] for sample in samples] == LIVE, "unexpected direct sample sequence")
            row["solver"] = {"samples": len(samples), "raw_endpoints_present": False, "rows": samples}
        cases[name] = row
    return {"audit_scope": "six Bevy mesh streams and two direct solver streams in the accepted matrix",
            "mesh_classification": dict(counts), "mesh_sample_count": sum(counts.values()), "cases": cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="final matrix directory, or fresh native stdout.log with --fresh")
    parser.add_argument("--fresh", action="store_true", help="inspect the separate single-threaded fresh-query run")
    args = parser.parse_args()
    path = args.path.resolve(strict=True)
    if args.fresh:
        _, payload = receipt_file(path)
        require(payload["complete"] is True and payload["error"] is None
                and payload["benchmark"]["bevy_multi_threaded"] is False,
                "fresh run did not complete as native single-threaded")
        evidence = {"raw_receipt": file_identity(path), "mesh": mesh_audit(payload, True)}
    else:
        evidence = matrix_audit(path)
    print(json.dumps(evidence, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
