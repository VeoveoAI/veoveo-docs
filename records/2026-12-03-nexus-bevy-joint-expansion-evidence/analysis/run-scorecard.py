from pathlib import Path
import argparse,json,subprocess,sys
s=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('platform');ap.add_argument('scene',choices=['pendulum','prismatic']);ap.add_argument('selection',choices=['primary','tail']);ap.add_argument('summary',type=Path);a=ap.parse_args()
refs=s/'reference-runs'/a.scene;suffix='corrected-topology' if a.scene=='pendulum' else 'corrected-slug';source=[refs/f'repeat-{i:02}-{suffix}'/'summary.json' for i in (1,2)];result=subprocess.run([sys.executable,str(s/'compare-joints.py'),a.scene,a.selection,a.platform,str(a.summary),*map(str,source)],capture_output=True);
if result.stderr:sys.stderr.buffer.write(result.stderr)
if result.stdout:
 out=s/'scorecards'/f'{a.platform}-{a.scene}-{a.selection}.json';out.write_bytes(result.stdout);j=json.loads(result.stdout);print(a.platform,a.scene,a.selection,len(j['checks']),j['checked_early_coordinates'],j['worst_early_distance_outside_reference_m'],j['errors'][:12]);
raise SystemExit(result.returncode)
