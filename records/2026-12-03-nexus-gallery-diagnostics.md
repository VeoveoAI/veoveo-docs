# Live diagnostics and controls in the Nexus Bevy gallery

The six gallery examples use one diagnostics HUD and a structured snapshot on
the exact Bevy 0.20.1 pin. Compact mode shows rolling app FPS and wall-frame
time, the shared wgpu backend and adapter identity when exposed, Bevy Update
and Render CPU wall spans, fixed rate and submitted tick, body/joint/particle
counts, latest Nexus host step in milliseconds and a GPU solver pass sum with
its sample tick. Details include fixed iterations, Bevy main-world entity and
frame counts, completed render frame count, reserved capacity, rigid and MPM
substeps, observer age and mapped observation bytes. The text refreshes at 4 Hz.
The rolling one-second window uses actual elapsed wall time and keeps measuring when virtual time
is paused or advanced manually.

The Update span brackets Bevy’s Update schedule. The Render span starts before
ExtractCommands and ends after PostCleanup in the render world. They measure
host elapsed time. The Nexus GPU figure sums timestamped solver passes on a
sampled tick. Physics submission runs inside the render schedule. Adding these
values would double-count overlapping work. The 2D adapter now exposes the
same sampled solver timing as 3D, independently opt-in with `gpu-timing`.

Both the visible Bevy UI and the accessible browser text use the same source.
The page polls the text at 4 Hz, and a synchronous status bridge remains
available. A finite probe hides the HUD before taking its scene screenshot so
text cannot make an otherwise blank scene pass the framebuffer check.

[Open the interactive gallery](http://127.0.0.1:8791/gallery/)
· [implementation](https://github.com/VeoveoAI/nexus/tree/c23b80cfb0e69bd3e76218cde47d339a1345ee1a)
· [shared diagnostics code](https://github.com/VeoveoAI/nexus/blob/c23b80cfb0e69bd3e76218cde47d339a1345ee1a/crates/bevy_nexus_shared/src/gallery.rs)

## Native releases and profiling boundaries

GPT-6.2 Sol implemented the shared diagnostics and input plugins. GPT-6 Luna
ran the locked builds and GPU probes. GPT-6.2 Astra reviewed the code, checked
the capture hashes, and compared each final count and the observation byte
total with the preceding gallery milestone. Source was
`c23b80cfb0e69bd3e76218cde47d339a1345ee1a` with tree
`4fc96988145e74bf0e2e84ee5e0dd15a29289e4f`. Each finite release ran on an
Apple M3 Max via Metal using the original checkpoint series and four fixed
steps per render opportunity. All six had matching counts, valid captures,
the same physical observation byte totals as before, and measured GPU solver
samples. The table uses one gallery process at a time. The observation column excludes timestamp buffers and framebuffer screenshots. Run time includes startup, observation waits and capture. Each GPU measurement covers a single sampled tick.
[Isolated results and links to each receipt](2026-12-03-nexus-gallery-diagnostics-evidence/native-checks.json)

| Scene | Final tick | Bodies / joints / particles | Sampled Nexus GPU cost | Mapped for observations | Run time |
|---|---:|---:|---:|---:|---:|
| [dynamic-insertion](2026-12-03-nexus-gallery-diagnostics-evidence/retry/dynamic-insertion/summary.json) | 1,000 | 50,005 / 0 / 0 | 6.209 ms at 960 (35 passes) | 3,432 B | 38.114 s |
| [box-pile](2026-12-03-nexus-gallery-diagnostics-evidence/isolated/box-pile/summary.json) | 600 | 4,001 / 0 / 0 | 3.561 ms at 600 (35 passes) | 2,256 B | 3.408 s |
| [joints](2026-12-03-nexus-gallery-diagnostics-evidence/isolated/joints/summary.json) | 300 | 221 / 355 / 0 | 17.239 ms at 300 (82 passes) | 1,092 B | 6.437 s |
| [dam-break](2026-12-03-nexus-gallery-diagnostics-evidence/isolated/dam-break/summary.json) | 600 | 5 / 0 / 80,000 | 10.540 ms at 600 (257 passes) | 70,928 B | 7.452 s |
| [sand-emitter](2026-12-03-nexus-gallery-diagnostics-evidence/retry/sand-emitter/summary.json) | 1,391 | 5 / 0 / 250,200 | 26.001 ms at 1,380 (107 passes) | 1,680 B | 26.777 s |
| [joint-lattice](2026-12-03-nexus-gallery-diagnostics-evidence/retry/joint-lattice/summary.json) | 120 | 4,096 / 8,064 / 0 | 1.373 ms at 120 (35 passes) | 240 B | 4.578 s |

The first batch produced six scene-only PNGs, but another interactive Dam break process shared the GPU. For example, Dam break’s sampled cost was 14.169 ms in that batch and 10.540 ms on the isolated repeat. On the initial isolated attempt, Dynamic insertion and Sand emitter reached their exact physics checkpoints but produced single-color frames. The validator rejected both. Each passed a separate rerun with the same archived executable and inputs. macOS enumerated their task windows on screen. A separate request to make the target PID frontmost failed to locate it, so the evidence does not establish that foreground focus caused the improvement. The earlier single-color frames were discarded by the application before encoding, so the cause remains unconfirmed. The lattice runner also failed while logging redirected stderr after the application finished. The corrected runner captured the lattice exit and image on retry.
[First batch](2026-12-03-nexus-gallery-diagnostics-evidence/native-checks-concurrent.json) · [isolated attempt](2026-12-03-nexus-gallery-diagnostics-evidence/native-isolated-attempt.json) · [three reruns](2026-12-03-nexus-gallery-diagnostics-evidence/native-retry.json)

In the ordinary running Dam break window, a single native HUD observation read
71.0 FPS / 14.08 ms per app frame at tick 322, 8.64 ms host physics step and
13.57 ms GPU solver time sampled at tick 300. Bevy Update showed 0.02 ms and
Render showed 24.41 ms. These fields sample different intervals. The values in
the final exact receipts include time spent paused waiting for capture and
cannot establish steady-state interactive FPS.

The code passed nine locked checks covering formatting, shared unit tests,
all six examples for native and WASM, strict Clippy in both dimensions, and
the standalone planar GPU timing feature without the HUD. Native 2D and 3D
release builds took 122.386 s and 136.733 s. WASM build and packaging
took 321.641 s. Five unit tests included an exact one-tick advance on a
230 ms manual clock, FPS warm-up, capture visibility and timestamp validity.
The installation snippets in both adapter READMEs pin the published implementation at c23b80c. An interim lock omitted Bevy UI feature edges. The committed lock includes
those edges and the tagged Bevy camera controller package.
[Check identities and timings](2026-12-03-nexus-gallery-diagnostics-evidence/checks.json)
· [unit results](2026-12-03-nexus-gallery-diagnostics-evidence/shared-tests.log)
· [release receipts](2026-12-03-nexus-gallery-diagnostics-evidence/release-builds.json)
· [native executable identities](2026-12-03-nexus-gallery-diagnostics-evidence/native-binary-manifest.json)

## Final source and input qualification

The first actual HUD screenshot exposed a missing middle-dot glyph in the bundled
Bevy font and an awkward line wrap. Release `02dbc27b108a7a04e83906fcec4ba84dd1e0862b`
(tree `b77cb75efb50449fe270a51c638aee746978d92b`) uses ASCII separators,
a shorter fixed-schedule row and a slightly wider responsive panel. This follow-up
changed text and panel width. The simulation, telemetry, observation and input
implementations are identical to c23b80c. The final revision passed formatting,
the shared tests, native example checks and strict Clippy for both dimensions.
[Final source](https://github.com/VeoveoAI/nexus/commit/02dbc27b108a7a04e83906fcec4ba84dd1e0862b)
· [final locked checks](2026-12-03-nexus-gallery-diagnostics-evidence/checks-final.json)

The final release builds took 15.667 s for the two native 2D examples, 18.946 s for the four native 3D examples and 119.021 s for the six-page WASM package. All six packaged WASM modules and all six archived native executables contain the final ASCII HUD and exclude the scratch input driver. [Binary markers and hashes](2026-12-03-nexus-gallery-diagnostics-evidence/final-binary-markers.json) · [Release commands and measured timings](2026-12-03-nexus-gallery-diagnostics-evidence/release-builds-final.json)

Two native integration runs injected keyboard, cursor, button, motion and wheel events through Bevy while running the ordinary gallery app on Metal. Both measured the camera's actual transform and the physics tick before and after actions. Dam break completed the full sequence in 3.600 s and Box pile in 3.992 s. Each toggled the HUD, expanded it, paused, advanced exactly one `FixedUpdate`, resumed, panned and zoomed. Box pile also orbited. Each produced distinct compact, expanded and hidden PNGs. The two expanded captures show readable final text over the simulated scene. The inputs were synthetic and the framebuffers were real GPU output. [2D capture](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/dam-break/expanded.png) · [3D capture](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/box-pile/expanded.png) · [before/after measurements](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/results.json)

The scratch driver at `8045e236f3600d947f7fa3033923e1b5029196b1` is a patch over the exact final release. An earlier 2D test omitted the aggregate `WindowEvent` stream used by Bevy’s picking backend. The corrected driver supplies both Winit event streams. A reused Cargo target then yielded the stock executable on one test attempt. The builder forced a fresh link and verified the fixture marker in each binary before recording the successful runs. [Reproducible driver patch](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/fixture.patch.gz) · [runner](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/run.py) · [artifact mismatch](2026-12-03-nexus-gallery-diagnostics-evidence/interactive/stale-target-diagnosis.json)

## What the browser build verifies

Binaryen 133 parsed each generated WASM module. Node checked the generated
JavaScript, and the staged HTTP probe compared the response body with the
packaged file for the gallery index and each example’s HTML, JavaScript and
WASM. All 19 requests returned HTTP 200 with matching digests. WASM assets
had the expected application/wasm MIME type. The checks passed on the final 02dbc27 package as well as its c23b80c predecessor.
[Asset identities](2026-12-03-nexus-gallery-diagnostics-evidence/web/manifest-final.json)
· [staged HTTP results](2026-12-03-nexus-gallery-diagnostics-evidence/web/http-stage-check-final.json)

A Node VM executed the unchanged inline JavaScript module from every staged
page against a simulated DOM and status provider. All six exposed the status
API, updated the accessible diagnostics while paused or failed, focused the
canvas on pointer down, and suppressed page scrolling/context menus over it.
A rejected WASM initialization surfaced an error and did not start the timer.
All six HTML files shared SHA-256
`c398420105ee599f459ea5bd1b239a9c54de65705f57372913ab997c04016b6f`.
[Executable offline check](2026-12-03-nexus-gallery-diagnostics-evidence/web/check-gallery-dom-offline.mjs)
· [results](2026-12-03-nexus-gallery-diagnostics-evidence/web/gallery-dom-offline-final.json)

The existing gallery service now serves 02dbc27 at the stable gallery URL. The original standalone Box pile and Dynamic insertion shortcuts resolve to the same final assets. The promotion retained the previous gallery target. The existing reference on port 8791 and the separate site on port 8790 both returned 200 afterward. [Reference liveness](2026-12-03-nexus-gallery-diagnostics-evidence/web/reference-liveness.json) [Live routes, bytes and digests](2026-12-03-nexus-gallery-diagnostics-evidence/web/live-routes.json)

The previously approved Chrome relay had ended. The running owner browser
was left undisturbed and no new connection was requested. Live browser
WebGPU measurements for the prior six ports are recorded separately. This
revision’s browser input, HUD rendering and numerical GPU diagnostics still
need a run in that browser. Full platform acceptance remains open at that gate.
[Previous Chrome qualification](2026-12-02-nexus-bevy-gallery-qualification.md)

## Upstream interactions and the next physics feature

The current Dimforge upstream HEAD is `c94e14bd1a8a20408a1fb159364b57a5347c0198`.
The shared viewer uses an OrbitCamera3d and a PanZoomCamera2d. Its controls
include play, pause, single step and restart. The source inventory covered 78 Rust files across the 2D examples, 3D examples and shared viewer. It found gravity vector and numeric editor drags and no pointer-to-rigid-body force or mouse joint. [Upstream input search](2026-12-03-nexus-gallery-diagnostics-evidence/upstream-input-search.json)
In the Bevy gallery, left drag pans in both dimensions, right drag orbits in 3D, and the mouse wheel zooms. Space pauses or resumes. While paused, N advances one fixed physics tick. D expands or collapses the diagnostics and H toggles the HUD. These controls use Bevy’s 0.20.1 camera controllers and input resources. Physical body dragging remains a proposed feature.
[Viewer camera code](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_viewer/viewer.rs)
· [upstream controls](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_viewer/ui.rs)

For physical interaction, start with Shift + left drag on one free rigid body in the box pile. That leaves the existing camera gestures available.
Use Bevy's pointer ray to select the nearest live Nexus collider on the GPU,
return its stable Bevy entity and local grab point, and apply a damped spring
from that anchor to the pointer target on fixed ticks. Release should preserve
momentum and remove the spring. A tick-tagged hit record keeps picking small
and allows an entity to be safely discarded if despawned. Bevy main-world
transforms retain authored poses while the bodies move on the GPU. Standard
CPU mesh picking would otherwise test the wrong locations. Qualify picking a
box after it falls, dragging it into another box, and releasing it before adding
articulated links or particle manipulation. [Bevy's custom picking backend example](https://github.com/bevyengine/bevy/blob/v0.20.1/examples/picking/custom_hit_data.rs)

The existing late pile discrepancy also first differs by one candidate pair at an observed checkpoint.
The independent browser solver and Bevy had 3,429 and 3,428 candidate pairs at
tick 60 with matched reservations. Comparing the first divergent pair on
untouched runs will distinguish scene initialization from later solver drift.
[Previous measurements](2026-12-02-nexus-bevy-gallery-qualification.md)
