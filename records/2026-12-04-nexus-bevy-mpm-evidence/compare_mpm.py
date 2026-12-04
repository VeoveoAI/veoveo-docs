#!/usr/bin/env python3
"""Score recorded Nexus MPM checkpoints against the frozen qualification protocol.

Direct input may be a NEXUS_MPM_DIRECT stdout log. Bevy input may be a
NEXUS_GALLERY_REPORT log or JSON status, report, or final wrapper. This tool
only scores supplied receipts. It preserves missing evidence and failures.

Exit 0: all required gates pass; 1: a gate failed; 2: missing or malformed
evidence. Output is written for all three outcomes and never overwritten.
"""

import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

from heightfield_clearance import measurement as heightfield_clearance


REF = "523fe683f1a173b607bde9c219efc8a55f13127b"
AXES = "xyz"
EMITTERS = {
    "sand-emitter-2d": (10, 2400, 250_000),
    "sand-emitter": (10, 1800, 250_000),
    "erosion": (3, 242, 200_000),
}
BED = {f"bed-{i}-{k}": i * 4500 + k for i in (0, 22, 44) for k in (0, 22, 44)}
# dim, cell width, fixed particle slots (None denotes newest), named regions.
SCENES = {
    "cantilever-beam-2d": (2, .2, {"anchor": 110, "tip": 2190}, ()),
    "cantilever-beam": (3, .2, {"anchor": 2210, "tip": 43810}, ()),
    "sand-2d": (2, .2, {"first": 0, "latest": None}, ("population",)),
    "sand": (3, 1., {"near-bed": 99022, "upper": 103477}, ("population",)),
    "sand-emitter-2d": (2, .2, {"first": 0, "latest": None}, ()),
    "sand-emitter": (3, 1., {"first": 0, "latest": None}, ()),
    "elasticity": (2, .2, {"first": 0, "latest": None}, ("population",)),
    "elastic-cut-2d": (2, .2, {"cut-left": 140000, "cut-right": 350000}, ("population",)),
    "elastic-cut": (3, 1., {"cut-left": 37518, "cut-right": 37532}, ("population",)),
    "dam-break": (2, .2, {}, ()),
    "cohesion-sweep": (2, .2, {}, ("weakest", "strongest")),
    "snowballs": (2, .2, dict.fromkeys(("bank", "blue", "red", "green"), "region_start"),
                  ("bank", "blue", "red", "green")),
    "snow": (3, .5, dict.fromkeys(("wall", "low", "middle", "high"), "region_start"),
             ("wall", "low", "middle", "high")),
    "hourglass": (2, .2, {}, ("population",)),
    "heightfield": (3, 1., BED, ()),
    "erosion": (3, .6, {"dry-jet": "stable", "dry-outer": "stable", "latest": None},
                ("dry", "water")),
    "jelly-drop": (3, .5, {}, ("softest", "stiffest")),
}


def integer(value):
    return type(value) is int and value >= 0


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def vector(value, dim):
    return isinstance(value, list) and len(value) == dim and all(map(number, value))


def finite_difference(a, b):
    return abs(a - b)


def wrap(angle):
    return math.atan2(math.sin(angle), math.cos(angle))


def mul_quat(a, b):
    x, y, z, w = a
    u, v, t, s = b
    return [w*u + x*s + y*t - z*v, w*v - x*t + y*s + z*u,
            w*t + x*v - y*u + z*s, w*s - x*u - y*v - z*t]


def unit_quat(value):
    if not vector(value, 4):
        return None
    norm = math.hypot(*value)
    if not .999 <= norm <= 1.001:
        return None
    return [component / norm for component in value]


def geodesic(a, b):
    dot = abs(sum(u * v for u, v in zip(a, b)))
    return 2 * math.acos(min(1., dot))


def rows_from_marker(text, marker):
    return [json.loads(line.split(marker, 1)[1])
            for line in text.splitlines() if marker in line]


def bevy_report(value):
    if not isinstance(value, dict):
        return None
    if isinstance(value.get("checkpoints"), list):
        return value
    for key in ("report", "status", "final"):
        child = bevy_report(value.get(key))
        if child is not None:
            return child
    return None


def read_artifact(path, role):
    data = path.read_bytes()
    info = {"path": str(path.resolve()), "bytes": len(data), "sha256": sha256(data).hexdigest()}
    text = data.decode("utf-8", errors="replace")
    try:
        decoded = json.loads(text)
    except json.JSONDecodeError:
        decoded = None
    if role == "direct":
        if isinstance(decoded, list):
            rows, summary = decoded, {}
        elif isinstance(decoded, dict) and isinstance(decoded.get("checkpoints"), list):
            rows, summary = decoded["checkpoints"], decoded
        else:
            rows, summary = rows_from_marker(text, "NEXUS_MPM_DIRECT "), {}
    else:
        summary = bevy_report(decoded)
        if summary is None:
            reports = rows_from_marker(text, "NEXUS_GALLERY_REPORT ")
            summary = reports[-1] if reports else {}
        rows = summary.get("checkpoints", [])
    if not rows:
        raise ValueError(f"{role} artifact has no checkpoints")
    indices = {}
    for row in rows:
        tick = row.get("tick")
        if not integer(tick) or tick < 1 or tick in indices:
            raise ValueError(f"{role} artifact has invalid or duplicate checkpoint {tick!r}")
        indices[tick] = row
    if list(indices) != sorted(indices):
        raise ValueError(f"{role} checkpoints must be strictly increasing")
    return info, summary, indices


def by_name(rows, role):
    entries = {}
    for row in rows or ():
        name = row.get("name")
        if not isinstance(name, str):
            continue
        if name in entries:
            raise ValueError(f"{role} duplicate measurement named {name!r}")
        entries[name] = row
    return entries


def normalize(row, bevy, scene):
    if not bevy:
        sample = row
        observation_tick = row["tick"]
        particles = row.get("live_particles")
        colliders = row.get("active_colliders", row.get("collider_count"))
        slots = row.get("slots")
        regions = row.get("regions")
        rigid = row.get("rigid_slots")
    else:
        sample = row.get("observation") or {}
        observation_tick = sample.get("tick")
        particles = row.get("particles")
        colliders = row.get("active_colliders")
        slots = sample.get("particle_positions")
        regions = sample.get("particle_regions")
        rigid = sample.get("poses")
        if scene == "sand-emitter" and integer(particles) and particles > 1:
            # The preexisting spatial example reports the two endpoint slots without names.
            labels = {0: "first", particles - 1: "latest"}
            slots = [dict(entry, name=entry.get("name") or labels.get(entry.get("slot")))
                     for entry in slots or ()]
    named_regions = by_name(regions, "region")
    named_rigid = by_name(rigid, "rigid body")
    if not bevy and SCENES[scene][0] == 3:
        for body in named_rigid.values():
            # Nexus direct witness emits w,x,y,z. Bevy uses to_array() x,y,z,w.
            q = body.get("rotation")
            if vector(q, 4):
                body["rotation"] = [*q[1:], q[0]]
    surge = sample.get("surge")
    if not bevy and scene == "dam-break" and surge is None:
        water = named_regions.get("population", named_regions.get("water", {}))
        if water.get("start") == 0 and water.get("end") == water.get("count") == particles \
                and vector(water.get("min"), 2) and vector(water.get("max"), 2):
            surge = {"particles": water["count"], "minimum_x": water["min"][0],
                     "maximum_x": water["max"][0], "p99_x": water.get("p99_x")}
    return {
        "observation_tick": observation_tick, "particles": particles, "colliders": colliders,
        "bodies": row.get("active_bodies"),
        "backend_target": row.get("backend_target"),
        "slots": by_name(slots, "particle"), "regions": named_regions,
        "rigid": named_rigid, "surge": surge,
        "groups": sample.get("material_groups"),
        "readback": {key: sample[key] for key in (
            "logical_position_bytes", "mapped_position_bytes", "mapped_property_bytes",
            "particle_readback_elapsed_us", "rigid_pose_mapped_bytes",
            "rigid_pose_readback_elapsed_us", "readback_bytes",
        ) if key in sample},
        "health": {key: sample[key] for key in (
            "first_invalid_tick", "invalid_reason", "missing", "discarded",
        ) if key in sample},
        "diagnostics": row.get("diagnostics"),
        "gpu_step_timing": row.get("gpu_step_timing"),
    }


class Gates:
    def __init__(self):
        self.results = []

    def add(self, name, outcome, *, required=True, **details):
        status = "unmeasured" if outcome is None else "pass" if outcome else "fail"
        self.results.append(dict(gate=name, status=status, required=required, **details))

    def exact(self, name, direct, bevy, *, required=True):
        self.add(name, None if direct is None or bevy is None else direct == bevy,
                 direct=direct, bevy=bevy, required=required)

    def within(self, name, direct, bevy, limit, units, *, distance=finite_difference, cell=None):
        delta = None if direct is None or bevy is None else distance(direct, bevy)
        self.add(name, None if delta is None else delta <= limit,
                 direct=direct, bevy=bevy, error=delta, limit=limit, units=units,
                 error_in_cells=delta / cell if delta is not None and cell is not None else None)


def check_region(gates, label, pair, dim, tolerance, cell):
    valid = []
    for role, region in zip(("direct", "bevy"), pair):
        if region is None:
            gates.add(f"{label}.{role}.finite_range", None)
            valid.append(None)
            continue
        start, end, count, finite = (region.get(key) for key in ("start", "end", "count", "finite_count"))
        low, high = region.get("min"), region.get("max")
        precise = (all(map(integer, (start, end, count, finite))) and end >= start
                   and end - start == count == finite and (
                       (count == 0 and low is None and high is None)
                       or (vector(low, dim) and vector(high, dim) and all(a <= b for a, b in zip(low, high)))
                   ))
        gates.add(f"{label}.{role}.finite_range", precise, observed=region)
        valid.append(region if precise else None)
    ranges = [None if r is None else [r["start"], r["end"], r["count"]] for r in valid]
    gates.exact(f"{label}.range_and_count", *ranges)
    for axis, name in enumerate(AXES[:dim]):
        for key in ("min", "max", "width"):
            values = [
                None if r is None or not r["count"] else (
                    r["max"][axis] - r["min"][axis] if key == "width" else r[key][axis])
                for r in valid
            ]
            if any(value is not None for value in values) or not all(ranges):
                gates.within(f"{label}.{name}.{key}", *values, tolerance, "scene units", cell=cell)


def check_pose_and_slot(gates, label, name, expected, pair, dim, tolerance, cell, stable):
    positions = []
    for role, row in zip(("direct", "bevy"), pair):
        entry = row["slots"].get(name)
        if entry is None:
            gates.add(f"{label}.{role}.slot", None)
            positions.append(None)
            continue
        slot, position = entry.get("slot"), entry.get("translation")
        live = row["particles"]
        if expected == "region_start":
            want = row["regions"].get(name, {}).get("start")
        elif expected == "stable":
            want = stable.setdefault((role, name), slot)
        elif expected is None:
            want = live - 1 if integer(live) else None
        else:
            want = expected
        ok = integer(slot) and integer(live) and slot < live and want == slot
        if name.startswith("dry-"):
            end = row["regions"].get("dry", {}).get("end")
            ok = ok and integer(end) and slot < end
        gates.add(f"{label}.{role}.slot", ok, observed=slot, expected=want, live=live)
        finite = vector(position, dim)
        gates.add(f"{label}.{role}.finite", finite)
        positions.append(position if finite else None)
    gates.exact(f"{label}.matching_slots", *(row["slots"].get(name, {}).get("slot") for row in pair))
    gates.within(f"{label}.position", *positions, tolerance, "scene units", distance=math.dist, cell=cell)


def check_rotor(gates, label, scene, pair, tick, fixed_hz):
    if scene == "sand-2d":
        for name, omega in (("rotor-left", 2.), ("rotor-middle", -2.)):
            values = [row["rigid"].get(name, {}) for row in pair]
            angles = [
                body.get("angle", body.get("rotation")) for body in values
            ]
            angles = [a[0] if vector(a, 1) else a for a in angles]
            angles = [a if number(a) else None for a in angles]
            gates.within(f"{label}.{name}.wrapped_angle", *angles, .01, "rad",
                         distance=lambda a, b: abs(wrap(a - b)))
            for role, angle in zip(("direct", "bevy"), angles):
                expected = wrap(omega * tick / fixed_hz)
                gates.within(f"{label}.{name}.{role}.signed_phase", expected, angle, .01, "rad",
                             distance=lambda a, b: abs(wrap(a - b)))
    if scene == "sand":
        rotations = [unit_quat(row["rigid"].get("rotor", {}).get("rotation")) for row in pair]
        gates.within(f"{label}.rotor.geodesic_angle", *rotations, .01, "rad", distance=geodesic)
        theta = -tick / fixed_hz
        initial = [0., 0., math.sin(-.25), math.cos(-.25)]
        inverse = [0., 0., -initial[2], initial[3]]
        expected = mul_quat([0., math.sin(theta / 2), 0., math.cos(theta / 2)], initial)
        for role, rotation in zip(("direct", "bevy"), rotations):
            gates.within(f"{label}.rotor.{role}.pose_with_tilt", expected, rotation, .01, "rad",
                         distance=geodesic)
            relative = mul_quat(rotation, inverse) if rotation is not None else None
            angle = wrap(2 * math.atan2(relative[1], relative[3])) if relative else None
            gates.within(f"{label}.rotor.{role}.signed_y_phase", wrap(theta), angle, .01, "rad",
                         distance=lambda a, b: abs(wrap(a - b)))


def check_surge(gates, label, pair, tolerance, cell):
    summaries = [row["surge"] or {} for row in pair]
    for role, row, surge in zip(("direct", "bevy"), pair, summaries):
        count = surge.get("particles")
        gates.exact(f"{label}.{role}.water_count", count, row["particles"])
    for key in ("minimum_x", "maximum_x"):
        coordinates = [s.get(key) if number(s.get(key)) else None for s in summaries]
        gates.within(f"{label}.{key}", *coordinates, tolerance, "scene units", cell=cell)
    intervals = []
    for s in summaries:
        point, lower, width = s.get("p99_x"), s.get("p99_bin"), s.get("bin_width")
        if number(point):
            intervals.append([point, point])
        elif vector(lower, 2) and lower[0] <= lower[1]:
            intervals.append(lower)
        elif number(lower) and number(width) and width > 0:
            intervals.append([lower, lower + width])
        else:
            intervals.append(None)
    gates.within(f"{label}.p99_interval_separation", *intervals, tolerance, "scene units", cell=cell,
                 distance=lambda a, b: max(0., a[0] - b[1], b[0] - a[1]))


def normalized_fraction(region):
    count, below = region.get("count"), region.get("below_plane")
    if integer(count) and count > 0 and integer(below) and below <= count:
        return below / count
    return None


def particle_y(row, name):
    position = row["slots"].get(name, {}).get("translation")
    return position[1] if isinstance(position, list) and len(position) > 1 and number(position[1]) else None


def region_width(row, name, axis):
    region = row["regions"].get(name, {})
    high, low = region.get("max"), region.get("min")
    if all(isinstance(v, list) and len(v) > axis and number(v[axis]) for v in (high, low)):
        return high[axis] - low[axis]
    return None


def displacement(first, later, name, dim):
    a = first["slots"].get(name, {}).get("translation")
    b = later["slots"].get(name, {}).get("translation")
    return math.dist(a, b) if vector(a, dim) and vector(b, dim) else None


def scene_gates(gates, scene, measured, cell, dim, fixed_hz, profile):
    if not measured:
        return
    first_tick, first_pair = next(iter(measured.items()))
    last_tick, last_pair = next(reversed(measured.items()))
    if scene.startswith("cantilever-beam"):
        for tick, pair in measured.items():
            for name in ("anchor", "tip"):
                heights = [particle_y(row, name) for row in pair]
                offsets = [None if h is None else h - 1. for h in heights]
                gates.within(f"tick{tick}.beam.{name}.vertical_displacement_from_authored_y",
                             *offsets, cell * (.25 if tick == 1 else 1.), "scene units", cell=cell)
            deflection = []
            for row in pair:
                anchor, end = particle_y(row, "anchor"), particle_y(row, "tip")
                deflection.append(end - anchor if anchor is not None and end is not None else None)
            gates.within(f"tick{tick}.beam.tip_relative_to_anchor", *deflection,
                         cell * (.25 if tick == 1 else 1.), "scene units", cell=cell)
        for role, before, after in zip(("direct", "bevy"), first_pair, last_pair):
            old = particle_y(before, "tip")
            tip, anchor = particle_y(after, "tip"), particle_y(after, "anchor")
            gates.add(f"{role}.beam.free_end_deflects_downward",
                      None if None in (old, tip, anchor) else tip < old and tip < anchor,
                      initial_tip_y=old, final_tip_y=tip, final_anchor_y=anchor)
    if scene == "hourglass":
        previous = None
        for tick, pair in measured.items():
            regions = [row["regions"].get("population", {}) for row in pair]
            fractions = [normalized_fraction(r) for r in regions]
            gates.within(f"tick{tick}.hourglass.below_neck_fraction", *fractions, .02, "fraction")
            counts = [r.get("below_plane") if f is not None else None for r, f in zip(regions, fractions)]
            if previous is not None:
                previous_tick, prior_counts, prior_fractions = previous
                interval = (tick - previous_tick) / fixed_hz
                flux = [(curr - past) / interval if None not in (curr, past) else None
                        for curr, past in zip(counts, prior_counts)]
                normalized_net = [curr - past if None not in (curr, past) else None
                                  for curr, past in zip(fractions, prior_fractions)]
                gates.within(f"ticks{previous_tick}-{tick}.hourglass.normalized_net_flow",
                             *normalized_net, .02, "fraction")
                gates.add(f"ticks{previous_tick}-{tick}.hourglass.net_flux_particles_per_s",
                          None if None in flux else True, direct=flux[0], bevy=flux[1],
                          interval_s=interval, required=False)
            previous = (tick, counts, fractions)
        for role, before, after in zip(("direct", "bevy"), first_pair, last_pair):
            a, b = [normalized_fraction(row["regions"].get("population", {})) for row in (before, after)]
            gates.add(f"{role}.hourglass.measurable_flow_with_remainder",
                      None if None in (a, b) else a < b < 1., initial=a, final=b)
    if scene == "heightfield":
        closest = {"direct": [], "bevy": []}
        for tick, pair in measured.items():
            clearances = []
            for role, row in zip(("direct", "bevy"), pair):
                signed, outside, absent = {}, [], []
                for name in BED:
                    position = row["slots"].get(name, {}).get("translation")
                    if not vector(position, dim):
                        absent.append(name)
                        continue
                    value = heightfield_clearance(position)
                    if value is None:
                        outside.append(name)
                    else:
                        signed[name] = value
                clearances.append(signed)
                closest[role].extend(signed.values())
                gates.add(f"tick{tick}.{role}.heightfield.triangle_samples",
                          None if absent else True, signed_vertical_clearance=signed,
                          in_mesh=len(signed), outside_mesh=outside, unmeasured=absent,
                          min_clearance=min(signed.values(), default=None))
            gates.exact(f"tick{tick}.heightfield.in_mesh_selection",
                        sorted(clearances[0]), sorted(clearances[1]))
            for name in sorted(clearances[0].keys() | clearances[1].keys()):
                gates.within(f"tick{tick}.heightfield.{name}.clearance",
                             *(side.get(name) for side in clearances), cell * (.25 if tick == 1 else 1.),
                             "scene units", cell=cell)
        # The position-only witness can show proximity/penetration to the known
        # triangles, but has no per-particle solver contact event or force.
        for role, values in closest.items():
            minimum = min(values, default=None)
            gates.add(f"{role}.heightfield.within_one_cell_of_actual_mesh",
                      None if minimum is None else minimum <= cell,
                      min_signed_clearance=minimum, proximity_limit=cell)
        gates.add("heightfield.solver_contact_event", None, required=False,
                  reason="position-based terrain proximity only")
    if scene == "jelly-drop":
        for tick, pair in measured.items():
            for name in ("softest", "stiffest"):
                before = [region_width(row, name, 1) for row in first_pair]
                now = [region_width(row, name, 1) for row in pair]
                compression = [initial - final if None not in (initial, final) else None
                               for initial, final in zip(before, now)]
                gates.within(f"tick{tick}.jelly.{name}.y_compression_from_first_observed_tick",
                             *compression, cell * (.25 if tick == 1 else 1.), "scene units", cell=cell)
    if scene == "erosion":
        gates.add("erosion.dry_only_causal_control", None, required=False,
                  reason="score separately with a dry-control run before attributing displacement to water")
    if scene in ("elastic-cut", "elastic-cut-2d", "snow", "snowballs", "erosion", "elasticity"):
        tracked = {
            "elastic-cut": ("cut-left", "cut-right"),
            "elastic-cut-2d": ("cut-left", "cut-right"),
            "snow": ("high", "wall"), "snowballs": ("green", "bank"),
            "erosion": ("dry-jet", "dry-outer"), "elasticity": ("first", "latest"),
        }[scene]
        motion = []
        for name in tracked:
            values = [displacement(before, after, name, dim) for before, after in zip(first_pair, last_pair)]
            motion.append(values)
            gates.within(f"ticks{first_tick}-{last_tick}.{name}.net_displacement",
                         *values, cell, "scene units", cell=cell)
        for index, role in enumerate(("direct", "bevy")):
            changes = {name: values[index] for name, values in zip(tracked, motion)}
            gates.add(f"{role}.dynamic_particle_moved", None if any(
                value is None for value in changes.values()) else any(
                value > 1e-6 * cell for value in changes.values()), displacements=changes)
    if scene in ("cohesion-sweep", "jelly-drop", "sand", "sand-2d", "dam-break"):
        for role, before, after in zip(("direct", "bevy"), first_pair, last_pair):
            if scene == "dam-break":
                a, b = [(row.get("surge") or {}).get("maximum_x") for row in (before, after)]
            else:
                name = {"cohesion-sweep": "weakest", "jelly-drop": "softest"}.get(scene, "population")
                axis = 1
                a, b = [row["regions"].get(name, {}).get("max") for row in (before, after)]
                a, b = [v[axis] if vector(v, dim) else None for v in (a, b)]
            gates.add(f"{role}.population_boundary_moves",
                      abs(a - b) > 1e-6 * cell if number(a) and number(b) else None,
                      first=a, last=b)
    if scene in EMITTERS and profile != "cap":
        for role, before, after in zip(("direct", "bevy"), first_pair, last_pair):
            start = before["slots"].get("latest", {}).get("translation")
            end = after["slots"].get("latest", {}).get("translation")
            axes = (0,) if dim == 2 or scene == "erosion" else (0, 2)
            delta = (math.hypot(*(end[axis] - start[axis] for axis in axes))
                     if vector(start, dim) and vector(end, dim) else None)
            gates.add(f"{role}.emitter.sampled_latest_particle_horizontal_motion",
                      None if delta is None else delta > 1e-6 * cell, displacement=delta,
                      note="Post-step positions of newest particles, not measured pre-step emitter centers.")
        gates.add("emitter.pre_step_center", None, required=False,
                  reason="post-step newest-slot receipt does not contain authored injection center")


def validate_run(args, gates):
    dim, cell, slots, regions = SCENES[args.scene]
    direct_info, direct_summary, direct = read_artifact(args.direct, "direct")
    bevy_info, bevy_summary, bevy = read_artifact(args.bevy, "bevy")
    if args.profile == "cap" and args.scene not in EMITTERS:
        raise ValueError("cap profile is only available for the three emitter scenes")
    base_ticks = [1, 60, 180] + ([300] if args.scene in ("hourglass", "erosion") else [])
    cap_ticks = []
    if args.scene in EMITTERS:
        interval, batch, cap = EMITTERS[args.scene]
        batches = math.ceil(cap / batch)
        cap_ticks = [1 + (batches - 1) * interval, 1 + batches * interval]
    required_ticks = sorted(set((cap_ticks if args.profile == "cap" else base_ticks) + args.extra_tick))
    gates.exact("matched_checkpoint_sequence", list(direct), list(bevy))
    scene_labels = sorted({row.get("scene") for row in direct.values() if isinstance(row.get("scene"), str)})
    if scene_labels:
        gates.exact("direct.scene_label", [args.direct_scene_label or args.scene], scene_labels)
    gates.add("preregistered_checkpoints_present",
              all(tick in direct and tick in bevy for tick in required_ticks),
              required_ticks=required_ticks)
    gates.exact("bevy.final_complete", True, bevy_summary.get("complete"))
    gates.add("bevy.final_no_error", "error" in bevy_summary and bevy_summary["error"] is None,
              observed=bevy_summary.get("error"))
    gates.exact("bevy.final_submitted_tick", max(bevy), bevy_summary.get("submitted_tick"))
    gates.exact("bevy.shared_device", True, bevy_summary.get("shared_device"))
    deterministic = args.mode == "deterministic"
    gates.exact("bevy.mode", deterministic, bevy_summary.get("deterministic"))
    direct_modes = [mode for mode in (direct_summary.get("deterministic"),
                                      *(r.get("deterministic") for r in direct.values())) if mode is not None]
    gates.add("direct.receipt_verified_mode",
              all(type(mode) is bool and mode == deterministic for mode in direct_modes) if direct_modes else None,
              required=False, modes=direct_modes, supplied_mode=args.mode)
    measured = {}
    stable = {}
    receipt_costs = []
    for tick in sorted(direct.keys() & bevy.keys()):
        pair = [normalize(direct[tick], False, args.scene), normalize(bevy[tick], True, args.scene)]
        source, target = pair
        measured[tick] = pair
        label = f"tick{tick}"
        tolerance = cell * (.25 if tick == 1 else 1.)
        gates.exact(f"{label}.bevy_observation_tick", tick, target["observation_tick"])
        errors = {key: val for key, val in target["health"].items() if val}
        gates.add(f"{label}.bevy_gpu_audit", not errors if target["health"] else None, observed=errors)
        for key in ("particles", "colliders", "bodies"):
            counts = [row[key] for row in pair]
            for role, count in zip(("direct", "bevy"), counts):
                gates.add(f"{label}.{role}.{key}_count_is_integer",
                          None if count is None else integer(count))
            gates.exact(f"{label}.{key}", *counts)
        for role, record in zip(("direct", "bevy"), pair):
            groups = record["groups"]
            if groups is not None:
                ids = [group.get("group_id") for group in groups]
                counts = [group.get("count") for group in groups]
                valid = (all(map(integer, ids + counts)) and len(ids) == len(set(ids))
                         and sum(counts) == record["particles"])
                gates.add(f"{label}.{role}.material_group_histogram_covers_live_population",
                          valid, group_count=len(ids), actual_group_histogram=groups)
        gates.exact(f"{label}.actual_material_population_ids", source["groups"], target["groups"],
                    required=False)
        for name, expected in slots.items():
            check_pose_and_slot(gates, f"{label}.{name}", name, expected, pair,
                                dim, tolerance, cell, stable)
        for name in regions:
            check_region(gates, f"{label}.{name}", [row["regions"].get(name) for row in pair],
                         dim, tolerance, cell)
        check_rotor(gates, label, args.scene, pair, tick, args.fixed_hz)
        if args.scene == "dam-break":
            check_surge(gates, f"{label}.dam", pair, tolerance, cell)
        if args.scene in EMITTERS:
            interval, batch, cap = EMITTERS[args.scene]
            expected = min(1 + (tick - 1) // interval, math.ceil(cap / batch)) * batch
            for role, row in zip(("direct", "bevy"), pair):
                actual = (row["regions"].get("water", {}).get("count") if args.scene == "erosion"
                          else row["particles"])
                gates.exact(f"{label}.{role}.emission_cadence_and_complete_batches", expected, actual)
        receipt_costs.append({"tick": tick,
                              "direct": {k: source[k] for k in ("readback", "diagnostics", "gpu_step_timing")},
                              "bevy": {k: target[k] for k in ("readback", "diagnostics", "gpu_step_timing")}})
    if args.scene in EMITTERS:
        gates.add("emitter.last_batch_and_first_skip",
                  True if all(tick in measured for tick in cap_ticks) else None,
                  qualifying_ticks=cap_ticks, required=args.profile == "cap")
    scene_gates(gates, args.scene, measured, cell, dim, args.fixed_hz, args.profile)
    return {
        "direct": direct_info, "bevy": bevy_info, "cell_width": cell,
        "required_ticks": required_ticks, "matched_checkpoint_ticks": list(measured),
        "receipt_costs": receipt_costs,
        "receipt_identity": {
            "direct_scene_labels": scene_labels,
            "direct_backend_targets": sorted({row["backend_target"] for row in direct.values()
                                               if isinstance(row.get("backend_target"), str)}),
            "bevy_device": (bevy_summary.get("diagnostics") or {}).get("device"),
            "bevy_example": bevy_summary.get("example"),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", required=True, choices=SCENES)
    parser.add_argument("--direct", required=True, type=Path)
    parser.add_argument("--bevy", required=True, type=Path)
    parser.add_argument("--platform", required=True, help="Explicit hardware/backend label, e.g. macOS M3 Max Metal.")
    parser.add_argument("--mode", choices=("ordinary", "deterministic"), required=True)
    parser.add_argument("--profile", choices=("checkpoints", "cap"), default="checkpoints")
    parser.add_argument("--extra-tick", type=int, action="append", default=[])
    parser.add_argument("--fixed-hz", type=float, default=60., help="Matched reference/app fixed tick rate.")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--direct-scene-label", help="Recorded direct scene label if it differs from the gallery slug.")
    args = parser.parse_args()
    if not number(args.fixed_hz) or args.fixed_hz <= 0:
        parser.error("--fixed-hz must be finite and positive")
    gates = Gates()
    report = {
        "reference_revision": REF, "scene": args.scene, "profile": args.profile,
        "platform_label": args.platform, "mode_label": args.mode, "fixed_hz": args.fixed_hz,
    }
    try:
        report.update(validate_run(args, gates))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        gates.add("parse_and_compare_artifacts", None, error=str(error))
    counts = {status: sum(entry["status"] == status for entry in gates.results)
              for status in ("pass", "fail", "unmeasured")}
    required_missing = sum(entry["required"] and entry["status"] == "unmeasured"
                           for entry in gates.results)
    status = "fail" if counts["fail"] else "incomplete" if required_missing else "pass"
    report.update(status=status, counts=counts, required_unmeasured=required_missing, gates=gates.results)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as output:
        json.dump(report, output, indent=2, sort_keys=True, allow_nan=False)
        output.write("\n")
    print(f"{args.scene} {args.mode} {status}. Output {args.out}")
    return {"pass": 0, "fail": 1, "incomplete": 2}[status]


if __name__ == "__main__":
    sys.exit(main())
