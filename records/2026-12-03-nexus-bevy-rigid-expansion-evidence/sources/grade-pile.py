"""Check the five selected bounds/pose payloads against retained same-backend controls."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('platform', choices=['chrome', 'native'])
parser.add_argument('summary', type=Path)
args = parser.parse_args()
source = Path('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-03-nexus-bevy-hardening-evidence/pile-friction')
reference_path = source / ('native-binary32.json' if args.platform == 'native' else 'binary32.json')
reference = json.loads(reference_path.read_bytes())
expected = reference['profiles']['full']['checkpoints'] if args.platform == 'native' else reference['results']
wrapper = json.loads(args.summary.read_bytes())
actual = wrapper.get('report') or wrapper.get('status') or wrapper.get('final') or wrapper
assert actual['complete'] and not actual['error'] and actual['shared_device'] and actual['deterministic']
rows = []
for old, new in zip(expected, actual['checkpoints'], strict=True):
    obs = new['observation']
    assert new['tick'] == obs['tick'] == old['tick']
    assert obs['first_invalid_tick'] is None and not obs['discarded'] and not obs['missing']
    words = [n for p in obs['body_origin_bounds'] for n in p]
    for pose in obs['poses']:
        words.extend(pose['translation'])
        words.extend(pose['rotation'])
    assert len(words) == 34
    digest = hashlib.sha256(struct.pack('<34f', *words)).hexdigest()
    ref_sha = old.get('sha256') or old['little_endian_sha256']
    row = dict(tick=new['tick'], words=len(words), sha256=digest, expected_sha256=ref_sha,
               pairs=obs['collision_pairs'], expected_pairs=old['pairs'],
               coloring=new['diagnostics']['physics'].get('coloring'))
    row['matched'] = row['sha256'] == ref_sha and row['pairs'] == row['expected_pairs']
    rows.append(row)
result = dict(platform=args.platform, run_sha256=hashlib.sha256(args.summary.read_bytes()).hexdigest(),
              reference=reference_path.name, reference_sha256=hashlib.sha256(reference_path.read_bytes()).hexdigest(),
              valid=all(r['matched'] for r in rows), checkpoints=rows)
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['valid'] else 1)
