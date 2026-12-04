"""Check archived payload integrity, capture signatures, fork source and every local report link."""
import gzip, hashlib, json, re, struct
from pathlib import Path
s=Path(__file__).resolve().parent
records=Path('/Users/rozgo/VeoveoAI/veoveo-docs/records')
stem='2026-12-03-nexus-bevy-joint-expansion'
d=records/(stem+'-evidence')
report=records/(stem+'.md')
manifest=json.loads((d/'manifest.json').read_text())
for f in manifest['files']:
    bs=(d/f['path']).read_bytes()
    assert f['bytes']==len(bs) and hashlib.sha256(bs).hexdigest()==f['sha256'],f['path']
    if f['path'].endswith('.gz'):bs=gzip.decompress(bs)
    if not f['path'].endswith(('.png','.patch.gz')) and len(bs)<32000000:
        assert not re.search(rb'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|(?:ghp_|github_pat_)[A-Za-z0-9_]{26,}|xox[baprs]-[0-9A-Za-z-]{18,}|AKIA[0-9A-Z]{16}|X-Amz-(?:Credential|Signature)=[^ &\n]{14,}|MIT-MAGIC-COOKIE-1\s+[a-fA-F\d]{32}',bs),f['path']
assert manifest['count']==len([p for p in d.rglob('*') if p.is_file() and p!=d/'manifest.json'])
links=re.findall(r'\[[^\]]+\]\(([^)\s]+)\)',report.read_text())
for link in links:
    if '://' not in link:assert (records/link.split('#')[0]).is_file(),link
cards=list((d/'scorecards').glob('*.json'))
accepted=[json.loads(p.read_text()) for p in cards if p.stem.split('-')[0] in ('metal','linux','webgpu')]
assert len(accepted)==12 and sum(len(c['checks']) for c in accepted)==120 and sum(c['checked_early_coordinates'] for c in accepted)==432
for c in accepted:
    assert not c['errors'],c['scene']
    src=Path(c['port']['file'])
    if src.is_absolute():src=src.relative_to(s)
    b=(d/src).read_bytes();assert len(b)==c['port']['bytes'] and hashlib.sha256(b).hexdigest()==c['port']['sha256'],src
    if c['platform']=='webgpu':assert 'rerun' in str(src)
    wrap=json.loads(b)
    cap=wrap.get('capture') or wrap['screenshot']; png=(d/src.parent/'capture.png').read_bytes()
    assert png.startswith(b'\x89PNG\r\n\x1a\n') and cap['bytes']==len(png) and cap['sha256']==hashlib.sha256(png).hexdigest()
    width,height=struct.unpack('>II',png[16:24])
    assert width>=1000 and height>=700
    if c['platform']=='linux':
        assert wrap['returncode']==0 and wrap['report']['shared_device'] and 'RTX 4090' in c['device']['adapter']
print(f"{manifest['count']} files verified, {manifest['bytes']:,} bytes, {len(links)} report links, {len(accepted)} original run records and PNGs, 120 physics checkpoints and 432 early coordinates.")
