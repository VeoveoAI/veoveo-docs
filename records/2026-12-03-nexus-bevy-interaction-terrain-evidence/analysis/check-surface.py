"""Test the clearance calculation with flat, sloped, edge, outside and fallen-through samples."""
import importlib.util,json
from pathlib import Path
s=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location('surface',s/name);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
g=load('terrain-surface.py');cases=[]
def check(name,p,faces,y,d):
    r=g.surface_sample(p,faces,True)
    for actual,expected in [(r['height_m'],y),(r['surface_distance_m'],d)]:
        assert actual is None if expected is None else abs(actual-expected)<1e-7,(name,actual,expected)
    cases.append(dict(case=name,position=p,**r))
check('2D flat supported',[.5,.5], [([0,0],[1,0])],0,.5)
check('2D slope',[0,1], [([-2,-2],[2,2])],0,2**-.5)
check('2D penetrates',[.5,-1], [([0,0],[1,0])],0,-1)
check('3D sloped plane',[0,1,0], [([-2,-2,-2],[2,2,-2],[0,0,3])],0,2**-.5)
check('3D outside',[10,1,0], [([-2,0,-2],[2,0,-2],[0,0,3])],None,None)
check('3D edge',[0,.5,0], [([0,0,0],[1,0,0],[0,0,1])],0,.5)
check('3D penetrates',[0,-1,0], [([-2,0,-2],[2,0,-2],[0,0,3])],0,-1)
assert abs(g.surface_sample([0,.9],[([-2,0],[2,0])],True)['ball_clearance_m'])<1e-8
print(json.dumps(cases,indent=2))
