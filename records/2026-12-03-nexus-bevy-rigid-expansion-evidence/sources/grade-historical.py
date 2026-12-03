"""Reapply existing numerical tolerances and retained native reference processes."""
from argparse import ArgumentParser
from pathlib import Path
import json,subprocess,sys
ap=ArgumentParser()
ap.add_argument('scene')
ap.add_argument('platform',choices=['native','chrome'])
ap.add_argument('summary',type=Path)
a=ap.parse_args()
base=Path('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-02-nexus-bevy-gallery-evidence')
refs=sorted((base/'upstream-runs'/a.scene).glob('repeat-0[12]*/combined.log'))
assert len(refs)==2
cmd=[sys.executable,str(base/'analysis/compare.py'),'--scene',a.scene,'--upstream',*map(str,refs),'--port',str(a.summary),'--platform',a.platform]
p=subprocess.run(cmd,capture_output=True,check=True)
result=json.loads(p.stdout)
assert result['checked_scalars']>0
sys.stdout.buffer.write(p.stdout)
raise SystemExit(bool(result['out_of_tolerance']))
