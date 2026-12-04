"""Quantify every authored hinge and both complete sampled slider chains in each direct control."""
from argparse import ArgumentParser
from importlib import util
import json
import math
from pathlib import Path

here=Path(__file__).resolve().parent
spec=util.spec_from_file_location('comparison',here/'compare-joints.py');comparison=util.module_from_spec(spec);spec.loader.exec_module(comparison)
ap=ArgumentParser();ap.add_argument('scene',choices=('pendulum','prismatic'));ap.add_argument('receipt',type=Path);args=ap.parse_args();w=json.loads(args.receipt.read_text());records=w.get('records') or w.get('rows') or w.get('receipts');assert [r['tick'] for r in records]==comparison.TICKS
assert w.get('returncode',w.get('exit_code',0))==0 and not w.get('validation_errors')
selections=['primary'] if args.scene=='pendulum' else ['primary','tail'];data={}
for sel in selections:
    ns=list(range(21 if args.scene=='pendulum' else 11));labels=comparison.names(args.scene,sel,ns,True); maxima={}; travel_extrema={};measurements=[]
    for row in records:
        poses={p['name']:p for p in row['subjects']};bodies={n:poses[name] for n,name in zip(ns,labels,strict=True)}; ms=comparison.metrics(args.scene,sel,bodies)
        for k,x in ms.items():
            _,name=k.split('/'); assert math.isfinite(x)
            if name=='travel_m':
                if k not in travel_extrema:travel_extrema[k]=[x,x]
                travel_extrema[k]=[min(travel_extrema[k][0],x),max(travel_extrema[k][1],x)]
            elif name not in maxima or maxima[name]['max']<abs(x):maxima[name]={'max':abs(x),'tick':row['tick'],'body':k.split('/')[0]}
        measurements.append({'tick':row['tick'],'metrics':ms,'tip':bodies[ns[-1]]['translation'],'pairs':row['broad_pairs_gpu'],'capacity':row['pair_capacity']})
    data[sel]={'largest_absolute_errors':maxima,'travel_ranges_m':travel_extrema,'samples':measurements}
print(json.dumps({'scene':args.scene,'input':comparison.identity(args.receipt),'direct':data},indent=2,allow_nan=False))
