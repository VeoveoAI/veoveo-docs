#!/usr/bin/env python3
"""Compare actual direct and Bevy Planar Sand browser receipts at 1/60/180."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

from native_mpm_matrix import identity, write_json


REF = "523fe683f1a173b607bde9c219efc8a55f13127b"
SCENE = "sand-2d"
TICKS = [1, 60, 180]
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("direct_chrome_run", type=Path)
cli.add_argument("bevy_chrome_run", type=Path)
cli.add_argument("fresh_output_directory", type=Path)
args = cli.parse_args()
dest = args.fresh_output_directory
dest.mkdir(parents=True)
direct = json.loads(args.direct_chrome_run.read_bytes()).get("final") or {}
source = {
    "raw_direct_receipt": identity(args.direct_chrome_run), "bevy_receipt": identity(args.bevy_chrome_run),
    "required_exact_ticks": TICKS,
}
ok = (
    direct.get("scenario") == SCENE and direct.get("reference_revision") == REF
    and direct.get("complete") is True and "error" in direct and direct["error"] is None
    and direct.get("deterministic") is True and direct.get("device", {}).get("backend") == "BrowserWebGpu"
    and direct.get("submitted_tick") == direct.get("completed_tick") == TICKS[-1]
    and [row.get("tick") for row in direct.get("checkpoints", ())] == TICKS
)
source["direct_receipt_qualified"] = ok
write_json(dest / "input-receipts.json", source)
if not ok:
    sys.exit("Incomplete or non-Chrome independent direct receipt; no physical comparison executed.")
direct_file = dest / "direct-checkpoints.json"
write_json(direct_file, direct)
argv = [sys.executable, "-B", str(Path(__file__).with_name("compare_mpm.py")),
        "--scene", SCENE, "--mode", "deterministic", "--platform", "Chrome BrowserWebGpu",
        "--direct", str(direct_file), "--bevy", str(args.bevy_chrome_run),
        "--out", str(dest / "score.json")]
sys.exit(subprocess.run(argv, check=False).returncode)
