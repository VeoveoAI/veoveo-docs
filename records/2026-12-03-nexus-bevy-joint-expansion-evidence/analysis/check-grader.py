from pathlib import Path
import importlib.util,math,json
s=Path(__file__).resolve().parent;spec=importlib.util.spec_from_file_location('m',s/'compare-joints.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
origin=[0,0,0];identity=[0,0,0,1];q=[0,0,math.sqrt(.5),math.sqrt(.5)];parent=dict(translation=origin,rotation=identity)
# A rotated hinge link whose left face anchor still coincides with the root.
child=dict(translation=[0,1.6,0],rotation=q);good=m.metrics('pendulum','primary',{0:parent,1:child}); assert abs(good['1/hinge_anchor_error_m'])<1e-10
broken=m.metrics('pendulum','primary',{0:parent,1:dict(translation=[0,2.1,0],rotation=q)});assert abs(broken['1/hinge_anchor_error_m']-.5)<1e-10
# A slider at -1.25 m of travel and a different slider outside the limit by .5 m.
def slider(s):return dict(translation=[s*math.sqrt(.5),s*math.sqrt(.5),1],rotation=[0,0,0,-1])
within=m.metrics('prismatic','primary',{0:parent,1:slider(-1.25)});assert abs(within['1/travel_m']+1.25)<1e-10 and within['1/outside_travel_m']==0 and within['1/relative_rotation_rad']==0
past=m.metrics('prismatic','primary',{0:parent,1:slider(-2.5)});assert abs(past['1/outside_travel_m']-.5)<1e-10
print(json.dumps(dict(hinge_valid=good['1/hinge_anchor_error_m'],hinge_offset=broken['1/hinge_anchor_error_m'],slider_travel=within['1/travel_m'],slider_limit_violation=past['1/outside_travel_m'],provenance='Synthetic poses used only to verify the analysis formulas; no physics engine was run.'),indent=2))
