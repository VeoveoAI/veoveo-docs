"""Compare the two authored dense scenes with two independent direct references."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import json
import math
import struct
from collections import Counter

parser = ArgumentParser(__doc__)
parser.add_argument("scene",choices=["pyramid","compound-2d"])
parser.add_argument("port",type=Path)
parser.add_argument("refs",type=Path,nargs=2)
args=parser.parse_args()
pyramid=args.scene=="pyramid"
wanted=["cube-base","cube-above","cube-middle","cube-apex"] if pyramid else ["U-bottom","U-above","U-middle","U-top"]
counts=(42926,42926) if pyramid else (4003,12003)
capacity=170000 if pyramid else 40000
dim=3 if pyramid else 2
ticks=[1,2,3,60,120]
checks=[]
samples=[]
def require(name,success,detail=None):
    item={"check":name,"passed":bool(success)}
    if detail is not None:item["detail"]=detail
    checks.append(item)
def ident(p):
    b=p.read_bytes()
    return dict(file=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def readref(p):
    text=p.read_text()
    if p.suffix==".json":
        j=json.loads(text)
        for name in ("records","receipts","checkpoints","measurements","samples"):
            if name in j and isinstance(j[name],list) and j[name] and "subjects" in j[name][0]: return j[name]
    return [json.loads(s.split("NEXUS_RIGID_EXPANSION ",1)[1]) for s in text.splitlines() if "NEXUS_RIGID_EXPANSION {" in s]
def names(rows):
    return {r["name"]:r for r in rows}
def rotation(v):
    return v["rotation"] if pyramid else [v["angle"]]
controls=[readref(path) for path in args.refs]
for index,seq in enumerate(controls):
    require(f"direct-{index} ticks", [r["tick"] for r in seq]==ticks)
    if seq:
        require(f"direct-{index} initial authored reservation",seq[0]["pair_capacity"]==capacity)
    for r in seq:
        require(f"direct-{index} tick {r['tick']} counts", (r["bodies"],r["colliders"])==counts)
        require(f"direct-{index} tick {r['tick']} selected bodies",Counter(s["name"] for s in r["subjects"])==Counter(wanted))
data=json.loads(args.port.read_bytes())
run=data.get("report") or data.get("status") or data
run_ticks=[r["tick"] for r in run["checkpoints"]]
require("completed full default run",run["complete"] and run["shared_device"] and not run["error"] and not run["deterministic"] and run["submitted_tick"]==run["target_tick"]==run_ticks[-1] and run_ticks[-1]>=120)
rows=[r for r in run["checkpoints"] if r["tick"] in ticks]
require("Bevy checkpoint sequence",run_ticks==sorted(set(run_ticks)) and [r["tick"] for r in rows]==ticks)
refs=[{r["tick"]:r for r in seq} for seq in controls]
early=[]
equal_words=0
for cp in rows:
    tick=cp["tick"]
    ob=cp["observation"]
    poses=names(ob["poses"])
    rr=[rs[tick] for rs in refs]
    direct=[names(r["subjects"]) for r in rr]
    require(f"Bevy tick {tick} counts",(cp["active_bodies"],cp["active_colliders"])==counts)
    require(f"Bevy tick {tick} complete healthy sample",ob["tick"]==tick and ob.get("first_invalid_tick") is None and not ob.get("missing") and not ob.get("discarded") and Counter(v["name"] for v in ob["poses"])==Counter(wanted))
    sample={"tick":tick,"source_gpus_pairs_now":[r["broad_pairs_gpu"] for r in rr],"source_actual_capacities":[r["pair_capacity"] for r in rr],"physics_observation_bytes":ob["readback_bytes"],"subjects":{}}
    if pyramid:sample["bevy_gpu_pairs_now"]=ob["collision_pairs"]
    sample["bevy_peak_pairs"]=ob["peak_collision_pairs"] if pyramid else ob["peak_pairs"]
    for name in wanted:
        p=poses[name]; x=p["translation"]
        xs=[d[name]["translation"] for d in direct]
        q=rotation(p); qs=[rotation(d[name]) for d in direct]
        require(f"tick {tick} {name} finite data",all(len(v)==dim for v in [x,*xs]) and all(len(v)==(4 if pyramid else 1) for v in [q,*qs]) and all(math.isfinite(z) for v in [x,*xs,q,*qs] for z in v))
        distances=[max(min(a,b)-v,v-max(a,b),0.0) for v,a,b in zip(x,*xs,strict=True)]
        grade=tick<=3 and (not pyramid or name!="cube-base")
        if grade:
            early.extend(distances)
            equal_words+=sum(struct.pack("<f",a)==struct.pack("<f",b)==struct.pack("<f",c) for a,b,c in zip(x,*xs,strict=True))
            require(f"tick {tick} {name} direct free-flight agreement",max(distances)<=0.001)
        sample["subjects"][name]={"bevy":x,"direct":xs,"bevy_rotation":q,"direct_rotations":qs,"outside_reference_range_m":distances,"free_flight_scored":grade}
    if tick==120:
        gravity_only=(1.0 if pyramid else 6.0)-0.5*9.81*(tick/60)**2
        h=[poses[wanted[0]]["translation"][1],*[d[wanted[0]]["translation"][1] for d in direct]]
        sample["bottom_y_minus_ballistic_m"]=[v-gravity_only for v in h]
        require("bottom body supported in all three runs",min(sample["bottom_y_minus_ballistic_m"])>2)
        require("GPU counter records collision pairs in all three runs",min([sample.get("bevy_gpu_pairs_now",sample["bevy_peak_pairs"]),*sample["source_gpus_pairs_now"]])>0)
    samples.append(sample)
failed=[r["check"] for r in checks if not r["passed"]]
print(json.dumps({"scene":args.scene,"reference_inputs":[ident(p) for p in args.refs],"port_input":ident(args.port),"expected_counts":counts,"authored_pair_reservation":capacity,"early_margin_m":0.001,"scored_free_flight_coordinates":len(early),"all_three_binary32_equal_coordinates":equal_words,"max_early_outside_reference_m":max(early),"case_count":len(checks),"failed":failed,"samples":samples,"checks":checks},indent=2,allow_nan=False))
raise SystemExit(bool(failed))
