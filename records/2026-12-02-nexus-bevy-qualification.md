# Nexus/Bevy 0.20.1 qualification

Date: 2026-12-02. **Goal complete.** Component, native and owner-Chrome gates
O1–O6 pass on the ninth source snapshot. O7 is accepted as **PASS WITH LIMITATIONS**,
with no blocking findings. The exact tested source is pushed on `bevy-0.20.1`.

## Implementation and source

The optional `bevy_nexus3d` crate pins **Bevy =0.20.1**. Bevy owns the renderer
and its WebGPU device/queue; Nexus owns physical state. GPU pose conversion
writes an instance buffer used by a custom Bevy cuboid pass. CPU observations
select at most four bodies. The original workspace default members remain
Bevy-free. [Design](https://github.com/VeoveoAI/nexus/blob/c207797810cc4f9602244a8bd50bd96181a9192e/crates/bevy_nexus3d/DESIGN.md),
[reference instructions](https://github.com/VeoveoAI/nexus/blob/c207797810cc4f9602244a8bd50bd96181a9192e/crates/bevy_nexus3d/README.md).

The fork is `VeoveoAI/nexus`, branch `bevy-0.20.1`, based on
`c94e14bd1a8a20408a1fb159364b57a5347c0198`. The [implementation branch](https://github.com/VeoveoAI/nexus/tree/bevy-0.20.1) is pushed. The source is committed as
`e1e461f1449e9a603d79a9141d6e7dacec99f844` (shader portability) and
`c207797810cc4f9602244a8bd50bd96181a9192e` (adapter); the final tree is
`a7d1c11028298bb27d771edf5f6cec5f8a9f0801`.
The ninth [source snapshot](2026-12-02-nexus-bevy-evidence/ninth-checks/source-snapshot-ninth-freeze.txt)
has SHA-256 `948e66d5944e9cdac51f2c554bfbe9bc4f90a4c045ac6d3a8e175d1377cfb78b`.
All 29 changed committed file blobs match that tested snapshot exactly
([committed-blob verification](2026-12-02-nexus-bevy-evidence/source-delivery/final-source-commit-verification.json));
[remote branch verification](2026-12-02-nexus-bevy-evidence/source-delivery/source-push-result.json) confirms the same commit. The
build-time logs correctly identify the upstream HEAD plus uncommitted source
hashes; committing did not change the built source. Cargo.lock SHA-256 is
`10b4735798b90bea012766721bb0429b5593637649d49c29108f24254975cd7b`.

Implementation: custom coder **GPT-6.2 Sol**. Unattended builds/probes and the
owner's Chrome: custom builder **GPT-6 Luna**. Architecture, source review, image
review and qualification decisions: coordinator, saved configuration
**GPT-6.2 Astra**; no independent provider execution identifier was exposed for
that running coordinator. Workers did not spawn agents. Source edits and checks
were serialized. Native and browser GPU probes were also serialized.

## Deterministic and kernel checks

All final reference checks exit 0: native/all-targets and WASM checks, four
adapter library tests, one finite-probe finalization test, whole-workspace format
check, and scoped strict Clippy. The last six-command sequence ran
22:13:54–22:14:02 UTC. The finalization test verifies that missing final draw or
timestamp tags cause an explicit bounded failure; a returned below-resolution
clock is represented separately from a missing sample. The new reset test also
proves stale publication rejection, recapture of unchanged authoring, and capture
of deferred PostUpdate entity replacement before render consumption.
[Commands, timings and log hashes](2026-12-02-nexus-bevy-evidence/ninth-checks/checks-ninth-summary.txt).

The unchanged seventh-snapshot shader corrections also passed two SPIR-V/WGSL
translation tests, a matrix-lane ownership test, and an extended direct-Metal
tree-dynamics comparison with the CPU reference. That last GPU test covered
**20 configurations × five environments**, including 64 DOFs, ancestry bit 63,
and inactive packed tail slots; actual test execution took **26.62 seconds**.
This direct-Metal kernel regression is distinct from the adapter's shared wgpu
device path. The seven affected shader/test files are byte-identical in the final
source ([hash comparison](2026-12-02-nexus-bevy-evidence/ninth-checks/seventh-shader-to-ninth-verification.json)). [Check trace](2026-12-02-nexus-bevy-evidence/seventh-checks/checks-seventh-summary.txt).

The owner-Chrome compilation sweep processed all 148 translated WASM shader
modules: **142 passed**, including both corrected multibody preparation kernels.
Six SIMD modules failed because their WGSL lacks the subgroup extension. Source
inspection confirms those six are instantiated only by Nexus's existing direct
Metal solver under both the `metal` feature and `GpuBackend::Metal` runtime guard;
the adapter does not load them. The sweep created shader modules and read their
compilation information; it did not dispatch every kernel or prove every pipeline
fits default device limits. [Complete sweep result](2026-12-02-nexus-bevy-evidence/seventh-checks/shader-sweep-browser-result.json).

## Native integration

Commands are the locked release reference with `--probe jointed-stack` or
`--probe reserved-slots`, plus `--screenshot <PNG path>`. Both final runs
(`ninth-verified`) exited 0 and reported **submitted = observed = drawn tick 600**,
at a fixed 1/60-second step. The accepted runs needed no recorded window activation
intervention; the harness can raise only its spawned process if necessary.
The reports contain no physics, probe or screenshot error. Actual device and
queue handle equality is true on the Apple M3 Max through wgpu's Metal backend.

| Measurement | Ground + 64 boxes + hinge | Reserved slots |
|---|---:|---:|
| Process wall time | 13.641 s | 11.712 s |
| Pipeline initialization CPU wall time | 84.337 ms | 79.329 ms |
| Total physics encode/submit CPU time | 1,648.820 ms | 807.876 ms |
| Selected observations / mapped bytes | 51 / 16,116 | 14 / 4,136 |
| Timestamp readback bytes | 6,512 | 5,456 |
| GPU physics at tick 600 | 3.803707 ms | 3.127790 ms |
| GPU pose conversion at tick 600 | 0.004458 ms | 0.010750 ms |
| GPU draw at tick 600 | Unavailable: reversed endpoints | 0.118750 ms |

These are instrumented run measurements, not throughput benchmarks. Setup/compiler/
cache costs are separate: the earliest cold native pipeline initialization took
26.824 seconds. Warm-process initialization must not be presented as cold cost.

Box 1 falls **0.730276 m** and settles near y=0.319724 m. Peak broad-phase pairs
are 64, with no accumulated capacity or coloring failure. The finite probe adds
selected inspections approximately every 15 submitted ticks; ordinary adapter
observations remain at 60-tick intervals. The accepted jointed run has **46 unique
arm ticks**, gaps at most 15 ticks, and all 45 signed angular increments positive,
each below 1.072 radians. Rotation is **19.72703 radians**, averaging **1.97270 rad/s**
over ten simulated seconds, against target 2.8. This proves sustained motor response,
not exact velocity tracking. Sampled world-anchor drift is at most **0.132 mm**.
Sampled GPU render-position composition errors are below **0.00000034 m**, including
the nonidentity visual transform. Maximum observation payload here is 316 bytes;
the public four-body cap is 412 bytes. Summed payload bytes match report metrics.

The reserved scene records two additions, two removals, two slot remaps, eight final
bodies and two instance-buffer allocations. Three paused tick-1 snapshots preserve
survivors 2 and 7 exactly. The fresh replacement is observed at [1.75, 4, 1.25].
This final native run did not observe the old body-100 identity or a discarded reply;
its asynchronous timing differed from the retained eighth run, which did record
an actual discarded replacement observation. Browser before/after inspections
provide the final-source entity-identity evidence. No claim is made that every run
forces a late GPU reply. [Final jointed report](2026-12-02-nexus-bevy-evidence/ninth-native/native-probe-jointed-stack-ninth-verified.json),
[final reserved report](2026-12-02-nexus-bevy-evidence/ninth-native/native-probe-reserved-slots-ninth-verified.json),
[coordinator numerical review](2026-12-02-nexus-bevy-evidence/ninth-native/native-ninth-coordinator-review.json).

Both PNGs are byte-identical to the previously decoded and visually reviewed eighth
captures: settled stack and rotated arm; surviving boxes and orange replacement.
They are actual Bevy GPU captures, separate from CPU draw-submission tags.

| PNG | Dimensions / bytes | SHA-256 |
|---|---|---|
| [Jointed](2026-12-02-nexus-bevy-evidence/ninth-native/native-jointed-stack-ninth-verified.png) | 2240 × 1400 / 451,900 | `8efa5ec18e37b9fc6b54b0ce3b913810c101d00fc06e1ac87242b7186003cd21` |
| [Reserved](2026-12-02-nexus-bevy-evidence/ninth-native/native-reserved-slots-ninth-verified.png) | 2240 × 1400 / 456,407 | `7d1baba3852655c295aa9394677aaa0cb981eb9d6fb92daa7a777c04e0e00b29` |

Earlier harness defects are preserved, not counted as final passes: eighth-run
JSON omitted its final pipe drain despite valid raw reports and recorded exit 0;
the first ninth analyzer divided by zero for repeated same-tick observations.
The analyzer was corrected and checked offline before the final two runs. Raw
reports and process exits are now saved before derived analysis. Earlier occluded
runs and their long wall times are not performance results.

## Build artifacts

Final locked release builds exited 0 in four seconds (native) and three seconds
(WASM), using populated caches. Packaging used wasm-bindgen 0.2.129 and took two seconds.
[Build trace](2026-12-02-nexus-bevy-evidence/ninth-checks/builds-ninth-summary.txt).

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Native reference | 67,080,656 | `dadf09c2d8cf6bb674ac1d2764ef5d7df1117a732959a0d06264f6f105580d41` |
| Raw WASM | 53,793,733 | `21d1d4f5f7ad7cec7e003dafd03bb7cfb2951a86f6ac81450a3adc3f106e19c8` |
| Packaged WASM | 56,976,261 | `4c1712d5cf9c1a5fdabaf393fb61f6d56ba17da9719400518a9727d21ee772f8` |
| Browser glue JS | 109,883 | `850cc2bb7b737c7a203bf7eb1f176bd34c9348fe0ceb19fd0f5235520ae8e42a` |

## Browser integration

The owner-Chrome probe used the persistent DevTools relay on 127.0.0.1:9334 and
immutable `site-ninth` at 127.0.0.1:8790. It created its own new window and closed
its task target at completion. The full run took **29.770 seconds**,
22:23:04.477–22:23:34.247 UTC, exit 0. Startup reached paused generation 0 in
2.330 seconds. Bevy reports `BrowserWebGpu`; device and queue identity checks both
pass. The browser redacts its adapter name, so its physical device identity is
not independently established by that field. [Full trace and measurements](2026-12-02-nexus-bevy-evidence/ninth-browser/browser-ninth-full-ui.json),
[exact CDP harness](2026-12-02-nexus-bevy-evidence/ninth-browser/browser-ninth-full-ui.mjs).

| Browser measurement | Jointed scene | Edited reserved scene |
|---|---:|---:|
| Play-to-completion wall time | 10.125 s | 10.078 s |
| Submitted / observed / drawn tick | 600 / 600 / 600 | 600 / 600 / 600 |
| Pipeline initialization CPU wall time | 127.400 ms | Same initialized pipeline |
| Physics encode/submit CPU sum | 1,543.500 ms | 663.300 ms |
| Observations / payload bytes at main completion capture | 42 / 5,400 | 26 / 3,416 |
| GPU physics at tick 600 | 4.915200 ms | 3.342336 ms |
| GPU pose conversion at tick 600 | Below exposed timer resolution | 0.065536 ms |
| GPU draw at tick 600 | 0.065536 ms | 0.065536 ms |
| Timestamp transfer bytes | 6,512 | 5,456 |

The jointed run includes **42 unique arm ticks**, gaps at most 19, all signed
increments positive and below 1.325 radians. Rotation is 19.72703 radians; sampled
pivot drift is at most **0.131 mm**. A separate final body-1 inspection adds 124
payload bytes and confirms its 0.730276 m fall. Neither run has an invalid health
interval. Maximum observation payloads were 316 and 220 bytes respectively.

The recorded real mouse and keyboard sequence proves Play/Pause/Step/Reset:
Reset reaches generation 1; Play advances to tick 63; Pause holds that tick for
1.5 seconds; Step advances exactly to 64. A queued generation-1 observation
followed by Reset reaches generation 2, with fresh observations and no retained
old-generation samples. This does not prove a deliberately forced late GPU callback.
Canvas focus plus real KeyD triggers the expected fixed-topology rejection before
physical mutation (67 instances, tick 0); Reset restores generation 3 paused at
0 with 67 instances. No API fallback was used for that rejection.

A further real Reset, Tab focus and `r` typeahead switch the actual scenario
select from index 0 to 1. Both trusted `input` and `change` events are recorded.
The reserved scene reaches generation 5. At paused tick 1, real Add/Remove/Replace
buttons preserve bodies 2 and 7 across four inspected edit stages. Counts finish
at +2/−2 with two slot remaps and two buffer allocations. Body 100 changes entity
identity from `12884901662` to `12884901661`, with fresh authored pose [1.75, 4, 1.25].
The edited scene then completes tick 600. This run contains no discarded-ID sample;
it directly proves replacement identity and fresh-state behavior. Selected pose
requests use the documented diagnostic API; playback/lifecycle controls use real UI input.

The coordinator decoded and visually reviewed both final browser PNGs after two
animation frames at completion. The images show the settled stack and rotated arm,
and the edited green boxes with orange replacement, with matching 600-tick UI.

| Browser PNG | Dimensions / bytes | SHA-256 |
|---|---|---|
| [Jointed](2026-12-02-nexus-bevy-evidence/ninth-browser/browser-ninth-jointed600.png) | 3456 × 1994 / 341,711 | `5c09084f7613ec68edcfc8d27a180a80e1b231e590b246520dd749ecdd7588e6` |
| [Reserved](2026-12-02-nexus-bevy-evidence/ninth-browser/browser-ninth-reserved600.png) | 3456 × 1994 / 364,193 | `f27b4440f03ace7bec48523f109c296a935f75447809bcdb5658564281d8b95e` |

No uncaught browser exception or GPU validation error occurred in the final run.
One Bevy warning states that default debanding has no effect with the deliberately
selected `Tonemapping::None`; the captures and pass results remain valid. Bevy also
logs limited optional GPU preprocessing on this browser device. Cargo checks emit
preexisting workspace manifest lint-inheritance warnings; scoped strict Clippy passes.

## Final model acceptance

The coordinator authorized the final model only after O1–O6 passed and the PNGs
were reviewed. OpenCode version `0.0.0-hosted-computer-20261019-final-darwin-arm64`
ran the explicit model **`deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`**, default variant,
in session `ses_f9886b549c5f4284904d6c302b1af1a7`. The exported session metadata and
all **48 assistant messages** confirm that provider/model pair. No substitute was used.
The session ran **22:28:46.730–22:39:47.230 UTC (660.500 seconds)**, exited 0 and
recorded outcome `succeeded`. OpenCode reports cost **$0.091986772**; token usage
is retained in the export, not presented as an independently audited bill.

Verdict: **PASS WITH LIMITATIONS, zero blocking findings.** The coordinator accepts
that verdict for this scope. The model used tools to re-hash all 29 source files,
inspect dependency/device ownership and lifecycle code, recalculate motor motion
from raw observations, compare payload sums, verify UI input paths, and inspect
PNG signatures/dimensions and file identities. It did not drive Chrome, rerun
physics, build code, or modify the source. This is independent source/evidence
review, separate from the builder's measured native and browser runs.
[Exact brief](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-brief.txt),
[reviewed input report](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-report-input.md),
[unaltered model verdict](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-verdict.txt).

The machine trace has **70 tool calls: 68 shell, one read, one unavailable bash**.
There are **65 successful calls and five failed attempts**, subsequently corrected:
two zsh separator/quoting errors, two Python assumptions about JSON field shapes,
and the unavailable bash tool retried as shell. Four shell tools have wrapper
status `completed` but nested exit code 1; the audit uses those exit codes. The
model's approximate “30” call count is superseded by this exact trace. A prior CLI
launch rejected an unprefixed session ID before any model inference. None of
these reviewer/launcher errors was a source defect.
[Per-tool inputs, timings, exit statuses and output hashes](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-coordinator-audit.json).

| Model artifact | Bytes | SHA-256 |
|---|---:|---|
| [JSONL trace](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-attempt2.stdout.jsonl) | 742,861 | `60e5354e343ec52981e11e1a99cbb7fa1826042f6f5ee32b3e57ff87c002d1c7` |
| [Session export](2026-12-02-nexus-bevy-evidence/final-acceptance/final-acceptance-session.json) | 486,266 | `3407dce5bf79d59c97d9d0ffd21b095ade6aef1a0d71a493abb7215005035215` |

The limitations are retained: Chrome redacts physical adapter identity; final
runs do not force a stale-entity reply or a native pipelined GPU run; the motor
responds but does not track 2.8 rad/s exactly; one native draw clock is invalid;
and external consumer workspaces have not been separately built. The source
branch has no matching GitHub Actions push run: CI triggers on `main` pushes and
PRs to `main`. Local macOS/WASM checks and owner Chrome are the qualified paths;
this report does not assert a Linux/full-workspace CI pass.

## Boundaries and corrections

The contract is 3D cuboids, a bounded body count, fixed jointed topology, and a
separate reserved-slot scenario supporting insertion/removal. MPM, imported robots,
PBR/shadows, scalable culling, general Rapier runtime semantics, older Bevy versions,
and hosted Veoveo integration are outside this slice. External git/path consumers
must reproduce the qualified root dependency patches and their own lockfile;
registry substitutions have not been qualified.

Unplanned fixes were driven by measured evidence: separate a self-colliding hinge
pivot because Nexus does not import Rapier's contact-suppression flag; remove
compiler-generated shader exit paths using existing stepped-iteration/indexing
utilities while retaining barriers and solver math; choose explicit tonemapping;
report invalid GPU clock endpoints rather than zero cost; and bound finite-probe
completion when a native window is occluded. The three upstream formatting hunks
were macro-argument layout only.
[Initial native findings](2026-12-02-nexus-bevy-first-native-runtime.md),
[browser shader diagnosis](2026-12-02-nexus-bevy-browser-shader-diagnosis.md).

A source review found a separate reset/publication race for applications that enable
Bevy's native pipelined renderer. The reference does not enable `multi_threaded`,
so this was a source-derived defect, not the cause of the browser harness failure.
Reset now retires the old authored Arc atomically with the generation change;
`Last` recaptures current entities and rejects stale publication. The deterministic
regression proves these handoffs. A multithreaded native GPU run was not performed.

Browser harness corrections were likewise distinguished from product errors:
wait for WASM initialization before diagnostics, allow only the known preceding
generation's error while Reset is pending, and focus the native select before
keyboard typeahead. The real select preflight recorded trusted input/change events.
[Failed attempts](2026-12-02-nexus-bevy-evidence/eighth-browser-attempts/manifest.json),
[selector preflight](2026-12-02-nexus-bevy-evidence/eighth-browser-selector/browser-eighth-selector-preflight.json).

Delivery: `origin/bevy-0.20.1` points to `c207797810cc4f9602244a8bd50bd96181a9192e`,
with a clean source working tree. The final local demo remains at
<http://127.0.0.1:8790/>. The obsolete eighth server on 8789 was stopped; the
existing Chrome relay remains running. Task-owned browser tabs were closed.
