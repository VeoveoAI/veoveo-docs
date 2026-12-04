from pathlib import Path
import collections
import hashlib
import json
import shutil
p = Path(__file__).resolve().parent
out = Path('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-03-nexus-bevy-interaction-terrain-evidence/final-review')
out.mkdir(exist_ok=True)
def read(f): return json.loads(f.read_text())
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
run = read(p/'receipt.json')
assert run['exit_code'] == 0 and read(p/'export-receipt.json')['exit_code'] == 0
events = [json.loads(line) for line in (p/'stdout.jsonl').read_text().splitlines() if line.strip()]
assert events and all(e.get('sessionID') == run['session'] for e in events)
ids = {e['part']['messageID'] for e in events if 'part' in e and 'messageID' in e['part']}
export = read(p/'session-export.json')
used = [m for m in export['messages'] if m['id'] in ids and m['type'] == 'assistant']
assert used and all(m['model']['providerID']+'/'+m['model']['id'] == run['requested_model'] for m in used)
tools = []; last_text = ''
for e in events:
    if e['type'] == 'text': last_text = e['part']['text']
    if e['type'] != 'tool_use': continue
    part = e['part']; state = part['state']
    result = state.get('output',state.get('error',''))
    if not isinstance(result,str): result=json.dumps(result)
    metadata = state.get('metadata',{}).get('metadata',{})
    times = state.get('time',{})
    tools.append(dict(tool=part['tool'],status=state.get('status'),input=state.get('input'),exit_code=metadata.get('exit'),duration_ms=times['end']-times['start'] if 'end' in times and 'start' in times else None,output_bytes=len(result.encode()),output_sha256=sha(result),output_excerpt=result[:400],truncated=metadata.get('truncated')))
assert last_text and tools
audit=dict(requested_model=run['requested_model'],session=run['session'],reused=True,seconds=run['seconds'],events=len(events),event_types=dict(collections.Counter(e['type'] for e in events)),export_verified_models=[{'id':m['id'],'model':m['model']} for m in used],events_sha256=run['stdout']['sha256'],tool_count=len(tools),tools=tools)
(out/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
(out/'verdict.txt').write_text(last_text+'\n')
for name in ['brief.txt','report-input.md','invocation.json','receipt.json','export-receipt.json','run.py','audit.py']:shutil.copy2(p/name,out/name)
# Raw output is confined to this dedicated review invocation. Retain the export
# hash only, since the reused session also contains an earlier milestone.
for name in ['stdout.jsonl','stderr.log']:shutil.copy2(p/name,out/name)
print(len(tools),'tools',len(used),'verified model messages',run['seconds'], 's')
for i,t in enumerate(tools):
 print(i+1,t['tool'],t['status'],t['exit_code'],str(t['input'])[:161], 'OUT', t['output_excerpt'][:65])
print(last_text)
