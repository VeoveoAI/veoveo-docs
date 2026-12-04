"""Compare the original five historical samples in a run that also requested three later checkpoints."""
from pathlib import Path
import json,subprocess,sys
s=Path(__file__).resolve().parent
src=s/'chrome-dynamic-stable/dynamic-insertion/summary.json';full=json.loads(src.read_text()); data=full['status'];points=data['checkpoints']
assert full['pass'] and not full['assertion_failures'] and data['complete'] and data['submitted_tick']==1000
assert [p['tick'] for p in points]==[1,2,3,60,240,600,999,1000]
fixed={1,2,3,999,1000};data['checkpoints']=[p for p in points if p['tick'] in fixed]
selected=src.with_name('historical-five.json');selected.write_text(json.dumps(full,indent=2)+'\n')
base=Path('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-02-nexus-bevy-gallery-evidence')
refs=sorted((base/'upstream-runs/dynamic-insertion').glob('repeat-0[12]/combined.log'))
assert len(refs)==2
subprocess.run([sys.executable,str(base/'analysis/compare.py'),'--scene','dynamic-insertion','--upstream',*map(str,refs),'--port',str(selected),'--platform','chrome'],check=True)
