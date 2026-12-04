#!/usr/bin/env python3
"""Offline packaging layout test using synthetic Cargo and wasm-bindgen commands."""

import argparse
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import time


WEB = Path("crates/bevy_nexus3d/web")
OLD = "c46fd5552d9d043e8ccd5ff137205d33b06601ef"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("checkout", type=Path)
parser.add_argument("fresh_fixture_output", type=Path)
args = parser.parse_args()
repo, root = args.checkout.resolve(), args.fresh_fixture_output.resolve()
root.mkdir(parents=True)
new, old, tools = (root / name for name in ("candidate", "baseline", "tools"))
tools.mkdir()
for path in (new, old):
    (path / WEB).mkdir(parents=True)
for filename in ("package-gallery.sh", "gallery-index.html", "gallery.html"):
    shutil.copyfile(repo / WEB / filename, new / WEB / filename)
    data = subprocess.check_output(["git", "show", f"{OLD}:{WEB / filename}"], cwd=repo)
    (old / WEB / filename).write_bytes(data)

(te := tools / "cargo").write_text(f"""#!{sys.executable}
import os, sys
if os.environ.get('NEXUS_MOCK_FAIL_3D') and 'bevy_nexus3d' in sys.argv:
    raise SystemExit(27)
""")
te.chmod(0o700)
(te := tools / "wasm-bindgen").write_text(f"""#!{sys.executable}
from pathlib import Path
import os, sys
source = Path(sys.argv[-1]).stem
if os.environ.get('NEXUS_MOCK_FAIL_BINDGEN_3D') and source == 'gallery-3d':
    raise SystemExit(28)
dest = Path(sys.argv[sys.argv.index('--out-dir')+1])
dest.mkdir(parents=True,exist_ok=True)
(dest/'nexus_gallery.js').write_text('synthetic mock JS for '+source+'\\n')
(dest/'nexus_gallery_bg.wasm').write_bytes(b'synthetic mock WASM for '+source.encode()+b'\\n')
""")
te.chmod(0o700)


(te := tools / "mv").write_text(f"""#!{sys.executable}
from pathlib import Path
import os, sys, time
hold = os.environ.get('NEXUS_MOCK_HOLD_PUBLISH')
if hold and Path(sys.argv[-1]).as_posix().endswith('/_wasm/2d/nexus_gallery.js'):
    signal = Path(hold)
    signal.with_suffix('.started').touch()
    deadline = time.monotonic()+15
    while not signal.is_file() and time.monotonic() < deadline:
        time.sleep(.02)
    if not signal.is_file():
        raise SystemExit(81)
record = os.environ.get('NEXUS_MOCK_OBSERVE_PUBLISH')
if record:
    Path(record).touch()
os.execv({shutil.which("mv")!r}, [{shutil.which("mv")!r}, *sys.argv[1:]])
""")
te.chmod(0o700)
(te := tools / "mkdir").write_text(f"""#!{sys.executable}
from pathlib import Path
import os, sys
marker = os.environ.get('NEXUS_MOCK_EXPECT_LOCK')
if marker and sys.argv[-1].endswith('.nexus-gallery.lock'):
    Path(marker).touch()
os.execv({shutil.which("mkdir")!r}, [{shutil.which("mkdir")!r}, *sys.argv[1:]])
""")
te.chmod(0o700)


def launch(work, name, output, profile=None, extra_env=None):
    env = os.environ | {"PATH": f"{tools}{os.pathsep}{os.environ['PATH']}"} | (extra_env or {})
    argv = ["sh", str(work / WEB / "package-gallery.sh"), str(output)]
    if profile:
        argv.append(profile)
    with (root / f"{name}.log").open("xb") as log:
        return subprocess.Popen(argv, cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT)


def pack(work, name, output, profile=None, fail=None):
    child = launch(work, name, output, profile, {fail: "1"} if fail else None)
    code = child.wait(timeout=90)
    assert (code != 0) if fail else (code == 0), (name, code)


def await_file(path, child):
    deadline = time.monotonic()+10
    while not path.exists() and time.monotonic() < deadline and child.poll() is None:
        time.sleep(.03)
    assert path.exists(), (path, child.poll())


def contents(directory):
    return {p.relative_to(directory).as_posix(): p.read_bytes()
            for p in directory.rglob("*") if p.is_file()}


shared_ref = root / "shared-reference"
standalone_ref = root / "standalone-reference"
root_path = root / "in-place"
pack(old, "old-shared", shared_ref, "shared")
pack(old, "old-standalone", standalone_ref, "standalone")
shared, standalone = contents(shared_ref), contents(standalone_ref)
assert len(shared) == 34 and len(standalone) == 88, (len(shared), len(standalone))
pack(new, "make-default-shared", root_path)
assert contents(root_path) == shared
sentinels = {
    "user.txt": b"keep a root file",
    "box-pile/user.css": b"keep a scene file",
    "_wasm/2d/user.js": b"keep a file in the shared asset directory",
    "independent/nexus_gallery.js": b"keep matching basename outside generated paths",
}
for path, data in sentinels.items():
    location = root_path / path
    location.parent.mkdir(parents=True, exist_ok=True)
    location.write_bytes(data)
pack(new, "fail-3d-build-before-publication", root_path, "standalone", "NEXUS_MOCK_FAIL_3D")
assert contents(root_path) == shared | sentinels
pack(new, "publish-standalone", root_path, "standalone")
assert contents(root_path) == standalone | sentinels
pack(new, "fail-3d-bindgen-before-publication", root_path, "shared", "NEXUS_MOCK_FAIL_BINDGEN_3D")
assert contents(root_path) == standalone | sentinels
pack(new, "return-to-default-shared", root_path)
assert contents(root_path) == shared | sentinels
alias = root / "gallery alias"
alias.symlink_to(root_path.name, target_is_directory=True)
pack(new, "publish-standalone-via-alias", alias, "standalone")
assert alias.is_symlink() and alias.readlink() == Path(root_path.name)
assert contents(root_path) == standalone | sentinels
pack(new, "fail-3d-build-via-alias", alias, "shared", "NEXUS_MOCK_FAIL_3D")
assert alias.is_symlink() and contents(root_path) == standalone | sentinels

release_first = root / "first.release"
lock_attempt = root / "second.lock-attempt"
second_publish = root / "second.first-overwrite"
first = launch(new, "concurrent-shared-via-alias", alias, "shared",
               {"NEXUS_MOCK_HOLD_PUBLISH": str(release_first)})
second = None
try:
    await_file(release_first.with_suffix(".started"), first)
    lock_path = root / f".{root_path.name}.nexus-gallery.lock"
    assert lock_path.is_dir()
    second = launch(new, "concurrent-standalone-direct", root_path, "standalone", {
        "NEXUS_MOCK_EXPECT_LOCK": str(lock_attempt), "NEXUS_MOCK_OBSERVE_PUBLISH": str(second_publish),
    })
    await_file(lock_attempt, second)
    time.sleep(.15)
    assert second.poll() is None and not second_publish.exists(), "publication overlapped while first owns lock"
finally:
    release_first.touch()
    assert first.wait(timeout=30) == 0
    if second is not None:
        assert second.wait(timeout=30) == 0
assert second_publish.exists()
assert contents(root_path) == standalone | sentinels
assert alias.is_symlink()
assert not list(root.glob(".nexus-gallery.*")), "staging directory leaked"
assert not list(root.glob(".*.nexus-gallery.lock")), "publication lock leaked"
report = {
    "scope": "synthetic build and bundle commands; product shell, HTML, and filesystem operations are real",
    "shared_files_match_previous": len(shared),
    "standalone_files_match_previous": len(standalone),
    "preserved_sentinels": sorted(sentinels),
    "passed": ["default shared match", "failed build preserved prior snapshot",
               "shared to standalone removed only old bundles", "failed bindgen preserved prior snapshot",
                "standalone to shared removed only old bundles", "staging cleaned up",
               "root directory alias preserved", "failed alias-side build preserved prior snapshot",
               "alias and direct path publications serialized and yielded one complete profile"],
}
(root / "summary.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps(report))
