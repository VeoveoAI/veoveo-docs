#!/usr/bin/env python3
import datetime, json, pathlib, subprocess, time

root = pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
out = root / 'native-late-activation-sand-emitter-v3'
out.mkdir(parents=True, exist_ok=False)
binary = root / 'native-c46-official-preserved' / 'sand-emitter'
image = out / 'capture.png'
argv = [str(binary), '--deterministic', 'false', '--probe-ticks', '1,11,21,1381,1391',
        '--fixed-per-frame', '16', '--screenshot', str(image)]
threshold_cpu_seconds = 12.5
with (out / 'stdout-stderr.log').open('xb') as log:
    proc = subprocess.Popen(argv, cwd=root / 'source-c46', stdout=log, stderr=subprocess.STDOUT)
    (out / 'pid').write_text(f'{proc.pid}\n')
    start = time.monotonic()
    activation_at = None
    activated = False
    while proc.poll() is None:
        raw = subprocess.run(['ps', '-o', 'time=', '-p', str(proc.pid)],
                             capture_output=True, text=True, check=False).stdout.strip()
        try:
            parts = raw.split(':')
            cpu_seconds = float(parts[-1]) + (int(parts[-2]) * 60 if len(parts) >= 2 else 0)
            if len(parts) >= 3:
                cpu_seconds += int(parts[-3]) * 3600
        except (ValueError, IndexError):
            cpu_seconds = 0.0
        if not activated and cpu_seconds >= threshold_cpu_seconds:
            activation_at = {'wall_seconds': round(time.monotonic() - start, 3),
                             'process_cpu_seconds': cpu_seconds,
                             'threshold_cpu_seconds': threshold_cpu_seconds,
                             'utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
            with (out / 'window-activation.txt').open('xb') as activation_log:
                subprocess.run([str(root / 'activate-own-window'), str(proc.pid)],
                               stdout=activation_log, stderr=subprocess.STDOUT, check=False)
            activated = True
        time.sleep(0.1)
    rc = proc.wait()
(out / 'exit').write_text(f'{rc}\n')
(out / 'activation-time.json').write_text(json.dumps({
    'activated_once': activated, 'activation': activation_at, 'fixed_per_frame': 16,
    'requested_ticks': [1,11,21,1381,1391], 'binary': str(binary),
}, indent=2) + '\n')
print(f'exit={rc} activated_once={activated} activation={activation_at} evidence={out}')
