from pathlib import Path
import json,math,struct,sys
s=Path(__file__).resolve().parent;direct=json.loads((s/'reference-runs/polyline/palette-study-locked/summary.json').read_text());a={r['variant']:r['observation'] for r in direct['runs']}
apps={'shipping16':json.loads((s/'product-runs/2a970b7/full/polyline/summary.json').read_text())['report']['checkpoints'][:3]}
for p in (s/'product-runs').glob('palette-study-*/summary.json'):
 apps.update({f"probe{r['color']}":r['report']['checkpoints'] for r in json.loads(p.read_text())['runs'] if r['report']['complete']})
result=[]
for name,cp in apps.items():
 for variant,obs in a.items():
  if len(obs)<3:continue
  row=[]
  for b,o in zip(cp,obs[:3],strict=True):
   direct_by_name={i['name']:i for i in o['subjects']};diffs=[];exact=0
   for pose in b['observation']['poses']:
    d=direct_by_name[pose['name']]
    for x,y in zip(pose['translation'],d['translation'],strict=True):diffs.append(abs(x-y));exact+=struct.pack('f',x)==struct.pack('f',y)
   row.append({'tick':o['tick'],'exact32':exact,'max_abs_m':max(diffs)})
  result.append({'app':name,'reference':variant,'early':row})
(s/'scorecards/color-study.json').write_text(json.dumps(result,indent=2)+'\n')
for row in result:print(row['app'],row['reference'],' '.join(f"{p['exact32']}/8 {p['max_abs_m']*1000:.3f}mm" for p in row['early']))
