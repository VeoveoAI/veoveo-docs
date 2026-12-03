#!/usr/bin/env python3
"""Drive two already-built scratch fixture binaries serially and preserve evidence."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import os
import subprocess
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('example_directory', type=Path)
parser.add_argument('fresh_output_directory', type=Path)
parser.add_argument('--fixed-per-frame', type=int, default=4)
options = parser.parse_args()
output = options.fresh_output_directory.resolve()
output.mkdir(parents=True, exist_ok=False)
expected = ['Pause', 'Compact', 'Expand', 'Expanded', 'Hide', 'Hidden', 'Step', 'Show']
cases = []
for name, dimension in [('dam-break', 2), ('box-pile', 3)]:
    case = output / name
    case.mkdir()
    executable = (options.example_directory / name).resolve()
    args = [str(executable), '--fixed-per-frame', str(options.fixed_per_frame)]
    log = case / 'combined.log'
    started = time.monotonic()
    errors = []
    return_code = None
    with log.open('wb') as stream:
        try:
            return_code = subprocess.run(
                args, stdout=stream, stderr=subprocess.STDOUT,
                env={**os.environ, 'NEXUS_GALLERY_INPUT_DIR': str(case)},
                timeout=230, check=False,
            ).returncode
        except (OSError, subprocess.TimeoutExpired) as error:
            errors.append(str(error))
    measurements = None
    captures = []
    if return_code != 0:
        errors.append(f'fixture exit code {return_code}')
    try:
        measurements = json.loads((case / 'fixture.json').read_text())
        if measurements.get('error') is not None:
            errors.append(measurements['error'])
        actual = [row['action'] for row in measurements['actions']]
        if actual != expected + (['Orbit'] if dimension == 3 else []) + ['Pan', 'Zoom', 'Resume']:
            errors.append(f'incomplete observed action sequence: {actual}')
        if sum(measurements['step_frame_fixed_iterations']) != 1:
            errors.append('single-step iterations do not total one')
        for label in ('compact', 'expanded', 'hidden'):
            filename = case / f'{label}.png'
            png = filename.read_bytes()
            if png[:8] != b'\x89PNG\r\n\x1a\n' or len(png) < 1024:
                errors.append(f'{label} is not a meaningful PNG')
            captures.append({'label': label, 'path': str(filename), 'bytes': len(png), 'sha256': sha256(png).hexdigest()})
        if len({capture['sha256'] for capture in captures}) != 3:
            errors.append('expected three distinct HUD captures')
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(str(error))
    result = {
        'scenario': name, 'dimension': dimension, 'command': args,
        'exit_code': return_code, 'seconds': round(time.monotonic() - started, 3),
        'log_bytes': log.stat().st_size, 'log_sha256': sha256(log.read_bytes()).hexdigest(),
        'screenshot_files': captures, 'report': measurements,
        'failures': errors, 'pass': not errors,
    }
    (case / 'summary.json').write_text(json.dumps(result, indent=2) + '\n')
    cases.append({key: result[key] for key in ('scenario', 'seconds', 'exit_code', 'pass', 'failures')})
(output / 'summary.json').write_text(json.dumps(cases, indent=2) + '\n')
print(json.dumps(cases))
raise SystemExit(0 if all(case['pass'] for case in cases) else 1)
