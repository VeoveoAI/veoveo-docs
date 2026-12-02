# Nexus/Bevy first native runtime

Date: 2026-12-02. This is an intermediate execution record, **not final
qualification**. Both native scenarios reached 600 ticks, but the motor fixture
stalled and native frame presentation was not captured. The next source revision
must correct and requalify those boundaries.

## Source, agents and builds

The custom coder GPT-6.2 Sol implemented the optional adapter; the custom builder
GPT-6 Luna ran unattended checks and runtime probes. The coordinator reviewed
source and measured outputs. No OpenCode model acceptance ran during iteration.

Branch `bevy-0.20.1` remains based on
`c94e14bd1a8a20408a1fb159364b57a5347c0198`; implementation changes are uncommitted
at this boundary. The complete fifth source snapshot, including tracked diff and
untracked file hashes, is
`/tmp/nexus-bevy-qualification-2026-12-02/source-snapshot-fifth-freeze.txt`.
The resolved Cargo.lock SHA-256 is
`3a4b6d7f703249e64dc41f1378b2322acc0911dc47e871f41d01824d7385b6ef`.

The builder generated the lock, checked native/all-targets and WASM, and ran the
three focused adapter library tests, all exit 0, in **131 seconds** total
(20:45:58–20:48:09 UTC). Tests exercise bounded tick requests, pause/single-step,
reset/stale-generation rejection and lifecycle identity/rejection. These are
component tests, separate from GPU execution below.

Serialized optimized builds ran 20:48:50–20:51:28 UTC:

| Artifact | Time | Bytes | SHA-256 |
|---|---:|---:|---|
| Native `target/release/nexus-bevy-reference` | 77 s | 66,817,104 | `9bcaf39f7b05be93997234b91489489a630fd285e5322fb8d78a0f8aee25a1de` |
| WASM `target/wasm32-unknown-unknown/release/nexus-bevy-reference.wasm` | 81 s | 53,791,673 | `b56e976fff498abcdece190119fa22150cb5beee5fb24bbba74f341f685064b8` |

Both exit 0. This is compile evidence, not browser execution evidence. Summaries:
`lock-check-test-fifth-summary.txt` and `release-builds-fifth-freeze-summary.txt`
in the same temporary evidence directory.

## Native GPU measurements

Both fixtures use the actual Apple M3 Max GPU through wgpu's Metal backend,
Bevy 0.20.1 and Nexus 0.7.0. Reports confirm equal Bevy/Nexus device and queue
handles. Timestep is 1/60 second; all submitted, observed and draw-encoded final
tick fields are 600. A draw-encoded tick is not proof of presentation.

| Measurement | Jointed stack | Reserved slots |
|---|---:|---:|
| Process duration | 39.191 s | 10.376 s |
| Pipeline initialization, CPU wall time | 26,824.472 ms | 81.492 ms |
| Scene initialization, CPU wall time | 1.603 ms | 1.156 ms |
| Total physics encode/submit CPU time | 1,868.338 ms | 1,272.026 ms |
| Selected observation bytes mapped | 3,792 | 4,452 |
| Timestamp bytes mapped | 6,512 | 5,456 |
| Tick-600 physics GPU sample | 5.491457 ms | 3.046206 ms |
| Tick-600 conversion GPU sample | 0.008917 ms | 0.009875 ms |
| Tick-600 draw timer result | 0.0 ms, unresolved | 0.0 ms, unresolved |

The pipeline initialization values are wall time around initialization, not
isolated shader compiler measurements. The large first/second difference is
consistent with cache warming, but this run does not instrument that cause.
The draw timer currently saturates the endpoint difference; zero cannot yet be
interpreted as measured zero draw cost. A following revision will expose raw
endpoints and explicit unavailable/below-resolution results.

The jointed scene contains ground, 64 falling boxes, fixed pivot and arm, with
one impulse hinge. Twelve observations cover ticks 0, 1 and each 60-tick boundary.
Each carries three selected poses and render instances plus health, **316 bytes**.
Body 1 falls from y=1.05 m to 0.3197242 m. At tick 600 the GPU broad pair count is
65, no interval reports overflow or coloring nonconvergence, and sampled GPU
render transforms agree with body/local-transform composition within 0.000001 m.
This proves sampled motion, contact response and transform conversion, not the
accuracy of every body or a performance benchmark.

The reserved scenario starts with ground and seven boxes, steps once, inserts
body 100, removes body 1, replaces body 100 and completes 600 ticks. Its report
records two additions, two removals, two slot remaps and eight final instances.
Selected body observations are finite and no invalid interval is reported.
Surviving body state and replacement identities require the full lifecycle probe
analysis; mutation counters alone are not sufficient evidence.

## Failures and correction rationale

The native wrapper initially read a nested `status` object, while the serialized
report flattens status fields. This caused false assertion failures in
`native-probes-fifth-freeze-partial.json`. The raw application report was retained
and parsed correctly offline; this did not require rerunning the simulation.

The hinge arm's rotation changes only about 0.0723 radians by tick 300 and is
effectively unchanged at tick 600, despite target velocity 2.8 radians/second.
This fails meaningful motor actuation. Source inspection found that the fixed
pivot and arm overlap by 0.20 m, and Nexus's impulse-joint import does not retain
Rapier's `contacts_enabled(false)` setting. The sole initial collision pair and
arm translation away from the pivot corroborate contact opposing the constraint.
The approved correction moves the pivot collider behind the arm's rotation plane
and offsets its local anchor to preserve the world hinge point. The adapter must
document this collision-suppression limitation. No solver algorithm change is
proposed. The next probe must measure sustained signed angular motion and anchor
drift rather than accepting a finite or slightly changed pose.

Bevy also logged a missing TonyMcMapFace lookup texture. The minimal reference
will explicitly select `Tonemapping::None` for its custom cuboid output. A native
OS-window capture attempt found no matching window; no native screenshot is
claimed. Browser visual qualification and a native GPU capture remain pending.

Raw jointed log: `native-probe-jointed-stack.log`, 17,383 bytes, SHA-256
`7835560884be5c0055d2330b4cda44511025f11153952eb5f4a67993c8c4fb9c`.
Raw reserved log: `native-probe-reserved-slots.log`, 18,770 bytes, SHA-256
`aa94c0e69e4abf9d4a936e7774c31ed35fbf202f98b573a109c0c1bbd8af90d8`.
Both are under `/tmp/nexus-bevy-qualification-2026-12-02/`, with corresponding
JSON reports and unattended scripts. These are actual GPU physics outputs,
not provider fixtures or simulated tool outcomes.
