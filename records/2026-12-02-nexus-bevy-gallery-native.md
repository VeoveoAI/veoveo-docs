# Six Bevy gallery releases on the native GPU

Every selected scene completed its full native checkpoint sequence and
produced a real Bevy window capture. The physics binaries came from the
fork's `9473b4fb2ef1754e596801ea28612d21ca6e90f7` with lock SHA-256
`b0814037445516d302dfeb8080254d6008faaaf1b91933cb30a6fa2816ee8a55`.
GPT-6.2 Sol implemented the fixed-tick adapters and ports. GPT-6 Luna ran
the locked builds and release executables on the owner's Apple M3 Max with
wgpu's Metal backend. GPT-6.2 Astra checked application reports and reviewed
the visible frames. Both dimensional packages passed strict Clippy, native
all-target checks and WebAssembly example checks. All 14 build/test commands
and their timings are in the [build receipts](2026-12-02-nexus-bevy-gallery-evidence/full-native/build-receipts.json).

| Scene | Final state | Physical bytes per observation / total mapped | End-to-end run | Evidence |
|---|---|---:|---:|---|
| Dynamic insertion | 105, 105 and 205 bodies on ticks 1, 2 and 3. Both ticks 999 and 1000 had 50,005 including the five boundaries. | 156 / 3,432 | 34.319 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/dynamic-insertion/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/dynamic-insertion/capture.png) |
| Box pile | 4,001 bodies at 1, 60, 240 and 600. At tick 600 the maximum body-origin height was 8.486 m. Bounds include the ground at Z=0. | 188 / 2,256 | 4.032 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/box-pile/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/box-pile/capture.png) |
| Joints | 221 bodies, 193 multibody edges, 162 authored impulse joints, and 26 multibodies through tick 300. The default probe samples actuated slider and spherical-link frames. | 156 / 1,092 | 7.068 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/joints/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/joints/capture.png) |
| Dam break | 80,000 particles, 25 MPM substeps and five boundaries. At tick 600 the 99th-percentile x position was in [29.40, 29.45] m; the furthest particle reached 30.0102 m. | 6,448 / 70,928 | 7.047 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/dam-break/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/dam-break/capture.png) |
| Sand emitter | 1,800, 3,600 and 5,400 particles at ticks 1, 11 and 21. The last full batch brought the population to 250,200 at tick 1381. It stayed there at tick 1391. | 60 / 1,680 | 26.212 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/sand-emitter/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/sand-emitter/capture.png) |
| Joint lattice | 4,096 bodies and 8,064 active GPU welds. At ticks 1, 60 and 120 the pinned positions remained (0, 63) and (63, 63). | 80 / 240 | 1.005 s | [JSON](2026-12-02-nexus-bevy-gallery-evidence/full-native/joint-lattice/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-native/joint-lattice/capture.png) |

Each command used the authored scene and a finite run with four fixed
iterations per render opportunity. The exact observations, intermediate
periodic observations, CPU submission time and actual wall-clock frame
intervals appear in the JSON. Final captures are 2,400 × 1,560. The
framebuffer transfer is separate from the physical observation total.

For the pile, the sum of 35 timed physics passes at tick 600 was 3.929 ms.
For joints, 82 timed passes at tick 300 summed to 17.188 ms; for sand, 107 at
tick 1380 summed to 27.273 ms. The most recent measured insertion tick was
960, at 6.375 ms across 35 passes. The 2D adapter reports CPU submission and
wall times only. Pass sums and whole-process times have different boundaries.
These runs include window startup and screenshot capture.

The multibody and rigid-only GPU buffers use different allocations. The
jointed scene reports 411 authored DOFs, 333 packed GPU DOF slots per
batch, and zero entries in the separate rigid-only impulse-joint buffer.
The probe returned four named entity poses from the finalized scene. The
supplemental angular-stop measurement and upstream repeatability comparison
are separate cases.

The insertion application's exit status was zero with five exact observations
and a valid screenshot. Its outer Python wrapper then hit an unimported
`sys` after persisting the run summary. The build agent corrected the
wrapper for subsequent runs. These native results quantify the Bevy ports
and preserve the inputs for the separate browser and upstream comparisons.
