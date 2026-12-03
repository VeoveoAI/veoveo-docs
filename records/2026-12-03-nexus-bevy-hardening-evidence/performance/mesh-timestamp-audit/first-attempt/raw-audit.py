#!/usr/bin/env python3
import collections, hashlib, json, math, pathlib, statistics, sys
sys.path.insert(0, "/tmp/nexus-bevy-integration-audit-2026-12-03/benchmark-report")
from report import receipt_file
stdout=pathlib.Path(sys.argv[1]).resolve(strict=True)
raw,payload=receipt_file(stdout)
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def audit_samples(samples, stage, key):
    rows=[]
    for s in samples:
        r=s["raw"]; a=int(r["begin"]); b=int(r["end"]); period=float(r["period_ns"]); reported=s["ms"]
        if not math.isfinite(period) or period<=0: raise ValueError("invalid timestamp period")
        if b>a:
            computed=(b-a)*period/1_000_000
            if reported is None or not math.isclose(float(reported),computed,rel_tol=1e-9,abs_tol=1e-9): raise ValueError("reported duration disagrees with endpoints")
            reason=None
        else:
            if reported is not None or not r.get("unavailable_reason"): raise ValueError("nonpositive timestamps need unavailable reason")
            reason=r["unavailable_reason"]
        rows.append({"stage":stage,"index":s[key],"solver_tick":s.get("solver_tick"),"begin":str(a),"end":str(b),"period_ns":period,"ms":reported,"unavailable_reason":reason})
    repeats=collections.defaultdict(list)
    for row in rows:
        if row["ms"] is not None: repeats[(row["begin"],row["end"],row["period_ns"])].append({"stage":stage,"index":row["index"]})
    duplicated=[{"begin":a,"end":b,"period_ns":c,"members":v} for (a,b,c),v in repeats.items() if len(v)>1]
    values=[float(r["ms"]) for r in rows if r["ms"] is not None]
    return {"actual_indices":[r["index"] for r in rows],"rows":rows,"positive_interval_duplicates":duplicated,"positive_samples":len(values),"unavailable_samples":sum(r["ms"] is None for r in rows),"median_ms":statistics.median(values) if values else None,"max_ms":max(values) if values else None}
if payload.get("complete") is not True or payload.get("error") is not None: raise SystemExit("fresh run incomplete/error")
b=payload["benchmark"]
if b.get("bevy_multi_threaded") is not False or b.get("gpu_timestamp_sampling_enabled") is not True: raise SystemExit("unexpected benchmark configuration")
live=audit_samples(b["mesh_pose_gpu_pass"]["samples"],"live","tick")
pause=b["paused_window"]
if pause.get("solver_tick")!=600 or pause.get("render_frames")!=120 or pause.get("fixed_ticks_per_sample")!=0 or pause.get("exact_after_observation_matches_before") is not True: raise SystemExit("paused invariance gate failed")
paused=audit_samples(pause["mesh_gpu_pass"]["samples"],"paused","paused_frame")
if any(s.get("solver_tick")!=600 for s in pause["mesh_gpu_pass"]["samples"]): raise SystemExit("paused GPU sample advanced solver")
out={"raw_receipt":{"path":str(stdout),"bytes":stdout.stat().st_size,"sha256":sha(stdout)},"report_status":{"complete":payload["complete"],"error":payload["error"],"submitted_tick":payload["submitted_tick"],"source_revision":"b79e5a6261965938475a8e207872cad74d6b2a0c"},"live_mesh_timestamp_queries":live,"paused_mesh_timestamp_queries":paused,"interpretation":"Fresh query objects were used; only positive, internally consistent endpoints are timed. Repeated tick tags and device zero-clock samples remain visible; no regular cadence is inferred."}
print(json.dumps(out,indent=2))
