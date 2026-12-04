#!/usr/bin/env python3
import pathlib, subprocess, sys, time

root = pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
out = root / 'metal-3d-capture-diagnostic' / 'sand-emitter-paced-run02'
out.mkdir(parents=True, exist_ok=False)
wrapper_log_path = out.parent / 'sand-emitter-paced-run02-driver.log'
driver = root / 'native_metal_3d_capture.py'
bindir = root / 'target-native-c46' / 'release' / 'examples'
cwd = root / 'source-metal-capture-3d-c46'
activation = root / 'activate-own-window'
command = ['python3', '-B', str(driver), '--bin-dir', str(bindir), '--cwd', str(cwd),
           '--out', str(out), '--scene', 'sand-emitter', '--fixed-per-frame', '1', '--retry-unavailable']
with wrapper_log_path.open('xb') as log:
    proc = subprocess.Popen(command, cwd=cwd, stdout=log, stderr=subprocess.STDOUT)
    app_pid = None
    exe = str(bindir / 'sand-emitter')
    deadline = time.monotonic() + 30
    while proc.poll() is None and time.monotonic() < deadline and app_pid is None:
        rows = subprocess.run(['ps', '-axo', 'pid=,ppid=,command='], capture_output=True, text=True, check=True).stdout.splitlines()
        for row in rows:
            fields = row.strip().split(None, 2)
            if len(fields) == 3 and fields[1] == str(proc.pid) and fields[2].startswith(exe + ' '):
                app_pid = fields[0]
                break
        time.sleep(0.1)
    if app_pid:
        (out / 'app-pid').write_text(app_pid + '\n')
        with (out.parent / 'sand-emitter-paced-run02-window-activation.txt').open('xb') as activation_log:
            subprocess.run([str(activation), app_pid], stdout=activation_log, stderr=subprocess.STDOUT, check=False)
    else:
        (out.parent / 'sand-emitter-paced-run02-window-activation.txt').write_text('App PID was not observed under driver before it exited or deadline.\n')
    rc = proc.wait()
(out / 'driver.exit').write_text(str(rc) + '\n')
print(f'driver_exit={rc} app_pid={app_pid} evidence={out} wrapper_log={wrapper_log_path}')
sys.exit(rc)
