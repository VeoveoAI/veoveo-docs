"""Relate actual OS or browser event time to instrumented post-solve poses and an untreated control."""
import argparse,json,datetime
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('score',type=Path);p.add_argument('events',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
score=json.loads(a.score.read_text());events=json.loads(a.events.read_text());events=(events.get('events') or events.get('input')) if isinstance(events,dict) else events
find=lambda name:next((e['wall_us'] for e in events if (e.get('event') or e.get('label'))==name),None)
down=find('left_down') or find('shift-left-down');up=find('left_up') or find('shift-left-up');move=find('drag_move') or find('drag_point') or find('shift-left-drag')
assert all(x is not None for x in (down,move,up)) and down<move<up
rows=[r for r in score['rows'] if r.get('real_sample_us')];first=next(r for r in rows if r['tick']==score['first_applied_tick'])
samples={}
for threshold in (.0001,.001,.01,.1):
 row=next((r for r in rows if r['real_sample_us']>=move and r['actor']['pos_delta_m']>=threshold),None)
 if row:samples[str(threshold)]={'after_drag_ms':round((row['real_sample_us']-move)/1000,3),'after_button_ms':round((row['real_sample_us']-down)/1000,3),'tick':row['tick'],'observed_delta_m':row['actor']['pos_delta_m']}
rr=next((r for r in rows if r['tick']==score['released_tick']),None)
out={'events':str(a.events),'score':str(a.score),'clock':'wall microseconds from input post and before diagnostic GPU readback after submitted solver step','button_to_first_applied_step_observation_ms':round((first['real_sample_us']-down)/1000,3),'pointer_move_to_response_by_position_threshold_m':samples,'mouseup_to_released_observation_ms':round((rr['real_sample_us']-up)/1000,3) if rr else None,'pick_request_to_async_result_ms':score['pick']['latency_ms'],'note':'Instrumented timings include input/frame scheduling. The app-reported pick includes queueing, GPU execution and async readback.'}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
