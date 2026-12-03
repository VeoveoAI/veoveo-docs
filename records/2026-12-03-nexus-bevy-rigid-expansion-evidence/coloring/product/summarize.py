#!/usr/bin/env python3
"""Summarize native Pyramid coloring scalar receipts without replacing raw logs."""

import argparse
import hashlib
import json
from pathlib import Path


def report(path):
    raw = path.read_bytes()
    prefix = b"NEXUS_PYRAMID_COLOR "
    samples = [json.loads(line[len(prefix):]) for line in raw.splitlines() if line.startswith(prefix)]
    if [sample["tick"] for sample in samples] != list(range(1, 61)):
        raise ValueError(f"{path} did not return exactly ticks 1 through 60")
    labels = {
        "flag_zero": lambda row: not row["raw_convergence"],
        "unsolved_buckets": lambda row: row["unsolved_bucket_slots"] > 0,
        "uncommitted_slots": lambda row: row["uncommitted_slots"] > 0,
        "solved_conflicts": lambda row: row["solved_conflict_incidences"] > 0,
        "clean_buckets_flag_zero": lambda row: not row["raw_convergence"]
        and not row["unsolved_bucket_slots"] and not row["solved_conflict_incidences"],
    }
    for row in samples:
        if (row["committed_but_unsolved_slots"] > row["unsolved_bucket_slots"]
                or row["uncommitted_solved_bucket_slots"] > row["uncommitted_slots"]
                or row["raw_convergence"] not in (0, 1)):
            raise ValueError(f"{path} has an inconsistent sample at tick {row['tick']}")
    return {"path": str(path), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "ticks_with_condition": {k: [row["tick"] for row in samples if check(row)] for k, check in labels.items()},
            "samples": samples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stdout", nargs="+", type=Path)
    args = parser.parse_args()
    rows = [report(path.resolve(strict=True)) for path in args.stdout]
    print(json.dumps({"cases": rows}, indent=2))


if __name__ == "__main__":
    main()
