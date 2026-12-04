# Bevy 0.20.1 and upstream Nexus material point examples

Dimforge's default branch advanced from `c94e14b` to
`523fe683f1a173b607bde9c219efc8a55f13127b`, adding a separate TileLang
rigid-body runtime. The fork's default branch fast-forwarded to that commit.
`22264b2` merges it into the Bevy branch. The merged asynchronous pipeline
still dispatches an application-selected driver. Both Bevy adapters hold the
thread-safe built-in GPU pipeline and submit work on Bevy's device and queue.
A native all-target build explicitly enables the additive custom-solver
feature alongside both adapters. The adapter dependencies pin Bevy 0.20.1.
[Upstream change](https://github.com/dimforge/nexus/commit/523fe683f1a173b607bde9c219efc8a55f13127b) · [Protocol](2026-12-04-nexus-bevy-mpm-protocol.md)

The nine planar and eight spatial MPM entries now have standalone Cargo
examples and gallery URLs. Fifteen are new. The two previous MPM examples
and twelve rigid-body examples keep their URLs. Public ECS inputs carry
the particle material, group, initial velocity and contact-friction override
through the fixed schedule. A Bevy system in `NexusFixedInput` sends a
`NexusParticleBatch` before the tick is sealed. Nexus advances those batches
on Bevy's render device and queue. The renderer reads the resulting GPU
positions directly. The app owns scene setup, input and emitter cadence. A one-way collider supports sticking contact
or separating contact with friction, including velocity-driven kinematic
boundaries. Spatial heightfields and cutters keep the upstream triangle
winding. The optional observation API samples stable append slots and uses
GPU reductions for counts, bounds and crossings of a specified plane.
[Adapter design](https://github.com/VeoveoAI/nexus/blob/c46fd5552d9d043e8ccd5ff137205d33b06601ef/crates/bevy_nexus3d/DESIGN.md)

The physical reference is the upstream catalog at the pinned commit with a
post-step measurement hook. The hook reads full GPU position buffers only at
selected ticks. It records the logical and allocated lengths and readback
time. Bevy records selected samples and reductions asynchronously. The two
readback methods have different costs. GPU timings captured during these
instrumented runs are observations of particular runs on named devices.

## Independent application

A standalone Cargo workspace depends on Bevy and the published adapter
revision `c46fd5552d9d043e8ccd5ff137205d33b06601ef`. It authors a basin,
a 91,244-particle mound of cohesive sand and a moving water jet through
public APIs. In 300 ticks it injects 24,200 water particles. The same binary
supports a dry control. Both runs check five exact ticks, five boundary
colliders, finite samples and a shared Metal device. The executable is
69,074,656 bytes with SHA-256
`b2278ba4406ff1e7483166ea850b6f160d56f9dfee61aa5525b3de6a4a94d192`.

At tick 300 the tracer under the jet was 9.0013 m from its dry-control
position. The outer-flank tracer differed by 0.00442 m. There were 1,098
fewer sand particles above 8 m with the jet active. Repeating the dry run
changed the same two tracers by 0.0000156 m and 0.00000184 m and left the
above-plane count unchanged. The three selected slots, two ranges and
physics health used 140 readback bytes per checkpoint.
[Independent manifest](2026-12-04-nexus-bevy-mpm-evidence/external-erosion-c46-git/Cargo.toml) · [Application source](2026-12-04-nexus-bevy-mpm-evidence/external-erosion-c46-git/src/main.rs) · [Wet/dry receipts](2026-12-04-nexus-bevy-mpm-evidence/external-erosion-runs/comparison-repeat.json)

## Browser delivery

The following are uncompressed bytes on disk. Both packages were built from
the same application source and used the same release profile and bindgen.
Build wall times were 479.613 s for the shared variant and 417.174 s for
standalone in sequence with a reusable Cargo target. Cache state differed.

| Package | WASM modules | Files | Total bytes |
| --- | ---: | ---: | ---: |
| One module per scene | 29 | 88 | 2,884,801,954 |
| One module per dimension | 2 | 34 | 198,314,536 |

The shared gallery saves 2,686,487,418 bytes (93.13%). The planar WASM is
89,554,241 bytes and the spatial WASM is 108,440,653 bytes. Chrome recorded
an initial transfer for each and zero transferred JS or WASM bytes for the
next scene in the same dimension. These measurements cover the localhost
server and Chrome cache used for this run. The application sees the same
scene entry point in both packages. The first planar beam reached its stable
finite capture in 6.946 s and the next planar emitter in 1.459 s. The
first spatial transfer was observed on an unsuccessful start. The
subsequent successful spatial switches used a warm cache.
[Shared bytes](2026-12-04-nexus-bevy-mpm-evidence/packages-c46/shared.json) · [Standalone bytes](2026-12-04-nexus-bevy-mpm-evidence/packages-c46/standalone.json) · [Consecutive Chrome routes](2026-12-04-nexus-bevy-mpm-evidence/chrome-switch-sequence-c46/summary.json)

## Solver and Bevy measurements

Erosion at tick 300 contains 115,444 live material points, five colliders
and 20 MPM substeps. All three clients reported a shared graphics/compute
device and 207 timestamped solver passes at this checkpoint.

| Runtime | GPU pass sum | CPU encode and submit | Previous Bevy Update | Render extract commands through post-cleanup |
| --- | ---: | ---: | ---: | ---: |
| Native Metal, Apple M3 Max | 38.47 ms | 11.76 ms | 0.052 ms | 142.19 ms |
| Native Vulkan, GeForce RTX 4090 | 12.89 ms | 8.72 ms | 0.026 ms | 57.64 ms |
| Chrome WebGPU on the Mac | 43.78 ms | 2.60 ms | 0.20 ms | 1.60 ms |

CPU values measure wall time for the indicated stage. GPU pass sums measure
the sampled physics tick. The current GPU step, the previous update and
the most recent completed render frame have different lifetimes. The HUD
reports a moving average of up to 120 recent wall-clock frame intervals over
approximately one second. The finite driver pauses to obtain exact samples
and a capture. Its tick-300 windows read 6.74, 18.37 and 7.22 FPS respectively.
These runs do not estimate sustained interactive throughput. Chrome supplies
the backend but masks the physical adapter name. Linux reported NVIDIA driver
615.71.09. The scorecards retain the full diagnostics and counters.
[Metal](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/erosion.json) · [Vulkan](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/erosion.json) · [Chrome](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/erosion.json)

The tick-300 Bevy Erosion observation mapped 140 bytes. For its reference
the instrumented upstream viewer copied 2,097,152 bytes of positions and
4,194,304 bytes of properties, with allocated headroom included. Its logged
readback took 66.366 ms on Metal and 15.746 ms on Vulkan. The Bevy path
reduces on the GPU and stores the selected samples. Raw particle data stays
on the shared device.

## Results by scene

Each row uses the ordinary ordering on the three application platforms.
Counts are actual particles after the first step and after tick 180. A
reported miss denotes at least one numerical result outside the predeclared
tolerance. Every row has an exact-tick receipt and image on all three clients.
The browser references in this table use native upstream wgpu on the Mac.
The native references use the corresponding device and graphics backend.

| Example | Tick 1 | Tick 180 | Metal | Vulkan | Chrome |
| --- | ---: | ---: | --- | --- | --- |
| Planar cantilever beam | 2,200 | 2,200 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/cantilever-beam-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/cantilever-beam-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/cantilever-beam-2d.json) |
| Planar sand | 490,000 | 490,000 | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/sand-2d.json) | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/sand-2d.json) | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/sand-2d.json) |
| Planar sand emitter | 2,400 | 43,200 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/sand-emitter-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/sand-emitter-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/sand-emitter-2d.json) |
| Elasticity | 490,000 | 490,000 | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/elasticity.json) | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/elasticity.json) | [Miss](2026-12-04-nexus-bevy-mpm-evidence/chromium-protocol-controls/elasticity-ordinary.json) |
| Planar elastic cut | 490,000 | 490,000 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/elastic-cut-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/elastic-cut-2d.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/elastic-cut-2d.json) |
| Dam break | 80,000 | 80,000 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/dam-break.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/dam-break.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/dam-break.json) |
| Cohesion sweep | 60,000 | 60,000 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/cohesion-sweep.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/cohesion-sweep.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/cohesion-sweep.json) |
| Snowballs | 135,555 | 135,555 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/snowballs.json) | [Miss](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/snowballs.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/snowballs.json) |
| Hourglass | 48,400 | 48,400 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/hourglass.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/hourglass.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/hourglass.json) |
| Spatial cantilever beam | 44,000 | 44,000 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/cantilever-beam.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/cantilever-beam.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/cantilever-beam.json) |
| Spatial sand | 202,500 | 202,500 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/sand.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/sand.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/sand.json) |
| Spatial sand emitter | 1,800 | 32,400 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/sand-emitter.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/sand-emitter.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/sand-emitter.json) |
| Heightfield | 202,500 | 202,500 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/heightfield.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/heightfield.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/heightfield.json) |
| Spatial elastic cut | 75,000 | 75,000 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/elastic-cut.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/elastic-cut.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/elastic-cut.json) |
| Erosion | 91,486 | 105,764 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/erosion.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/erosion.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/erosion.json) |
| Snow | 193,491 | 193,491 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/snow.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/snow.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/snow.json) |
| Jelly drop | 35,765 | 35,765 | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-metal-direct-corrected-path/jelly-drop.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-linux-matched/jelly-drop.json) | [Pass](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/jelly-drop.json) |

### Observed motion

- **Hourglass** started with 48,400 sand particles. In Chrome, 0, 0, 921 and 1,795 were below the neck at ticks 1, 60, 180 and 300. Net flow was 460.5 and 437 particles per simulated second in the last two intervals. Each exact observation used 48 bytes. [Flow and populations](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/hourglass.json)
- **Heightfield** used 202,500 material points and the upstream triangulated surface. Nine near-bed tracers all remained over the grid. Their minimum signed vertical clearance changed from 2.729 m at tick 1 through 0.131 m at tick 60 to −0.093 m at tick 180. At tick 180 the largest of the nine clearances was +0.363 m. Each observation used 172 bytes. [Tracers and triangle interpolation](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/heightfield.json)
- **Jelly Drop** used 35,765 points across the material groups. By tick 180 the softest blob's vertical extent had shrunk 0.439 m while the stiffest blob was 0.0034 m taller than at tick 1. The two bodies used their upstream constitutive parameters. [Per-material compression](2026-12-04-nexus-bevy-mpm-evidence/comparisons-chrome-direct-mac/jelly-drop.json)

### Late contact and deterministic ordering

The native ordinary comparison passed 15 of 17 on Metal and 14 of 17 on
Vulkan. Planar Sand and Elasticity exceeded the 0.20 m limit at tick 180 on
both. Snowballs also exceeded it on Vulkan. Ordinary repeated runs of
direct Nexus itself varied, including 0.538 m in Sand extrema on Metal and
0.390 m in Snowballs extrema on Vulkan. Repeating Bevy on Vulkan shifted a
named Sand particle by 1.306 m. Native deterministic paired reruns passed
every affected case on each device. The evidence supports sensitivity to
parallel contact ordering. The original misses remain in the table.
[Metal repeat analysis](2026-12-04-nexus-bevy-mpm-evidence/discrepancy-scorecards/repeat-analysis.json) · [NVIDIA reruns](2026-12-04-nexus-bevy-mpm-evidence/discrepancy-final-scores/summary.json)

Chrome ordinary passed 15 of 17 against native upstream on the same Mac.
The initial Elasticity runner expected a shorter title and stopped before
tick 1. The rerun used the actual title, completed tick 180 and recorded
the contact differences. With deterministic ordering, Elasticity passed.
Planar Sand's two named particles and rotor checks passed in this mode;
four late population extents still differed by 0.203–0.283 m against native
upstream. The original limit was 0.200 m.
[Chrome Sand](2026-12-04-nexus-bevy-mpm-evidence/chromium-protocol-controls/sand-2d-deterministic.json) · [Chrome Elasticity](2026-12-04-nexus-bevy-mpm-evidence/chromium-protocol-controls/elasticity-deterministic.json)

A further same-browser control ran deterministic Nexus directly in Chrome.
The reference included the registered upstream scene setup, 490,000 particles
and eight boundaries, with Bevy absent from simulation and readback. It used
the same Chrome tab and WGSL backend as the Bevy case. All 128 scored checks
passed at ticks 1, 60 and 180. At tick 180, both named positions and the four
previously failing extrema had zero reported difference. The 0.203–0.283 m
differences belong to the cross-backend comparison. The direct witness's
three optional unmeasured entries are listed in its scorecard. This is a
same-browser cross-check for Planar Sand alone.
[Direct Chrome score](2026-12-04-nexus-bevy-mpm-evidence/direct-chrome-sand-run-02/score/score.json) · [Exact upstream witness patch](2026-12-04-nexus-bevy-mpm-evidence/direct-chrome-sand.patch)

## Emission caps and observation cost

The exact cap checks ran on the RTX 4090. The upstream and Bevy counts agreed
at the last accepted batch and again on the first skipped callback.

| Emitter | Last accepted tick | First skipped tick | Live population at both |
| --- | ---: | ---: | ---: |
| Planar Sand Emitter | 1,041 | 1,051 | 252,000 sand |
| Spatial Sand Emitter | 1,381 | 1,391 | 250,200 sand |
| Erosion | 2,479 | 2,482 | 200,134 water + 91,244 sand |

Each callback tests the existing population before adding a whole batch.
This explains the final overshoot. Additional ordinary trajectory checks
at these late ticks exceeded the early-scene tolerance in two examples.
The first planar emitter tracer differed by 0.459 m at tick 1,041. Erosion's maximum water-width difference exceeded 28 m
after 2,400 ticks. The physical capacity and count checks passed. With deterministic
ordering both late-cap scorecards passed, including water extrema. The largest
reported position or extent difference was under 0.000000003 cells in either run.
[Deterministic Erosion](2026-12-04-nexus-bevy-mpm-evidence/linux-deterministic-caps/scores/erosion.json) · [Deterministic planar emitter](2026-12-04-nexus-bevy-mpm-evidence/linux-deterministic-caps/scores/sand-emitter-2d.json) · [Ordinary planar emitter](2026-12-04-nexus-bevy-mpm-evidence/comparisons-cap-linux/sand-emitter-2d.json) · [Spatial emitter](2026-12-04-nexus-bevy-mpm-evidence/comparisons-cap-linux/sand-emitter.json) · [Erosion](2026-12-04-nexus-bevy-mpm-evidence/comparisons-cap-linux/erosion.json)

The two matched Erosion probes on Vulkan took 5.409 s with particle
observations and 5.408 s without them. At tick 300, the common health
observation mapped 28 bytes. Enabling named points and population ranges
brought the payload to 140 bytes, an increment of 112 bytes. The cumulative
mapped-byte counter was 616 and 168 across the two runs, respectively.
GPU timestamps for the sampled tick were 13.066 and 13.064 ms. This
single pair measures bytes reliably and has insufficient repetitions to
establish a timing effect. A separate ordinary process survived 30.4 s
with no requested finite checkpoints. That arm measures liveness. It
does not instrument allocations, GPU map calls or rejected requests.
[Instrumentation runs](2026-12-04-nexus-bevy-mpm-evidence/linux-caps-off-idle/local-copy/linux-caps-off-idle/bevy-erosion-off-idle/summary.json)

A scratch CPU witness ran the production startup and fixed-input authoring
systems in all 17 scenes. It recorded submitted material models, per-particle
overrides, groups, pre-step emission coordinates, ordering and skip
boundaries. It checked authored counts against independently observed
upstream GPU material histograms. This witness covered inputs previously
invisible in the compact Bevy observation. The sealed inputs are measured
before solver execution. The ordinary application uses the unmodified
public API.
[CPU authoring matrix](2026-12-04-nexus-bevy-mpm-evidence/authoring-c46-results/summary.json) · [Witness patch](2026-12-04-nexus-bevy-mpm-evidence/authoring-witness.patch)

On the stable ordinary Erosion URL, Chrome sampled the live app without
checkpoint parameters. At submitted ticks 14 and 85, cumulative mapped
bytes were 0 and 28. The second sample identified the initial health
observation for tick 1. It contained no named particle measurements. Its
GPU timestamp sum was 35.06 ms over 207 passes. Thus the ordinary HUD
can request periodic health data even with named particle probes idle.
These two samples do not establish a steady-state frame rate or an
allocation count.
[Live query-free Chrome samples](2026-12-04-nexus-bevy-mpm-evidence/chrome-erosion-idle-stable/summary.json)

## Execution and reproduction

GPT-6.2 Astra coordinated the integration, independent consumer and
numerical review. GPT-6.2 Sol implemented the crates, examples and
qualification witnesses. GPT-6 Luna built, ran and probed the native
applications and Chrome. Both executor hosts used revision `c46fd55`
for the qualified application source. Linux received the 27,855,120-byte
Git source archive with SHA-256
`22445864ad1ec610c7256804c1bebc0b71757089e6b73a591ab99a3e474cba28`.
Each native capture records its executable identity, backend, authored tick,
PNG size and digest. Browser receipts record route, navigation, real input,
device status and capture size.
[Linux artifacts](2026-12-04-nexus-bevy-mpm-evidence/linux-native-c46/artifact-manifest-all.json) · [Native Metal builds](2026-12-04-nexus-bevy-mpm-evidence/native-c46-build/summary.json)

The adapter library tests passed 10 planar and 21 spatial cases. One spatial
GPU point-spring test was ignored by the default suite. It was then invoked
explicitly on native WebGPU and passed in 0.18 s. The two shared measurement tests and the custom-driver
thread-safety regression passed. Both adapter dimensions checked with
the optional upstream custom-solver feature enabled and compiled their
WASM examples. The two upstream MPM kernel library test targets compiled
and ran zero tests. A preliminary command selected the rigid-body
crates and asked Cargo for an MPM feature they do not define. The next run
targeted the correct MPM crates. An earlier full release build found an
incorrect relative source path after the Joints example moved into the
shared scene module. Commit `c46fd55` corrects the path.
[Component checks](2026-12-04-nexus-bevy-mpm-evidence/checks-ab0/summary.json) · [Earlier checks](2026-12-04-nexus-bevy-mpm-evidence/checks-4c6/summary.json)

The first browser switch sequence produced two unsuccessful spatial
starts. Individual runs and a second four-route switch sequence completed
on the same tab. The initial HTTP process on port 8791 accepted connections
but closed requests without serving content. After validating the same
document root separately, the executor replaced that process and verified
all files by content hash over HTTP. An initial NVIDIA repeat omitted
the native display variable and failed during window creation. Repeating
with the active desktop display produced the exact GPU checkpoints.
[First switch](2026-12-04-nexus-bevy-mpm-evidence/chrome-delivery-c46/summary.json) · [Completed switches](2026-12-04-nexus-bevy-mpm-evidence/chrome-switch-sequence-c46/summary.json) · [HTTP repair](2026-12-04-nexus-bevy-mpm-evidence/http-8791-replacement.json)

The historic URL regression ran all 14 full-size routes in 166.62 s on
Chrome, including camera movement, HUD, pause, single-step and resume.
The production Box Pile then received pointer and Shift events in a
separate 7.89 s run. Between the captured checkpoints it recorded an
actual hit, an applied spring, a release and a miss. The test captured
the pile after release and settling. The earlier interaction milestone
contains the separate controlled contacted-body causation experiment.
[14 routes and controls](2026-12-04-nexus-bevy-mpm-evidence/chrome-legacy-c46/summary.json) · [Real grab](2026-12-04-nexus-bevy-mpm-evidence/chrome-legacy-c46/grab/production/summary.json) · [Prior causation experiment](2026-12-03-nexus-bevy-interaction-terrain.md)

The standalone upstream TileLang viewer and the integrated c46 viewer each
passed a locked Cargo check with the optional TileLang feature. The first
unconfigured attempt tripped upstream's CPU compiler assertion. The two
successful checks used its documented Rust 1.98.1 toolchain, bootstrap
flag and disabled mutable-reference noalias. These were compilation checks.
All Bevy runtime physics in this record ran on its built-in GPU path.
[Integrated compile](2026-12-04-nexus-bevy-mpm-evidence/tilelang-check-c46.log.gz) · [Upstream compile](2026-12-04-nexus-bevy-mpm-evidence/tilelang-check.log.gz)

Linux also ran the original fourteen gallery scenarios from the qualified
binaries through their longer historical checkpoints. All fourteen passed
on the RTX 4090 and produced nonuniform captures.
[Linux legacy matrix](2026-12-04-nexus-bevy-mpm-evidence/linux-legacy-c46-retrieved/summary.json)

Several attempts at the older native Metal regression reached their physics
checkpoints but returned a single-color framebuffer. The app correctly
rejected these captures. Keeping the system awake and activating the
specific test window did not by themselves restore a valid image. After
closing the task's Chrome window, a diagnostic Dam Break build at tick 180
reported an unoccluded 2,400 × 1,560 surface, an acquired swapchain texture
and view, and 1,082,814 pixels different from its first pixel. It produced
a 777,462-byte PNG. The first production legacy matrix after closure
returned valid images for 10 of 14. A targeted retry added Dynamic 2D and
Box Pile. No raw framebuffer or swapchain state was captured in the original
one-color runs, so those receipts alone cannot identify their cause.
[Initial captures](2026-12-04-nexus-bevy-mpm-evidence/native-legacy-c46-mac/summary.json) · [Metal instrumentation](2026-12-04-nexus-bevy-mpm-evidence/native-capture-discriminator/post-close/run.log.gz) · [Post-close matrix](2026-12-04-nexus-bevy-mpm-evidence/native-legacy-c46-post-close/summary.json) · [Focused retries](2026-12-04-nexus-bevy-mpm-evidence/native-legacy-c46-targeted-retry/summary.json)

Dynamic Insertion 3D also completed on the same c46 binary with the
finite driver pacing changed from four ticks per display frame to one.
At tick 1,000 it contained 50,005 bodies and produced a 1,007,964-byte
PNG. The spatial Sand Emitter reached the 250,200-particle cap and all
five requested historical ticks at both pacing rates. At the slower rate
1,440 render frames completed, but the first paced attempt still returned
a uniform screenshot. The ordinary 180-tick Sand Emitter earlier in this
run had produced a 685,445-byte Metal image.
[Paced capture evidence](2026-12-04-nexus-bevy-mpm-evidence/native-legacy-c46-paced-retry/dynamic-insertion/capture.png) · [Metal MPM Sand Emitter](2026-12-04-nexus-bevy-mpm-evidence/native-mpm-c46-mac/sand-emitter/on/summary.json)

A same-scene instrumented rerun isolated the spatial emitter's uniform
capture at tick 1,391. Bevy had received a transition from visible to
occluded, both swapchain texture and view were absent, and all 45 render
pipelines were ready. The screenshot request mapped 14,976,000 zero bytes.
A separate diagnostic held the same terminal physics tick and waited 15 s
for the window surface. No drawable became available. These observations
identify a window-presentation failure in that run. Its external cause
was unmeasured. The screenshot validity check rejected the uniform image.
[Swapchain and pixel evidence](2026-12-04-nexus-bevy-mpm-evidence/metal-3d-capture-diagnostic/sand-emitter-paced-run02/sand-emitter/ordinary-capture-request/summary.json) · [Bounded surface wait](2026-12-04-nexus-bevy-mpm-evidence/metal-3d-capture-diagnostic/sand-emitter-paced-run02/sand-emitter/surface-ready-retry/summary.json)

The final product retry used the original spatial Sand Emitter executable
with SHA-256 `26c56565502c0d19c2ca8be50712ff464476efecb7594097d53e90b55d6cc126`.
The finite driver used 16 ticks per presentation frame and activated the
test process at 13.29 wall seconds. It reached ticks 1, 11, 21, 1,381
and 1,391 with 250,200 particles. The final image remained uniform.
Across ordinary and focused runs, 13 of 14 historical scenarios had a
valid native Metal image at their historical end ticks. The remaining
limitation is that supplemental Metal cap screenshot. All 17 MPM scenes
had valid Metal images at their main protocol endpoints. The three
cap counts and the Chrome historical URLs have independent passing
receipts.
[Final activation timing](2026-12-04-nexus-bevy-mpm-evidence/native-late-activation-sand-emitter-v3/activation-time.json) · [Original terminal output](2026-12-04-nexus-bevy-mpm-evidence/native-late-activation-sand-emitter-v3/stdout-stderr.log.gz)

## Publication

The fork's `main` matches upstream `523fe683f1a173b607bde9c219efc8a55f13127b`.
The integration branch fast-forwarded to `2c8a43fc3626d305b7a35716c4e5c8df0e8a4e9c`.
Its README Cargo examples pin the binary-qualified Rust revision `c46fd55`.
The four later commits change the packaging script and documentation. The
current default packager ran real Cargo and wasm-bindgen against that Rust
source, in its original build paths. It reproduced all 34 served files
byte for byte in 8.67 s with the warmed target. The independent root-path
rebuild also created a functional package layout. Its WASM modules had
different hashes. The earlier shared/standalone time measurements use
the paired build manifests above.
[Fork](https://github.com/VeoveoAI/nexus/tree/bevy-0.20.1) · [Git publication](2026-12-04-nexus-bevy-mpm-evidence/publication.json) · [Final packager run](2026-12-04-nexus-bevy-mpm-evidence/package-c46-35345actual.json) · [Byte comparison](2026-12-04-nexus-bevy-mpm-evidence/comparison-current-default.json)

A synthetic Cargo/bindgen fixture separately exercised the packaging
script's default profile, profile replacement, symlink destinations, failed
builds and concurrent publication. Its fake module bytes validate the
filesystem operations. The real browser and WASM evidence use the actual
compiler and GPU.
[Packaging fixture](2026-12-04-nexus-bevy-mpm-evidence/package-alias-fixture-35345/summary.json)

The stable localhost gallery alias moved atomically from the previous
14-scene package to the measured shared package. All 34 HTTP responses
matched the local file hashes before and after the switch. An actual Chrome
navigation found 29 unique scene links and fetched every destination. The
first index checker counted the rigid-body and MPM sections and overlooked the
five stress-test routes. The corrected assertion counts all preserved
routes and the 17 upstream MPM routes.
[Stable gallery](http://127.0.0.1:8791/gallery/) · [HTTP identity](2026-12-04-nexus-bevy-mpm-evidence/stable-publication.json) · [Stable Chrome index](2026-12-04-nexus-bevy-mpm-evidence/chrome-stable-index-retry/summary.json)

A stable-URL Box Pile run also exercised exact ticks and live controls
after the pointer changed. The executor reused the same temporary Chrome
window for index, Erosion and controls.
[Stable controls](2026-12-04-nexus-bevy-mpm-evidence/chrome-stable-controls/summary.json)

## Independent review

After the stable deployment, the final read-only review used the existing
OpenCode session with `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`. It took 487.36 s.
The export verified the requested model for this invocation. The reviewer
read the report, checked commit ancestry and the exact dependency pin, then
inspected the scene registry, per-gate comparisons, Erosion controls, package
manifests and Metal swapchain receipts. Of its 14 tool calls, one was a file
read and 13 were shell commands. One shell command assumed the Erosion
comparison JSON contained an object and exited 1. The reviewer then read
the array correctly and reproduced its numerical values. It returned
“PASS with declared numerical misses.” Its wording about the dry control
needs one correction. The wet arm and both dry arms each executed the
physics simulation using the same native binary. The deterministic Sand
equivalence is specific to the same-browser control.
[Audited tool sequence and timings](2026-12-04-nexus-bevy-mpm-evidence/final-review/audited/audit.json) · [Review text](2026-12-04-nexus-bevy-mpm-evidence/final-review/audited/verdict.txt) · [Evidence manifest](2026-12-04-nexus-bevy-mpm-evidence/manifest.json)
