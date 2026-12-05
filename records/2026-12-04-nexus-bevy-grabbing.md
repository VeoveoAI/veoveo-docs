# Physics grabbing in the Nexus Bevy gallery

The public gallery has one Shift + left drag gesture across 29 examples.
All 12 rigid scenes selected and pulled a body, and all 17 material scenes
acquired, moved and released a one-way tool. Each scene recorded zero initial
pick traffic. [Live gallery](https://veoveoai.github.io/nexus/) · [All 29 gestures](2026-12-04-nexus-bevy-grabbing-evidence/all-scene-gestures.json)

## Starting point

The published fork at `d59aea20950b1c3d116620655b33d33287db6865` had 29
examples. Only Box Pile installed the spatial interaction plugin. Its pick
shader intersected spheres, boxes and capsules in a free-body scene. The
planar adapter had no pointer query, and neither gallery exposed a tool for
pushing material. [Starting Box Pile input](https://github.com/VeoveoAI/nexus/blob/d59aea20950b1c3d116620655b33d33287db6865/crates/bevy_nexus3d/examples/scenes/box_pile/grab.rs)

An idle Box Pile run in Chrome at that revision produced zero pointer
queries, completions and pick bytes across twenty samples 250 ms apart.
The ordinary diagnostics' total mapped bytes rose from 8,084 to 8,836 in
188-byte increments. These are independent counters. An increase in the
diagnostics counter alone cannot establish the cost of picking.

## Bevy API reference

The pinned Bevy 0.20.1 tag resolves to
`a0577b5c6a7b208719dd761c5c6a7a539e472a97`. The camera supplies the
world-space pointer query. Button state is sampled in the app schedule,
while Nexus consumes the physical action on the fixed clock. Bevy's planar
camera already handles pointer drag, so the gallery must also arbitrate
ownership of the primary button during a physics gesture.
[Camera API](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_camera/src/camera.rs) · [Button input](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_input/src/button_input.rs) · [Planar camera input](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_camera_controller/src/pan_camera.rs)

## Qualification method

- Select a free body, a compound child, a constrained body and a
  reduced-coordinate link. Check the owning entity, local anchor and motion
  while pulled. An off-center force should produce angular response. Relative
  joint motion must respect the existing constraint. Check fixed occlusion,
  a miss, release, and retirement during a pending pick.
- Compare the particle tool with a matched run at the same fixed tick.
  Record the material motion, number of particles, active duration and
  response after release. A sphere drawn under the cursor proves only that
  the input and rendering paths ran.
- Keep acquisition latency, active solver work and idle overhead distinct.
  Include mapped bytes, query count and physical motion. Keep existing
  diagnostics traffic separate from interaction traffic. Identify the
  hardware, renderer and exact input used for every reported measurement.

## Implementation checkpoints

GPT-6.2 Sol implemented the adapter changes, GPT-6 Luna ran the builds and
device probes, and GPT-6.2 Astra reviewed the solver integration and Bevy
schedule boundaries. The first Rust test build found a borrowed temporary
in the new spatial pick fixture. Binding the pose array for the duration of
the test fixed the compiler error. The corrected spatial test at
`55256f3` selected an offset compound collider across workgroups, checked
the parent's local anchor and covered a miss. It passed in 0.22 seconds
on macOS and 0.74 seconds on the RTX 4090 host. Those times include test
initialization. [Initial build](2026-12-04-nexus-bevy-grabbing-evidence/spatial-first-build.json) · [macOS build](2026-12-04-nexus-bevy-grabbing-evidence/spatial-macos-build.json) · [Linux build](2026-12-04-nexus-bevy-grabbing-evidence/spatial-linux-build.json)

At `59df688`, both adapters passed the locked gallery all-targets check in
95.1 seconds. The planar GPU fixture selected a dynamic collider overlapping
a fixed body and verified that its off-center spring changed angular
velocity. The GPU test took 0.18 seconds on macOS. Two shared transport tests
covered cancellation and exact-tick mapping. [Planar and shared checks](2026-12-04-nexus-bevy-grabbing-evidence/planar-macos-build.json)

## Pointer input in Chrome

The shared-WASM Box Pile player at `b0a6285` ran a 6.97-second gesture
sequence in the owner's Chrome. Three picks mapped a total of 144 bytes.
The app measured 96.3 ms for the first miss, 10.8 ms for the second miss,
and 9.7 ms for the hit. These span request through asynchronous completion
and include first-use setup. The byte counter stayed at 144 through dragging
and release. Optional pose observations used the diagnostics path.
At tick 242 the final pick selected entity `4294965138`. Its spring acted
on ticks 243 through 282 and released at tick 283. The application still
reported 40 spring applications at tick 305. The first and final recorded
center positions were (5.1553, −5.5063, 4.6351) and
(5.8536, −5.0355, 4.7791). These trace the selected body's path during and
after the interaction. An earlier run stalled at tick 4 when the task
window was hidden. Restoring and foregrounding that window on the existing
relay let the same interaction run. [Pointer, fixed-tick and pose samples](2026-12-04-nexus-bevy-grabbing-evidence/chrome-box-pile-gesture.json) · [Released body in the gallery](2026-12-04-nexus-bevy-grabbing-evidence/chrome-box-pile-release.png)

## Matched physics measurements

Each MPM pair used the same five water particles, one authored floor, zero
gravity, a 0.25-unit cell, a 1/60-second fixed step and four substeps per
tick. The initial mean X was 0.35. One run moved a radius-0.6 tool through
the material for four ticks and released it. The control followed the
same clock. The tests read actual GPU particle positions and checked the
counts of particles, coupled bodies and sampled boundary points.

| macOS run | Control mean X at ticks 4 and 6 | Tool mean X at tick 4 | Mean X two ticks after release |
|---|---:|---:|---:|
| 2D | 0.350 / 0.350 | 1.6170 | 2.3639 |
| 3D | 0.350 / 0.350 | 1.6247 | 2.5314 |

The deterministic hinge test applied the same authored force and gravity
scale in both runs. Its final link center was Y = −0.3290 in the control
and Y = 0.5562 with the grab. The hinge anchor stayed within 0.01 world
units. The complete original force, torque and gravity scale were restored
on release and checked again four ticks later. [2D material log](2026-12-04-nexus-bevy-grabbing-evidence/macos-mpm2d.log.gz) · [3D material log](2026-12-04-nexus-bevy-grabbing-evidence/macos-mpm3d.log.gz) · [Hinge log](2026-12-04-nexus-bevy-grabbing-evidence/macos-articulated3d.log.gz)

The Linux tests loaded the NVIDIA Vulkan ICD explicitly. The loader named
the RTX 4090 and the host reported driver 615.71.09. It reproduced the
control and drag measurements. The 2D means were 1.6169945 and 2.363879, the 3D
means were 1.6246612 and 2.5314057, and the hinged link finished at
−0.32897443 or 0.5562362. [Vulkan ICD](2026-12-04-nexus-bevy-grabbing-evidence/linux-vulkan-icd.txt) · [GPU inventory](2026-12-04-nexus-bevy-grabbing-evidence/linux-gpu.txt) · [Linux 2D material](2026-12-04-nexus-bevy-grabbing-evidence/linux-mpm2d.log.gz) · [Linux 3D material](2026-12-04-nexus-bevy-grabbing-evidence/linux-mpm3d.log.gz) · [Linux hinge](2026-12-04-nexus-bevy-grabbing-evidence/linux-articulated3d.log.gz)

In the Chrome Sand Emitter 2D player, Shift-drag sampled the world at tick
59 and started the disk at tick 62. Its center moved from (40.000, 48.208)
to (50.738, 45.822) and its measured fixed-step velocity reached
(58.57, −13.02). The indicator reports the solver's applied pose. Release
was recorded at tick 97 after the last active tick 96. An earlier input
sequence omitted the initial focus click and released early at tick 69.
[Native build](2026-12-04-nexus-bevy-grabbing-evidence/final-native-build.json) · [Chrome material gesture](2026-12-04-nexus-bevy-grabbing-evidence/chrome-planar-material-gesture.json) · [Visible disk during drag](2026-12-04-nexus-bevy-grabbing-evidence/chrome-planar-material-tool.png)


## Spatial gallery correction

A Chrome test on `c0553dc` clicked the foreground enclosure of Sand Emitter.
The rigid pick correctly returned the fixed collider and mapped 48 bytes.
It then failed to create the particle tool. Bevy 0.20.1's
`PanOrbitCamera::last_anchor_depth()` returns negative camera-space Z.
The original gallery multiplied this by the camera's forward vector and
put the placement plane behind the camera. [Bevy controller contract](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_camera_controller/src/pan_orbit_camera/controller/component.rs)

Commit `14c2b54a6412dba5948605dbb6133e84ff40542e` fixes the conversion.
Its test uses Bevy's orbit controller to supply the signed value and passes
on macOS and the Linux RTX host. In the corrected Chrome player a real
Shift-drag moved the sphere from approximately (0, 15, 0) to
(25.88, 8.04, −19.93). Contact was active from ticks 20 through 55.
Release was recorded on tick 56. This test exercises the 3D window input,
marker and solver lifetime. The matched native tests above isolate the effect
on the material. [3D Sand Emitter gesture](2026-12-04-nexus-bevy-grabbing-evidence/chrome-spatial-material-gesture.json) · [Sphere inside the enclosure](2026-12-04-nexus-bevy-grabbing-evidence/chrome-spatial-material-tool.png) · [Staged package identities](2026-12-04-nexus-bevy-grabbing-evidence/staged-package.json)

## Gallery coverage and publication

All 29 pages reached an advancing fixed tick on the shared browser GPU.
At the initial checkpoint, every page reported zero query requests and zero
mapped pick bytes. All 17 material scenes exercised tool acquisition,
movement and release. The first rigid checks exercised Box Pile, spatial
and planar compounds, and the planar joint lattice. The regular screen
sample grid missed the long, thin multibody pendulum. A second pass targeted
the rendered chain, selected it at normalized canvas coordinates
(0.44, 0.205), and applied and released the spring while single-stepping.
Seven additional rigid scenes exercised startup in this first sweep.
[Per-route measurements](2026-12-04-nexus-bevy-grabbing-evidence/first-gallery-sweep.json) · [Full browser receipts](2026-12-04-nexus-bevy-grabbing-evidence/chrome-route-receipts) · [Pendulum drag](2026-12-04-nexus-bevy-grabbing-evidence/chrome-pendulum-gesture.json)

The fork's default branch `bevy-0.20.1` and the published tag
`bevy-gallery-14c2b54` point at the corrected revision. The release
contains 65 files, including one WASM module for each dimension. The
uncompressed files total 199,894,374 bytes. The publication workflow verified
the 30,523,646-byte archive with SHA-256
`865e43ef76dc50e1fe6b2ec9af7e8256e5544d3f1103c641da9b1e4050473a62`.
[Release](https://github.com/VeoveoAI/nexus/releases/tag/bevy-gallery-14c2b54) · [Pages workflow](https://github.com/VeoveoAI/nexus/actions/runs/47450219636) · [Packaged file identities](2026-12-04-nexus-bevy-grabbing-evidence/pages-package-manifest.json)

The public 3D and 2D Sand Emitter players then ran on Chrome WebGPU.
A real drag on the 3D page applied contact on ticks 33–69 and released
at tick 70. The 2D drag applied on ticks 43–63 and released at tick 64.
Both returned live tool centers and showed the tool over the simulation.
[Public 2D player](https://veoveoai.github.io/nexus/sand-emitter-2d/) · [2D receipt](2026-12-04-nexus-bevy-grabbing-evidence/public-sand-emitter-2d.json) · [Public 3D player](https://veoveoai.github.io/nexus/sand-emitter/) · [3D receipt](2026-12-04-nexus-bevy-grabbing-evidence/public-sand-emitter-3d.json)

Eight public rigid checks covered both insertion examples, Trimesh,
Polyline, Joints, Prismatic Joints, Pyramid and Multibody Pendulum.
Each selected a real body, applied the spring during a paused single-step
and released it. Together with the staged checks, all 12 rigid and all 17
material examples have a successful input, applied-tick and release receipt
for this exact build. The browser drivers focused the canvas before sending
the modified gesture. The first-drag trace without a focus click was
inconclusive. [All 29 gestures](2026-12-04-nexus-bevy-grabbing-evidence/all-scene-gestures.json) · [Public rigid receipts](2026-12-04-nexus-bevy-grabbing-evidence/chrome-public-rigid-receipts)

All 65 files on the canonical Pages site returned HTTP 200 and matched the
packaged byte counts and SHA-256 hashes. The first verification process
finished the comparisons and wrote its JSON before a formatting error in
its console summary. The corrected command repeated all 65 requests in 14.692
seconds and exited successfully. [Repeated public file readback](2026-12-04-nexus-bevy-grabbing-evidence/public-file-hashes-repeat.json) · [First public file readback](2026-12-04-nexus-bevy-grabbing-evidence/public-file-hashes.json)

The existing local gallery URL now serves the same release. The verification
fetched the catalog, player and dimensional modules after the atomic symlink
replacement. [Local gallery receipt](2026-12-04-nexus-bevy-grabbing-evidence/local-gallery.json)

## Acquisition cost and native Linux application

On the public Pyramid page, a pick over 42,926 bodies returned in 19.4 ms
and mapped 48 bytes. Trimesh returned a hit in 9.8 ms over 14,201 bodies.
In the staged spatial compound example, a hit over 30,005 colliders on
10,005 bodies returned in 10.0 ms. These individual click-to-result samples include asynchronous scheduling.
Kernel-only timing and sustained-drag frame-rate distributions were not
instrumented by these scenarios. The fixed-step
material path adds one contact dispatch per MPM substep while active, and
skips it when idle. A world supports one pending pick, one spring and one
material tool. [Per-route inputs, counts and timings](2026-12-04-nexus-bevy-grabbing-evidence/first-gallery-sweep.json) · [Public rigid input receipts](2026-12-04-nexus-bevy-grabbing-evidence/chrome-public-rigid-receipts)

The native Linux `gallery-3d` executable ran Box Pile on the NVIDIA
GeForce RTX 4090 through Vulkan. It advanced to fixed ticks 1 and 8 and
captured a 2400 × 1560 framebuffer containing the pile. The application
reported the discrete adapter and a shared device. The 153,031,320-byte
release binary had SHA-256
`cb74b1da59abca2602b28e0b620710f8f435c5ae4fdf50dfaa8f7a2d9c4c492c`.
This finite native window run exercised startup, stepping and rendering.
The interactive pointer lifecycle was measured in Chrome, and the matched
solver-level grabs ran natively on both hosts. [Native run](2026-12-04-nexus-bevy-grabbing-evidence/linux-native-gallery.json) · [RTX 4090 framebuffer](2026-12-04-nexus-bevy-grabbing-evidence/linux-native-box-pile.png)

## Independent evidence review

After the deployed checks passed, the requested read-only OpenCode review
ran in the existing session with `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`.
Its 269.45-second execution comprised one file read and five successful
shell calls. The session export confirmed the selected model. It compared
the archived material and hinge test logs with the report, verified query
bytes and the release binding, and found no numeric discrepancy. We checked
the external-force restoration against the actual test assertions. The
upstream Bevy tag was verified separately through GitHub. The release
probes and device measurements above establish the implementation results.
[Tool sequence, timing and output hashes](2026-12-04-nexus-bevy-grabbing-evidence/final-review/audit.json) · [Review text](2026-12-04-nexus-bevy-grabbing-evidence/final-review/verdict.txt)
