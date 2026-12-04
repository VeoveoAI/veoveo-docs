#!/usr/bin/env python3
"""Builder-owned c46 legacy Chrome qualification, with one existing task tab.

Runs the previously qualified 14 routes and two live camera/control lanes,
then runs a genuine Box Pile pick, spring drag and release on the same target.
The children use only the existing localhost DevTools relay.
"""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from urllib.parse import urlsplit

from native_legacy_regression import SCENES, validate_scene
from native_mpm_matrix import finite_json, identity, write_json


C46 = "c46fd5552d9d043e8ccd5ff137205d33b06601ef"
ROOT = Path(__file__).resolve().parent
CONTROLS = ("controls-box-pile", "controls-polyline")


def launch(script, env, log, seconds):
    start = time.monotonic()
    result = {"driver": identity(script), "returncode": None, "timed_out": False}
    with log.open("xb") as stream:
        try:
            result["returncode"] = subprocess.run(
                ["node", str(script)], env=env, stdout=stream, stderr=subprocess.STDOUT,
                timeout=seconds, check=False,
            ).returncode
        except subprocess.TimeoutExpired:
            result["timed_out"] = True
        except OSError as error:
            result["launch_error"] = str(error)
    result.update(elapsed_s=time.monotonic()-start, log=identity(log))
    return result


def legacy_results(directory, base):
    rows = []
    for slug in list(SCENES) + list(CONTROLS):
        source = directory / slug / "summary.json"
        artifacts = identity(source)
        errors = []
        if not artifacts:
            errors.append("missing current Chrome receipt")
        else:
            try:
                data = finite_json(source.read_bytes())
                address = data.get("requested_url", data.get("url", ""))
                if data.get("revision") != C46 or not address.startswith(base):
                    errors.append("receipt belongs to a different source revision or staged package URL")
                if data.get("pass") is not True:
                    errors.extend(data.get("assertion_failures") or ["Chrome lane failed"])
                if slug in SCENES and not errors:
                    errors.extend(validate_scene(slug, data["status"]))
                elif slug in CONTROLS and not errors:
                    wanted = {"camera-pan", "camera-zoom", "resumed"}
                    if slug == "controls-box-pile":
                        wanted.add("camera-orbit")
                    snapshots = {row.get("event") for row in data.get("snapshots", ())}
                    if not wanted <= snapshots:
                        errors.append(f"missing real input milestones: {sorted(wanted-snapshots)}")
            except (ValueError, TypeError, KeyError, AttributeError) as error:
                errors.append(f"invalid current Chrome receipt: {error}")
        rows.append({"slug": slug, "status": "fail" if errors else "pass",
                     "errors": errors, "receipt": artifacts})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target-id", default=os.getenv("NEXUS_CHROME_TARGET_ID"))
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--site-root", required=True, type=Path)
    parser.add_argument("--package-manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--timeout-ms", type=int, default=600_000)
    parser.add_argument("--reuse-finite-dir", type=Path,
                        help="An existing complete c46 finite+controls directory at this URL. Does not repeat those runs.")
    args = parser.parse_args()
    url = urlsplit(args.base_url)
    if (url.scheme != "http" or url.hostname not in {"127.0.0.1", "localhost"} or url.username
            or url.password or url.query or url.fragment or not url.path.endswith("/")
            or not args.target_id or args.timeout_ms < 1_000):
        parser.error("Supply an existing builder task target, localhost package directory URL and valid timeout.")
    try:
        manifest = finite_json(args.package_manifest.read_bytes())
        if manifest["catalog"]["source"] != C46 or manifest["exit_code"] != 0:
            raise ValueError("package manifest does not identify the successful c46 package")
        if (not (args.site_root / "index.html").is_file()
                or any(not (args.site_root / scene / "index.html").is_file() for scene in SCENES)):
            raise ValueError("local package is missing one or more legacy routes")
        args.out = args.out.resolve()
        args.out.mkdir(parents=True, exist_ok=True)
        if any(args.out.iterdir()):
            raise ValueError(f"choose a fresh attempt path: {args.out} is not empty")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    common = os.environ | {
        "NEXUS_CHROME_TARGET_ID": args.target_id, "NEXUS_CHROME_BASE_URL": args.base_url,
        "NEXUS_CHROME_SITE_ROOT": str(args.site_root.resolve()), "NEXUS_CHROME_REVISION": C46,
        "NEXUS_CHROME_TIMEOUT_MS": str(args.timeout_ms),
        "NEXUS_CHROME_NEW_TARGET": "0", "NEXUS_CHROME_CLOSE_TARGET": "0",
    }
    result = {"source_revision": C46, "base_url": args.base_url,
              "package_manifest": identity(args.package_manifest), "phases": {},
              "task_browser_target_managed_by": "builder"}
    legacy_dir = args.reuse_finite_dir or args.out / "legacy"
    if args.reuse_finite_dir:
        result["phases"]["legacy"] = {"reused_this_revision_and_url": str(legacy_dir)}
        pending = False
        usable_connection = True
    else:
        result["phases"]["legacy"] = launch(ROOT / "chrome_legacy_finite_c46.mjs", common | {
            "NEXUS_CHROME_OUTPUT": str(legacy_dir), "NEXUS_CHROME_SUITE": "legacy",
            "NEXUS_CHROME_DETERMINISTIC": "0", "NEXUS_CHROME_CONTROLS": "1",
        }, args.out / "legacy.log", 17*(args.timeout_ms/1000 + 90))
        aggregate = legacy_dir / "summary.json"
        summary = finite_json(aggregate.read_bytes()) if aggregate.is_file() else {}
        roi = result["phases"]["legacy"]
        pending = roi["returncode"] == 3 or summary.get("status") == "pending"
        usable_connection = bool(summary.get("cases")) and not roi["timed_out"]
    result["legacy_checks"] = legacy_results(legacy_dir, args.base_url) if usable_connection else []
    grab = args.out / "grab"
    if pending or not usable_connection:
        result["phases"]["grab"] = {"status": "not_run", "reason": "legacy lane did not have an approved task session"}
    else:
        phase = launch(ROOT / "chrome_legacy_grab_c46.mjs", common | {
            "NEXUS_CHROME_OUTPUT": str(grab), "NEXUS_PULL_MODE": "production",
            "NEXUS_PULL_PRODUCT_URL": "box-pile/",
        }, args.out / "grab.log", args.timeout_ms/1000 + 120)
        source = grab / "production/summary.json"
        row = finite_json(source.read_bytes()) if source.is_file() else {}
        active = row.get("milestones") or []
        milestones = {item.get("label") for item in active}
        methods = {(item.get("label"), item.get("method")) for item in row.get("input", ())}
        plausible = (
            row.get("revision") == C46 and row.get("url", "").startswith(args.base_url)
            and row.get("pass") is True and phase["returncode"] == 0
            and {"pick-hit", "first-applied", "drag", "released", "final"} <= milestones
            and {("shift-left-down", "Input.dispatchMouseEvent"), ("shift-left-drag", "Input.dispatchMouseEvent"),
                 ("shift-left-up", "Input.dispatchMouseEvent")} <= methods
        )
        phase.update(status="pass" if plausible else "fail", receipt=identity(source),
                     milestones=sorted(milestones), scope="actual product motion and release; no contact-causation trace")
        result["phases"]["grab"] = phase
    old = result["phases"]["legacy"]
    success = (old.get("returncode", 0) == 0 and len(result["legacy_checks"]) == len(SCENES) + len(CONTROLS)
               and all(row["status"] == "pass" for row in result["legacy_checks"])
               and result["phases"]["grab"]["status"] == "pass")
    result["status"] = "pass" if success else "pending" if pending else "fail"
    write_json(args.out / "summary.json", result)
    print(json.dumps({"status": result["status"], "legacy": len(result["legacy_checks"]),
                      "grab": result["phases"]["grab"]["status"], "summary": str(args.out / "summary.json")}))
    return {"pass": 0, "fail": 1, "pending": 3}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
