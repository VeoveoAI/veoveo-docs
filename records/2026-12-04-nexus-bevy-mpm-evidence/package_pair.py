"""Build two web packages from one frozen revision and record observed size and time."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

from catalog_parity import audit


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def build(source, out, target, mode):
    page_root = out / mode
    if page_root.exists():
        raise ValueError(f"need a fresh destination: {page_root}")
    log = out / (mode + ".log")
    argv = ["sh", "crates/bevy_nexus3d/web/package-gallery.sh", str(page_root), mode]
    start = time.monotonic()
    record = {"mode": mode, "argv": argv, "started": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "source": str(source), "target_cache": str(target)}
    with log.open("wb") as stream:
        run = subprocess.run(argv, cwd=source, env={**os.environ, "CARGO_TARGET_DIR": str(target)},
                             stdout=stream, stderr=subprocess.STDOUT)
    record.update(exit_code=run.returncode, elapsed_s=round(time.monotonic() - start, 3),
                  log_bytes=log.stat().st_size, log_sha256=digest(log))
    if run.returncode == 0:
        record["catalog"] = audit(source, page_root)
        record["modules"] = {str(p.relative_to(page_root)): {"bytes": p.stat().st_size, "sha256": digest(p)}
                             for p in sorted(page_root.rglob("*.wasm"))}
        expected_modules = 2 if mode == "shared" else 29
        assert len(record["modules"]) == expected_modules
    (out / (mode + ".json")).write_text(json.dumps(record, indent=2) + "\n")
    return run.returncode


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("modes", nargs="+", choices=["shared", "standalone"])
    cfg = parser.parse_args()
    cfg.out.mkdir(parents=True, exist_ok=True)
    for mode in cfg.modes:
        err = build(cfg.source.resolve(), cfg.out.resolve(), cfg.target.resolve(), mode)
        if err:
            raise SystemExit(err)
