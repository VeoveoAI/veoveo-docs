# Six upstream Nexus examples in Bevy 0.20.1

An application can install the 2D or 3D adapter from the fork, spawn physical
objects as Bevy entities, drive them in fixed time, connect entities with joints,
and draw thousands of simulated objects on Bevy's GPU. Six standalone
applications exercised this interface at their original Dimforge settings. All
six reached their final checkpoints and produced visible output on native Metal
and in the owner's Chrome WebGPU. Five met all of their predeclared physics
comparisons on both platforms. The sixth, the 4k pile, exceeded the 1 m
outer-bound margin after sustained contact. [Interactive gallery](http://127.0.0.1:8791/gallery/)
· [published fork](https://github.com/VeoveoAI/nexus/tree/bevy-0.20.1)
· [original comparisons and numerical thresholds](2026-12-02-nexus-bevy-gallery-default-parity.md)

| Example | What the application demonstrated | Last measured tick | Native / Chrome wall time |
|---|---|---:|---:|
| 3D Dynamic insertion | Added 50,000 bodies in fixed-tick batches while five boundaries and the existing simulated population survived | 1,000 | 34.319 / 12.075 s |
| 3D Joints | Connected 221 bodies, 193 multibody edges and 162 authored impulse joints. Measured 4.999895 m of slider travel and the two limited revolute joints’ relative angles | 300 | 7.068 / 6.610 s for default selection |
| 2D Dam break | Advanced 80,000 water particles against five boundaries with 25 MPM substeps. The surge front matched upstream to one cell at all six samples | 600 | 7.047 / 7.591 s |
| 3D Sand emitter | Added 1,800 particles every ten ticks. The count reached 250,200 at tick 1,381 and stayed there through the first skipped emission | 1,391 | 26.212 / 24.650 s |
| 3D Box pile | Simulated 4,000 seeded, rotated boxes and the ground. Four named free-flight poses agreed with upstream. Late extrema varied | 600 | 4.032 / 8.024 s |
| 2D Joint lattice | Held both pins and a sampled center weld within tolerance under load with 4,096 bodies and 8,064 active GPU welds | 120 | 1.005 / 1.530 s |

Wall time includes startup, exact observations and capture. The native and
browser harnesses have different startup and presentation costs. The individual
receipts contain pass timings for 3D, mapped bytes, checkpoint values and
frame images. Both dimensions report CPU timing. Each platform used the same
four fixed iterations per render opportunity for these finite measurements.
There was also a separate ordinary interactive browser run for every page.
[Native builds, measurements and screenshots](2026-12-02-nexus-bevy-gallery-native.md)
· [Chrome exact measurements and screenshots](2026-12-02-nexus-bevy-gallery-chrome-checkpoints.md)
· [ordinary interactive pages](2026-12-02-nexus-bevy-gallery-in-chrome.md)

## What crosses the engine boundary

The Dimforge precedent was its Rapier plugin’s separate dimensional crates and
component-based authoring. Nexus adds a different constraint. Constantly copying
GPU solver state into main-world transforms would make large scenes needlessly
expensive. The examples use the tagged Bevy 0.20.1 fixed-timestep, ECS and
mesh patterns. The bridge supplies GPU presentation and explicit observations.
[Dimforge integration investigation](2026-12-02-nexus-fork-and-dimforge-bevy-precedents.md)
· [Bevy 0.20.1 fixed-timestep example](https://github.com/bevyengine/bevy/blob/v0.20.1/examples/movement/physics_in_fixed_timestep.rs)
· [0.20 migration guide](https://bevy.org/learn/migration-guides/0-19-to-0-20/)

Bevy owns the entities, app clock, camera, lights, meshes and materials. A game
system can spawn a body and collider in `FixedUpdate` and refer to its Bevy
entity when authoring a joint. The adapter seals deferred edits in
`FixedPostUpdate` for that specific tick. It translates the resulting batches
to Nexus and submits them using Bevy’s wgpu device and queue. Nexus owns
physical poses, contact solving and MPM particles. The render integration reads
those GPU buffers. Games can request a tick-tagged observation for selected
entities without copying every transform to the CPU. The sand observation, for
example, mapped 60 bytes for health and two particles even when 250,200 were
live. The dam’s optional front histogram mapped 6,448 bytes per observation.
[Architecture and supported operations](https://github.com/VeoveoAI/nexus/blob/bevy-0.20.1/crates/bevy_nexus3d/DESIGN.md)

Two independently locked Cargo applications installed the Git dependency and
ran the public plugins in native windows. The falling body reached y=1.7635317 m
at tick 30 in each dimension. A third application despawned its middle entity
on tick 6 and inserted a new one on tick 7 of the same render frame. At tick 24
the GPU returned both surviving poses, the replacement at its own physical age,
and the retired entity as missing. The adapter reported one moved GPU slot.
[Source, lockfiles, build identities and real GPU receipts](2026-12-02-nexus-bevy-external-consumers.md)

Live free-body edits use declared capacity. Jointed and coupled topology is
sealed at startup. Bodies take their initial pose from a root transform. The
3D standard-mesh path uses Bevy 0.20.1 GPU mesh preprocessing, and the planar
path uses the 2D Nexus solver and Bevy materials. These measurements cover the
published Git dependency and the selected six applications. [3D crate](https://github.com/VeoveoAI/nexus/tree/bevy-0.20.1/crates/bevy_nexus3d)
· [2D crate](https://github.com/VeoveoAI/nexus/tree/bevy-0.20.1/crates/bevy_nexus2d)

## Physical comparisons

The default solver comparison uses two original native upstream processes per
scene. Dynamic insertion passed 46/46 checks per platform, joints 40/40,
dam break 30/30, sand 36/36 and lattice 30/30. A separate pair of upstream
runs exercised the two real revolute stops. Each platform passed all 28 scalar
checks for the three selected bodies. At tick 300 the second hinge reached
−0.19999862 rad upstream, −0.19999870 rad in native Bevy and −0.20000424 rad
in Chrome against its −0.2 rad stop. The angle is relative to its moving
parent. [Native hinge comparison](2026-12-02-nexus-bevy-gallery-evidence/parity/native/joints-revolute.json)
· [Chrome hinge comparison](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/joints-revolute.json)

Default Box pile missed four of 42 scalar checks on native and three of 42 in
Chrome. All seven were late outer bounds. Twelve fresh upstream runs compared
with the same two upstream references also missed one or more bounds each.
Against the envelope of the other eleven fresh upstream runs, six still missed
a bound. Four of six further native Bevy runs met all 1 m margins against the
expanded upstream sample. These observations establish the variability of this
metric. They leave the original failures intact. [Per-run upstream self-comparison](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/upstream-versus-itself.json)
· [plot and reference ranges](2026-12-02-nexus-bevy-gallery-default-parity.md#the-4000-box-pile)

A second experiment enabled deterministic ordering and matched the 4,001 body,
130,000 collision-pair and 63 solver-color reservations. On native, the largest
difference across the six bounds and four selected translations at the four
checkpoints was 0.000000800 m, using upstream's printed coordinates. With
the original upstream reservations in deterministic mode, its fixed 4,096-pair
allocation overflowed by 2,129 entries at tick 240 and some boxes fell through
the floor. The matched-reservation run had zero overflow at the sampled
checkpoints. When the reference was native and the Bevy run was in Chrome,
the maximum coordinate differences in the bounds were 1.934 m at tick 240
and 4.659 m at tick 600. [Native controlled measurements](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled/deterministic-comparison-native.json)
· [cross-backend measurements](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled/deterministic-comparison-chrome.json)
· [upstream control modes](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled)

A third experiment removed the native-versus-browser difference. A compute-only
build used the upstream seeded scene and solver on the same Chrome WebGPU
backend with the same reservations. Three previously identified shader
portability edits let the original sources compile in the browser. A getter
exposed convergence for observation. The independent build used its own device
and mapped all 4,001 poses for comparison. Bevy used its renderer’s device and
mapped only an aggregate and four selected poses. Both finished 600 steps with
zero observed overflow and finite output. The first pair agreed exactly on the
six bounds and four translations at tick 1. Bounds differed by at most
0.00000382 m at tick 60, 1.622 m at tick 240 and 6.619 m at tick 600. The
largest selected translation difference at 600 was 0.590 m. The compile and
run receipts identify the shader changes and toolchain. [Same-browser per-axis measurements](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled/same-browser-comparison.json)
· [independent solver build and run](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled/browser-solver)
· [unchanged scene identities and shader patch](2026-12-02-nexus-bevy-gallery-evidence/upstream-match/browser-box/manifest.json)

A fresh run of each browser executable reproduced its own bounds, pair counts
and selected translations at all four checkpoints. At tick 60 the standalone
solver reported 3,429 candidates and Bevy reported 3,428. At 600 the counts
were 16,275 and 16,075. The repeat shows a reproducible difference between
these two builds on this browser. Its cause is unresolved. The solver harness
uses upstream Rapier finalization and the viewer’s friction switch following
tick 1. The example uses the adapter’s reserved insertion path and selects
Simplified friction at startup. The two also create their devices in different
ways. The available measurements do not isolate the contribution of each.
[Repeated same-browser measurements](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/controlled/repeat-browser/comparison.json)

## Source and execution

GPT-6.2 Sol implemented the adapters, scene ports and qualification inputs.
GPT-6 Luna built the native and WASM releases and operated the owner’s existing
Chrome connection. GPT-6.2 Astra reviewed the architecture, compared the
actual solver observations and audited the evidence. The owner’s approved
DevTools relay was reused throughout the six-page suite and subsequent checks.

The upstream reference is Dimforge `c94e14bd1a8a20408a1fb159364b57a5347c0198`.
The main physics releases and independent consumers used
`9473b4fb2ef1754e596801ea28612d21ca6e90f7`. The supplementary hinge
selection and currently served joints module use `9883af2`. The gallery index
and packager arrived in `3cb42ef`. The install instructions landed in `cdef487`. The published head
`79da862ac51f0eaf609423784fb4fbaa88957b08` fixes the reference page’s WASM
readiness contract and contains the same Rust and Cargo sources as the hinge revision. Checks identified and corrected a dropped
exact-tick observation, 2D rigid material shader compilation, timestamp
capacity and CLI exit reporting. The native test/build log has 14 successful
commands, including scoped Clippy with warnings denied and locked native and
WASM compilation. [Build receipts and timings](2026-12-02-nexus-bevy-gallery-evidence/full-native/build-receipts.json)
· [upstream source and measurement method](2026-12-02-nexus-bevy-upstream-instrumentation.md)
· [planar shader correction](2026-12-02-nexus-bevy-gallery-evidence/planar-shader)

## Original reference regression and browser transport

Native jointed-stack and reserved-slots both submitted, observed and rendered
tick 600. Both returned zero and saved frames. A third invocation asked the
same executable to write its screenshot to a missing directory. It reported
the IO error, produced no file and returned exit code 1 after 10.439 s.
The binaries were built from the isolated `3cb42ef` worktree. The native probe
metadata also captured the documentation checkout’s later `cdef487` head,
so the build receipts and matching executable SHA identify the tested code.
[Native probes](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/native-probes-current3cb-summary.json)
· [native build identity](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/build-native.json)
· [negative exit and error](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/negative-screenshot-exit.json)

The first browser invocation exposed a real load-time bug. The reference page
exported a status function before wasm-bindgen had initialized it. The
corrected page publishes the bridge after initialization. The strict rerun used
the same approved relay and task-owned Chrome target. Real Play reached
observed and drawn tick 600 in 10.068 s for jointed-stack and 10.104 s for
reserved-slots. Trusted UI events selected the second scenario. Step, Add,
Observe and Remove changed the live population from 8 to 9 and back to 8
with one moved slot. A superseded harness attempt had expected the selection
to survive page reload. The final check selected or reset the scene explicitly.
[Jointed-stack and interactive edits](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/chrome-reference-3cb-htmlfix.json)
· [reserved-slots through tick 600](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/chrome-reserved600-htmlfix.json)

The workspace relay now acquires its local port before it can initiate a
DevTools handshake. A second invocation exits on the occupied port. An
offline check covered the occupied port, pending request and established
request path with an ephemeral listener and a simulated WebSocket. The
existing owner-approved process continued to carry all real Chrome checks.
[Offline guard verification](2026-12-02-nexus-bevy-gallery-evidence/reference-regression/relay-offline-test.json)

## Independent final review

The workspace’s final reviewer, Xiaomi’s MiMo-V2.6-Pro through OpenCode, read
the completed measurements after the native and browser runs. MiMo has no
runtime role in the crates. The review reused its previous session and took
101.525 s. The coordinator audited 14 completed read-only tool calls, including
12 shell commands with exit code zero. The session export confirmed the exact
provider and model for all nine assistant messages in this invocation. The CLI
returned 83,425 bytes of JSON events with SHA-256
`4bf928ae58c488d178ce4777c47c9fc08a674443283654cf28c4a4060205cd37`.

The reviewer verified the build tree, screenshot hashes, limited hinge angle,
sand readback, same-browser comparison inputs, reference tick 600 and negative
exit. It accepted the six runnable examples and retained the pile mismatch.
It spot-checked the numerical analysis. Its final text calls the two PNG hash
checks “binary/screenshot” checks. Both were screenshots, and the separate
source-tree hash identified the code. The coordinator’s first local export
command omitted the `session` subcommand and exited 1. The corrected export
succeeded without a second model invocation. [Actual tool calls and outcomes](2026-12-02-nexus-bevy-gallery-evidence/final-review/audit.json)
· [reviewer’s complete text](2026-12-02-nexus-bevy-gallery-evidence/final-review/verdict.txt)
· [invocation timing and output identity](2026-12-02-nexus-bevy-gallery-evidence/final-review/receipt.json)
· [export result](2026-12-02-nexus-bevy-gallery-evidence/final-review/export-receipt.json)
