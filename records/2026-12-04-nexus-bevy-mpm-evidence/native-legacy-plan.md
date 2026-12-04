# Native regression plan for the 14 existing routes

Run the uninstrumented product binaries on the target desktop GPU. The ordinary
matrix checks exact Bevy checkpoints, authored counts, GPU health, process exit,
and a new non-blank Bevy PNG with the HUD excluded. Fixed-time authoring and
checkpoint handling use the existing gallery CLI. It records a summary for each
scene even if the finite app fails or the timeout expires.

```sh
python3 -B "$S/native_legacy_regression.py" \
  --bin-dir "$BIN" --out "$OUT/ordinary" --revision "$REV" \
  --backend Metal --adapter 'Apple M3 Max' --hardware 'Apple M3 Max macOS'
```

On the RTX 4090 host set the existing X11 and Vulkan environment and substitute
`--backend Vulkan --adapter 'NVIDIA GeForce RTX 4090' --hardware 'RTX 4090 Linux'`.
Transfer this script plus `native_mpm_matrix.py`, `compare_mpm.py` and
`heightfield_clearance.py` together. The runner writes `<scene>/on/summary.json`
with command, executable identity, source revision, logs and capture; each
`<scene>/regression.json` adds scenario-specific checks. The two existing MPM
reports can also feed the MPM comparison tool directly.

| Route | Key regression checkpoints and checks |
| --- | --- |
| Dynamic insertion 3D | Ticks 1/2/3/999/1000. Bodies/colliders 105/105/205/50,005/50,005. |
| Dynamic insertion 2D | Ticks 1/2/3/799/800. Bodies/colliders 53/53/103/20,003/20,003. |
| Box pile | Ticks 1/2/60/240/600, 4,001 bodies, Coulomb then Simplified, no floor fall-through, no idle grab dispatch/readback. |
| Pyramid | Tick 20 previously stressed coloring; follow through t600, 42,926 bodies and colliders. |
| Compound colliders 3D | Ticks 1/2/3/60/120, 10,005 bodies and 30,005 colliders, four U pose samples. |
| Compound colliders 2D | Same early ticks through t600, 4,003 bodies and 12,003 colliders, four U pose samples. |
| Joint lattice | Ticks 1/60/120, 4,096 bodies and 8,064 impulse joints, finite pins/welded-pair poses. |
| Joints | Ticks 1/60/120/300, 221 bodies, 162 impulse joints and 193 articulated edges in 26 assemblies. |
| Pendulum | Early through t600, 21 bodies and 20 articulated edges, anchor/first links/tip. |
| Prismatic joints | Early through t600, 132,000 bodies and 120,000 slider impulse joints. |
| Trimesh | Early through t600, 14,201 bodies, 6 packed shared geometries, 601 geometry references, four named terrain bodies. |
| Polyline | Early through t600, 30,001 bodies, 6 packed shared geometries, 7,501 geometry references, four named terrain bodies. |
| Dam break | Ticks 1/60/120/240/300/600, 80,000 water particles, finite p99 interval and extrema. |
| Sand emitter | Ticks 1/11/21/1381/1391, first/latest slots, full-batch overshoot to 250,200 and following skip. |

To compare deterministic Box Pile and Polyline with the recorded qualified
profiles, run a separate `--mode deterministic --scene box-pile --scene polyline`
arm on Metal. On Vulkan the bundled retained paths cover only Polyline;
`--reference SCENE=REPORT` supplies another actual hardware/mode-matched receipt.
The runner compares trajectories only across identical Bevy-reported devices and
mode at matching ticks. The two deterministic paths use a 1e-6 scene-unit/radian
regression threshold. Older ordinary trajectories are descriptive evidence
because earlier validation used ensembles rather than exact repeats. The
ordinary Box Pile baseline predates the corrected first-tick friction phase and
is unsuitable. References are inputs, never current run receipts.

## Separate live grab

The finite Box Pile no-input result establishes that interaction remains idle.
A fresh live-input run still needs an observed hit, spring application and
release. On the builder's authorized native desktop, use the previous
PID/window-verified driver rather than targeting a window title alone. The
retained X11 `linux-gesture.py` and macOS `native-pull-driver-path.swift` are under
`/tmp/nexus-bevy-interaction-terrain-2026-12-03`. For contact causation, reuse that
folder's `pull-trace.rs` and `prepare-pull-observer.py` pattern in a new detached
current-revision checkout. The scene-specific grab implementation now lives at
`crates/bevy_nexus3d/examples/scenes/box_pile/grab.rs`. Record the scratch patch
and exact binary hash independently. The old hard-coded pointer positions and
X11 session settings belong to their original desktop; verify today's PID,
window/scene capture and coordinates before sending input.

Compare the selected body plus actual contacted partners against a deterministic
no-input run of the same binary and GPU at the same ticks with the retained
`score-pull.py PULLED CONTROL --out NEW_SCORE.json`. Archive event trace,
pre/during/post images, selected body identity, pick latency and bytes, local hit,
first applied tick, release tick, and the same-tick no-input response. The matrix
retains live grab as unmeasured until that separate probe executes. The existing
Chrome builder can run the approved relay's equivalent actual-input probe as a
separate platform.
