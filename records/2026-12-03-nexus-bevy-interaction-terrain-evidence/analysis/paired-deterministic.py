"""Repeat the complete deterministic upstream 2D control and run the shipping Bevy app on the same ten ticks."""
import json,platform,subprocess as sub,runpy,sys
from pathlib import Path
s=Path(__file__).resolve().parent
if sys.argv[1]=='direct':
 spec=json.loads((s/'reference-runs/polyline/palette-deterministic-locked/summary.json').read_text());src=s/'upstream-palette-deterministic';exe=s/'reference-runs/polyline/palette-deterministic-locked/all_examples2'
 for n in (1,2):
  target=s/'reference-runs/polyline'/f'deterministic-{n}.log'
  with target.open('wb') as f:sub.run([sys.executable,str(s/'run-direct.py'),'polyline',str(n),str(exe),'--source',str(src),'--expected-revision',spec['rev'],'--label',f'deterministic-repeat-{n:02}','--deterministic'],stdout=f,stderr=sub.STDOUT,check=True)
elif sys.argv[1]=='port':
 rev=sys.argv[2];linux=platform.system()=='Linux';slug=rev[:7];src=s/'source'/('terrain-'+slug) if linux else s/('nexus-'+slug);platform_id='linux' if linux else 'metal';exe=s/'builds'/(slug+'-full-'+platform_id+'-native')/'frozen-polyline'
 dest=s/('linux-runs' if linux else 'product-runs')/slug/'deterministic/polyline';passed=runpy.run_path(str(s/'terrain-native.py'))['run']('polyline',src,exe,rev,dest,False,True);raise SystemExit(not passed)
