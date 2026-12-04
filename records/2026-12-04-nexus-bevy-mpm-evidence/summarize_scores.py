"""Reduce per-scene comparison receipts into a linked, mode-specific index."""

import argparse
import json
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", action="append", required=True, metavar="LABEL=DIR")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    platforms = {}
    for source in args.source:
        label, location = source.split("=", 1)
        directory = Path(location)
        entries = platforms.setdefault(label, {})
        for path in sorted(directory.glob("*.json")):
            d = json.loads(path.read_text())
            if path.name == "summary.json" or not d.get("scene") or not isinstance(d.get("gates"), list):
                continue
            entries[d["scene"]] = {
                "source": str(path.relative_to(Path(__file__).resolve().parent)),
                "status": d["status"], "mode": d.get("mode_label"),
                "required_ticks": d.get("required_ticks"), "matched_ticks": d.get("matched_checkpoint_ticks"),
                "gates": d.get("counts"), "required_unmeasured": d.get("required_unmeasured"),
                "failures": [g for g in d["gates"] if g.get("status") == "fail"],
            }
    for name, entries in platforms.items():
        if not entries:
            raise ValueError(f"no scorecards for {name}")
    args.out.write_text(json.dumps(platforms, indent=2, allow_nan=False) + "\n")
