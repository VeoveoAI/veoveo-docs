# Nexus fork and Dimforge's Bevy integration precedents

Date: 2026-12-02. The user requested a fork of `dimforge/nexus` and an investigation of the best Bevy integration, including lessons from Dimforge's previous work. This adds fork evidence and historical source findings to the [earlier Nexus audit](2026-12-02-nexus-bevy-integration-investigation.md). The integration below is a recommendation, not an adopted design or implemented feature.

## Completed fork

[VeoveoAI/nexus](https://github.com/VeoveoAI/nexus) is a GitHub fork of `dimforge/nexus`, with a clean local checkout at `/Users/rozgo/VeoveoAI/nexus`.

| Item | Verified value |
|---|---|
| GitHub fork flag and parent | `true`, `dimforge/nexus` |
| Default and checked-out branch | `main` |
| Local HEAD, origin/main, upstream/main | `c94e14bd1a8a20408a1fb159364b57a5347c0198` |
| Git tree | `5544b2f829e31fe680f042ed7aaf07bf8c8beacf` |
| Origin | `git@github.com:VeoveoAI/nexus.git` |
| Upstream | `git@github.com:dimforge/nexus.git` |
| Source divergence and working tree | None at verification |

No integration branch, source modification, build, deployment, or upstream message was made. Existing uncommitted documentation and earlier research records were preserved.

## Recommendation

Add an optional **`bevy_nexus3d` adapter crate inside the Nexus fork**, with a small example that builds natively and for the browser. Keep Bevy dependencies in that adapter and retain Nexus's independent solver and existing Kiss3d viewer. Start with rigid bodies and the WebGpu backend on both targets. On macOS, this still permits wgpu to use Metal internally; it does not mean choosing Nexus's separate direct-Metal backend.

The adapter should combine three existing patterns:

1. **GPU integration from Dimforge's `bevy_wgsparkl`:** share Bevy's device and queue, convert simulation buffers to render instances on the GPU, and draw those buffers without a full pose readback.
2. **ECS lifecycle from current `bevy_rapier`:** explicit synchronization stages, entity/handle mapping, deliberate pose ownership, and removal handling that works even when no fixed physics tick occurs.
3. **Current Nexus semantics from its own viewer:** body-origin poses, body-local visual offsets, refreshed GPU indices after topology changes, and render buffers that CPU uploads cannot overwrite.

This is preferable to treating Nexus as a replacement implementation behind all of `bevy_rapier`'s API. Rapier's builders describe inputs to Nexus; they do not imply that every Rapier runtime capability, query, event or controller exists in Nexus. The [earlier audit](2026-12-02-nexus-bevy-integration-investigation.md#integration-risks-that-affect-the-design) records the capability gaps and overflow/replay limits.

Keeping the initial adapter in the fork also gives its example the same workspace dependency patches as Nexus. A separate consuming workspace would have to reproduce any necessary root patches and pins deliberately; dependency-local Cargo patches are not an integration strategy. The adapter can be separated later if a concrete release/maintenance need justifies it.

## What Dimforge already demonstrated

### Direct GPU precedent: bevy_wgsparkl

This is a **Dimforge-owned repository**, not merely the community project `fslabs/multiphysics_examples`. At inspected revision `6d06a36`, its code:

- Creates physics pipelines using Bevy's `RenderDevice` and allocates a shared buffer with `STORAGE | VERTEX` usage. [Startup](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/startup.rs#L21)
- Encodes physics, then a particle-to-instance conversion, and submits through Bevy's `RenderQueue`. [Step ordering](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/step.rs#L71)
- Writes position/deformation data directly into the render buffer and binds it as an instance vertex stream for drawing. [Conversion binding](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/prep_vertex_buffer.rs#L83), [GPU conversion](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/prep_vertex_buffer3d.wgsl#L44), [draw](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/instancing3d.rs#L207).

That establishes a source-level GPU-to-Bevy rendering pattern. It does not establish that the historical program builds or runs on today's toolchain.

Its limitations explain why the new adapter should reuse the architecture rather than transplant the implementation:

| Historical behavior | Lesson for Nexus |
|---|---|
| Bevy 0.15 and wgpu 23 | Port against Bevy 0.20.1/wgpu 30; render schedules and shader imports have changed. |
| Physics runs in `Update`, with a fixed step size per rendered frame | Use explicit fixed ticks or bounded tick requests independent of frame rate. [Plugin](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/lib.rs#L23), [example timestep](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/examples/cube.rs#L106) |
| The extracted component clones its CPU instance vector as well as an `Arc` buffer handle | Extract handles, counts and generations; do not clone a full CPU instance array every frame. [Extraction](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/instancing3d.rs#L34) |
| Startup stops graphics setup after finding an existing particle batch | Implement supported insertion/removal and buffer reallocation explicitly. [Setup](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/startup.rs#L69) |
| `NoFrustumCulling` and a simple lighting shader | Useful for the first visual proof; not proof of PBR, shadows, picking, scalable culling or current CPU transforms. |
| Feedback readback is commented out; the Wgsparkl testbed excludes its blocking feedback on WASM and records a two-way-coupling gap | Use asynchronous observations and qualify native/browser behavior separately. Do not claim physics parity from shared rendering code. [Adapter feedback](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/src/step.rs#L150), [testbed limitation](https://github.com/dimforge/wgsparkl/blob/d857579f14ee09b3e80672c8c8727f0c89380e27/src_testbed/step.rs#L171) |

The historical Wgsparkl repositories' license metadata and files need care: `bevy_wgsparkl`'s [LICENSE](https://github.com/dimforge/bevy_wgsparkl/blob/6d06a360515fd3fd338368e350ba82b7f1f65e65/LICENSE) states additional usage conditions. It must not be described as an unrestricted Apache example on the strength of a repository badge. No source was copied in this investigation; the recommendation is a fresh adapter based on the integration pattern.

### Current ECS precedent: bevy_rapier

The standalone `dimforge/bevy_rapier` repository is archived because the plugin **moved into `dimforge/rapier/bindings/bevy_rapier`**. Its README explicitly explains the relocation; current plugin manifest version 0.37.0 targets Bevy 0.20. This is continuing Bevy support. [Relocation notice](https://github.com/dimforge/bevy_rapier/blob/8e330d9df6c7d85fad1c42c90c13effc7cbb8415/README.md), [current manifest](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/bevy_rapier3d/Cargo.toml).

The reusable lifecycle design is concrete:

- Ordered `SyncBackend`, `StepSimulation` and `Writeback` sets, with configurable fixed/custom scheduling. [Plugin systems](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/src/plugin/plugin.rs#L247)
- Removal processing in `PostUpdate` even when stepping uses another schedule, so frames with no fixed tick still consume removals. [Removal scheduling](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/src/plugin/plugin.rs#L374)
- Entity-to-body maps and last-written transforms, with protection for remove-and-reinsert in the same frame. [Context](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/src/plugin/context/mod.rs#L1251), [removal](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/src/plugin/systems/remove.rs#L40)
- Recognition of intentional user transform edits separately from the plugin's own physics writeback. [Transform synchronization](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/bindings/bevy_rapier/src/plugin/systems/rigid_body.rs#L275)

For Nexus, writeback should normally mean GPU instance data plus requested CPU observations. Copying every pose into CPU transforms every frame would undermine the main benefit of this integration.

Steadyum provides another smaller CPU example with explicit maps, but its per-body CPU transform loop is not the desired GPU rendering path. [State](https://github.com/dimforge/Steadyum/blob/34ef41334d59ae898860d73db724231e4bf6c409/src/physics/state.rs#L7), [systems](https://github.com/dimforge/Steadyum/blob/34ef41334d59ae898860d73db724231e4bf6c409/src/physics/systems.rs#L56). Rapier itself moved its testbed from Bevy to Kiss3d to reduce dependency and maintenance costs, another reason to keep the adapter optional. [Changelog](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/CHANGELOG.md).

## Concrete adapter shape

Proposed location: `crates/bevy_nexus3d`, plus a native/WASM example. Before implementation, write its owning `DESIGN.md` and record the fork's upstream base and intended deviations. This investigation does not change the platform architecture or select Nexus for an existing deployed service.

| Responsibility | Proposed implementation |
|---|---|
| Authoring and input | Bevy components describe supported bodies, colliders, joints and deliberate commands. Durable scenario IDs remain separate from Bevy entities. |
| GPU ownership | Initialize khal with Bevy's `RenderInstance`, `RenderAdapter`, `RenderDevice` and `RenderQueue` through `WebGpu::from_device`. Request needed limits/features before Bevy creates the device. |
| Clock | Main-world fixed ticks or bounded requests determine physical advancement. Carry tick identity into extraction, submission and observations. Rendering frequency does not set simulated time. |
| Execution | One owner serializes Nexus GPU mutations. Submit physics, then pose-to-instance conversion, before the Bevy draw that consumes those results, on the same queue. |
| Rendering | Own a custom persistent instance buffer. CPU extraction carries descriptors, not a pose mirror. No normal CPU prepare/upload path may overwrite compute output. |
| Mapping | Map scenario IDs and Bevy entities to Nexus environment/body handles and current GPU indices. Refresh after supported topology changes and allocations; invalidate stale generations. |
| CPU consumers | Selection, camera following and semantic observations use explicit, tick-tagged asynchronous projections. CPU transforms and bounding boxes are not assumed current merely because the GPU picture moved. |

The current compatibility evidence is favorable: our viewers pin Bevy 0.20.1; that renderer declares wgpu 30; Nexus 0.7.0's pinned khal 0.4.0 also declares wgpu 30. This is manifest alignment, not a resolved combined dependency graph. [Bevy manifest](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_render/Cargo.toml), [Nexus manifest](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/Cargo.toml), [khal manifest](https://github.com/dimforge/khal/blob/57ad7b6badd5bbdaa59462de282847abe8080912/Cargo.toml).

Nexus already uses the shared-device constructor in its Kiss3d viewer and disables CPU instance uploads for GPU-written buffers. Render from final `body_poses` plus local visual offsets: `collider_poses` is refreshed before the solver's substep loop and is not automatically the final display pose. [Device sharing](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_viewer/viewer.rs#L550), [buffer ownership](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_viewer/graphics.rs#L796), [pose semantics](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_rbd/pipeline/rbd_state.rs#L673).

Do not make raw Bevy-encoder interoperability a prerequisite: Nexus exposes `step_encoded` with a khal encoder, while khal's raw wgpu encoder ownership is not established as a public integration surface. Separate command buffers ordered on the shared queue provide the source-supported first approach. Bevy 0.20.1's render graph is a schedule, so old render-node integration examples need adaptation. [Nexus stepping](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_rbd/pipeline/rbd_step.rs#L72), [Bevy renderer](https://github.com/bevyengine/bevy/blob/v0.20.1/crates/bevy_render/src/renderer/mod.rs#L35).

The existing Nexus pipeline lazily finalizes state asynchronously and handles capacity readbacks/resizing. A lower-level step integration must deliberately preserve those responsibilities. A zero-full-pose-readback draw path does not mean every engine operation is synchronization-free. [Pipeline](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src/pipeline.rs#L70), [capacity handling](https://github.com/dimforge/nexus/blob/c94e14bd1a8a20408a1fb159364b57a5347c0198/src_rbd/pipeline/rbd_step.rs#L677).

## First decisive implementation gate

Proposed fixture: a fixed ground, 64 dynamic boxes, and one motorized hinge, using 600 requested ticks at 1/60 second. These are experiment inputs, not measured capacity or stability claims.

1. Resolve and lock the combined dependencies; build the same adapter natively and for WASM with Nexus's required Rust-GPU toolchain and browser shader features.
2. Show that Nexus and Bevy share the actual GPU device/queue, with no substitute CPU simulation. Record shader validation errors and required limits separately for native and the owner's Chrome.
3. Run, pause and single-step. Compare selected body observations at declared ticks; verify the hinge responds, contacts work, and render data follows the final physical pose. No native/browser bitwise-equivalence claim is implied.
4. Verify that full pose arrays are not downloaded for ordinary drawing. Start with explicit culling disabled for the tiny fixture; test picking/camera projections separately. PBR, shadows and scalable culling are subsequent renderer work.
5. Exercise supported insertion/removal, reset, reallocation and same-frame lifecycle cases. Unsupported Nexus operations fail explicitly. Overflow invalidates the affected qualification result rather than silently producing accepted evidence.
6. Measure cold shader compilation, CPU submission, GPU physics/conversion/render time where timestamp queries exist, and readback bytes/latency separately. Add MPM, imported robots and Axionomy integration only after this gate.

## Execution evidence and limits

The coordinator performed architecture review and synthesis; workspace configuration names that role GPT-6 Astra, while no independent provider model identity was exposed. The custom **coder, GPT-6.1 Sol**, performed the read-only historical source audit. The custom **builder, GPT-6 Luna**, created and verified the fork. Workers did not spawn agents.

The GitHub connector had no fork operation, so the builder used the authenticated GitHub CLI. `~/k3s-builds` was absent. It wrote an unattended wrapper at `/tmp/nexus-fork-2026-12-02/run.sh` and started it at **18:38:48 UTC**. The log ends at `gh repo fork dimforge/nexus --org VeoveoAI`, with no captured exit status or next marker; the cause and exact fork creation time are unknown. The fork was subsequently confirmed through GitHub. A continuation, `verify.sh`, cloned it, configured/fetched remotes, and verified identities from **18:39:20 to 18:39:34 UTC: 14 seconds**. That duration is the combined clone/verification phase, not a separately measured fork latency. No application fix was needed.

| Fork evidence file under `/tmp/nexus-fork-2026-12-02/` | Bytes | SHA-256 |
|---|---:|---|
| `run.log` | 1,307 | `071e9cd33343fb3322b1dfed09d1d34821d8c438bc4f263e20bef0d333894b32` |
| `summary.txt` | 450 | `e1da4b27db7e20c734221c18068e92fa4990b185e58ff9813bf60502d4c55362` |
| `run.sh` | 2,073 | `d1245cf2e9a75454f2a048b6ee71d054a4284cbfa3cf2d5af2eb32459af8fb40` |
| `verify.sh` | 1,648 | `856c0270354ed23ced70ddb03e127ee67f9d33da2130fa0d42aa874e870af418` |

Historical audit checkouts and acquisition/hash evidence remain under `/var/folders/wv/ckzszrqd2d59czjf43q0fqdm0000gn/T/dimforge-bevy-history.u5l8xa3q/`. `clone-results.json` records acquisition outcomes; `source-evidence.json` records inspected file sizes and digests. Five initial clones took **13.091 seconds** together; a later wgmath clone took **1.875 seconds**. Source reading and analysis time was not separately measured. All six checkouts were reported clean.

| Source | Inspected revision |
|---|---|
| dimforge/bevy_wgsparkl | `6d06a360515fd3fd338368e350ba82b7f1f65e65` |
| dimforge/wgsparkl | `d857579f14ee09b3e80672c8c8727f0c89380e27` |
| dimforge/rapier | `475caa3ff4646fd9a796b67d14116256f4962bc7` |
| dimforge/bevy_rapier | `8e330d9df6c7d85fad1c42c90c13effc7cbb8415` |
| dimforge/Steadyum | `34ef41334d59ae898860d73db724231e4bf6c409` |
| wgmath/wgmath, reached through dimforge/wgmath | `ac89dceb8a33778e895303cd606da38afb015192` |

Example byte evidence: `bevy_wgsparkl/src/step.rs` is **7,516 bytes**, SHA-256 `b0cc0b1133fe92332bf16477ef866df50b925a8a6b62b170610a51ebe781a875`. The standalone `dimforge/wgrapier` lookup returned 404; historical wgrapier was found in the wgmath repository. This was a source-location correction, not an engine failure. One web-tool request for the Rapier bindings directory failed; the GitHub connector and source checkout supplied the files.

**Repository qualification:** the fork relationship, remotes, identical commit/tree identities and clean checkout are verified. **Component/runtime qualification:** no combined build or physics test ran. **Deployed/browser qualification:** no Chrome session or deployment was attempted. **Model-driven acceptance:** no OpenCode call was made; this is a research task. There are no simulation output bytes, performance measurements or synthetic fixture outputs to present as successful execution. The source supports the proposed integration; a working Nexus/Bevy application remains to be demonstrated.
