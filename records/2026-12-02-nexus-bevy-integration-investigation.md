# Nexus integration with Bevy

Date: 2026-12-02. This continues the [browser simulation design exploration](2026-12-02-bevy-browser-simulation-design-exploration.md) after the user prioritized a physics engine that can execute on the GPU both natively and in the browser. It changes the recommended investigation priority, not the implemented architecture.

## Finding

**Nexus is a credible lead candidate for that requirement. Its public APIs support the essential Bevy integration, but a working Bevy integration has not been demonstrated here.** The inspected Nexus source has no Bevy plugin, dependency or integration example. Its supplied viewer uses Kiss3d. Targeted public searches also did not locate a maintained Nexus/Bevy plugin; that is a bounded search result, not proof that none exists anywhere.

The strongest evidence is the existing renderer integration: Nexus accepts a renderer's GPU device/queue and converts live physics pose buffers into render instance data without downloading every pose. This is a real source-level pattern to adapt to Bevy, rather than a requirement to modify the physics engine merely to obtain its state.

For the next investigation, choose **Bevy + Nexus using the WebGpu backend on both native and browser targets**, with Axionomy in its existing semantic role. Avian remains the simpler CPU-physics design in the earlier record, but it does not meet the stronger GPU-physics objective. Do not silently substitute it if Nexus fails a required capability.

## What is already compatible

| Question | Evidence | Boundary of the finding |
|---|---|---|
| Does Nexus actually support native and browser GPU execution? | Its official documentation and demos use the WebGpu backend natively and compile the viewer to wasm32 for browsers. | Upstream support, not a successful run on the owner's current device. |
| Is its graphics stack aligned with ours? | Nexus's pinned khal v0.4.0 requires wgpu 30; Veoveo's Bevy 0.20.1 USD lock resolves wgpu 30.0.1. | Required major versions align. A combined Cargo graph has not been resolved or built. |
| Can it reuse Bevy's device? | Public `WebGpu::from_device(instance, adapter, device, queue)` takes existing handles. Nexus's Kiss3d viewer uses that constructor with cloned render handles. | The constructor does not upgrade features or limits on an existing device. |
| Can Bevy draw directly from physics buffers? | Body poses, tensor buffers, the WebGpu buffer variant, and wrappers around foreign wgpu buffers are public. The supplied viewer uses these to populate GPU render instances. | A Bevy material/instance path and submission order still need implementation and tests. |
| Can Nexus write into Bevy's existing command encoder? | `step_encoded` accepts a khal encoder, but khal's raw wgpu encoder field is crate-private. | The currently demonstrated public path is separate command buffers, ordered on one queue. Direct integration into Bevy's existing encoder is not established. |

Sources: [Nexus runtime overview](https://nexus.dimforge.com/docs/user_guides/rust/simulation_structures/), [khal constructor](https://github.com/dimforge/khal/blob/main/crates/khal/src/backend/webgpu.rs#L269), [Nexus renderer sharing](https://github.com/dimforge/nexus/blob/main/src_viewer/viewer.rs#L550), [GPU render preparation](https://github.com/dimforge/nexus/blob/main/src_viewer/graphics.rs#L796), [ordered submission](https://github.com/dimforge/nexus/blob/main/src_viewer/viewer.rs#L1299), [encoded physics step](https://github.com/dimforge/nexus/blob/main/src_rbd/pipeline/rbd_step.rs#L84), [khal version requirement](https://github.com/dimforge/khal/blob/main/Cargo.toml), [Veoveo lock](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/Cargo.lock#L8422).

## Proposed Bevy adapter

```mermaid
flowchart LR
    X["Axionomy worker\nRules, committed actions and observations"]
    H["Bounded asynchronous host driver"]
    subgraph App["One Bevy / Nexus Rust application"]
        B["Bevy\nEntities, input, camera and rendering"]
        N["Nexus\nGPU physical state and solver"]
        Q["Shared wgpu device and queue"]
        P["GPU pose / instance buffers"]
        N -->|"ordered compute submission"| Q
        Q --> P
        P -->|"custom draw path"| B
    end
    X -->|"bounded action"| H
    H --> N
    N -->|"selected boundary readback"| H
    H -->|"measurements"| X
```

The adapter would own only the integration responsibilities:

1. Map Bevy entities and persisted scenario identifiers to Nexus environment/body handles. Refresh GPU indices and bindings when allocations or topology change.
2. Initialize khal from Bevy's existing instance, adapter, device and queue. Configure required device limits/features before Bevy creates the device.
3. Schedule a fixed physical window, submit physics work before the draw that consumes it, and let browser futures complete without blocking the page. Native `pollster::block_on` examples are not browser event-loop templates.
4. Draw from the live pose buffers or a GPU conversion into render instance buffers. Prevent CPU transform uploads from overwriting those instances.
5. Supply deliberate CPU projections for selection, camera tracking, culling and semantic measurements. A GPU-moved object does not automatically update Bevy's CPU Transform or bounding box.

Nexus remains the physical-state writer; Axionomy commits actions and accepts observations. The bounded request/observation loop, stale-reply checks, interruption semantics and physical-replay limits from the earlier exploration still apply. The proposed adapter is neither a new MCP service nor another physics engine.

The public buffer chain is `RbdState::body_poses` → `Tensor::buffer` → `GpuBuffer::WebGpu` → wgpu Buffer. The inverse `GpuBufferSlice::from_wgpu`/mutable counterpart allows a kernel to target a render-owned buffer; the caller must get its memory layout right. [Pose API](https://github.com/dimforge/nexus/blob/main/src_rbd/pipeline/rbd_state.rs#L683), [tensor API](https://github.com/dimforge/vortx/blob/main/src/tensor/tensor_impl.rs#L225), [buffer variants and foreign slices](https://github.com/dimforge/khal/blob/main/crates/khal/src/backend/any_backend.rs#L242).

## Integration risks that affect the design

**Device limits and browser shaders.** Nexus's standalone viewer requests 1 GiB buffer/storage-binding limits and 19,904 bytes of workgroup storage. These are viewer settings, not measured minimums for our scene. Derive the required limits from the chosen workload instead of copying them blindly. Its native Vulkan path has a passthrough-shader workaround that cannot be assumed available in Chrome. Browser shader builds enable `web-compat`; Rust-GPU produces SPIR-V and browser wgpu translates through Naga to WGSL. The source contains regressions for browser uniformity restrictions that native validation misses. Native success therefore does not qualify the browser. [Viewer setup](https://github.com/dimforge/nexus/blob/main/src_viewer/viewer.rs#L348), [shader build](https://github.com/dimforge/nexus/blob/main/crates/nexus_rbd3d/build.rs#L10), [browser shader regression](https://github.com/dimforge/nexus/blob/main/src_rbd/pipeline/test_color_buckets.rs#L163).

**Physics capability coverage.** Rapier builders are source descriptions; Nexus runs its own solver. Its documented high-level GPU path does not provide the ordinary CCD, sensor-hook, force/impulse or kinematic-position workflows. Heightfields are also not accepted directly; the documented terrain representation is a triangle mesh. Use a declared supported scenario contract rather than exposing unsupported builder methods as if they worked. [Supported settings and limits](https://nexus.dimforge.com/docs/user_guides/rust/rigid_bodies/).

The inspected source does expose free-body pose/velocity updates and multibody motor control. A pose setter teleports; it is not continuous kinematic collision behavior. The adapter must validate handle lifecycle because some setter paths ignore unavailable handles. Some CPU readback helpers return empty vectors on errors, so the observation adapter must distinguish failure from a valid empty world. [Runtime setters](https://github.com/dimforge/nexus/blob/main/src/state.rs#L817), [motor control](https://github.com/dimforge/nexus/blob/main/src/state.rs#L1359), [readbacks](https://github.com/dimforge/nexus/blob/main/src/state.rs#L769).

**Topology and overflow.** The CPU-authored scene is not a current mirror of the GPU world. Ordinary scene edits followed by finalize can restore authored positions; the limited runtime insertion path has its own shape, environment and capacity restrictions. Batch environments require matching topology and parameters. Collision-capacity growth does not restore contacts omitted in the overflowed step. Treat such a step as invalid evidence for an accepted physical outcome rather than continue reporting a clean run. [Runtime edits](https://nexus.dimforge.com/docs/user_guides/rust/reading_and_modifying/), [batching and capacity](https://nexus.dimforge.com/docs/user_guides/rust/batched_simulations/).

**Replay.** Nexus documents an optional deterministic mode for identical inputs on the same machine and build. That does not establish native/browser or cross-GPU bitwise equality. Its reset snapshot contains useful physical state but does not reconstruct topology or serialize the complete multiphysics world. A physical checkpoint paired with an Axionomy point still needs its own qualification. [Determinism and resets](https://nexus.dimforge.com/docs/user_guides/rust/reading_and_modifying/).

Use the WebGpu backend for the first native/browser comparison. Selecting native CUDA or direct Metal would abandon the demonstrated shared-wgpu-buffer integration and introduce another interoperability question. The current README also excludes Safari; the intended first browser is the owner's Chrome. [Backend and browser scope](https://github.com/dimforge/nexus).

## The smallest decisive qualification

Build one Bevy scene containing a fixed ground, a small box stack and a motorized hinge. Use the exact same source and physics parameters for native and browser builds, the same WebGpu backend, and a custom drawing path that consumes the Nexus GPU pose buffer. Do this before adding Axionomy, imported robots, map streaming or large experiments.

The acceptance evidence should establish:

- The dependency graph contains the intended wgpu version and both components share the actual device/queue; no second device is created accidentally.
- All required shaders validate in Chrome, the requested limits are available, and no CPU backend or alternate renderer silently substitutes for GPU execution.
- Fixed steps produce measured motion and stable contacts; the motor changes physical state. Read selected poses at known ticks and record the exact engine/configuration identity.
- Compute submissions precede rendering of their results. Draws stay current without downloading the complete pose array every frame. Selection/culling behavior is tested independently.
- Supported insertion/removal and buffer reallocation preserve existing state and refresh the Bevy mapping. Unsupported operations fail explicitly.
- Warm physics time, CPU submission time, GPU timestamps when available, render time, readback bytes/latency and cold pipeline compilation are measured separately. A tiny scene proves interoperability, not GPU speedup or capacity.

After that gate, attach one bounded Axionomy action/observation cycle and test interruption between physical advancement and semantic commit. Large-unit benchmarks, checkpoint fidelity and any learned controller are subsequent separate qualifications.

## Source audit and execution evidence

The coordinator reviewed primary documentation and the local Bevy dependency lock. The custom coder agent, **GPT-6.1 Sol**, inspected clean shallow upstream checkouts without compiling or editing them:

| Source | Inspected identity |
|---|---|
| Nexus main | c94e14bd1a8a20408a1fb159364b57a5347c0198 |
| khal tag v0.4.0 | 57ad7b6badd5bbdaa59462de282847abe8080912 |
| vortx tag v0.5.0 | e7b9add21702a2656d7c39dbd848d33157e51b17 |

The checkouts are under `/tmp/nexus-bevy-audit.Ft91Rx/`. Nexus and these dependency checkouts contain no upstream Cargo.lock, so the audit establishes declared dependency alignment, not a resolved combined build. Searches inspected Bevy references, manifests, backend construction, buffer access, encoder ownership, viewer dispatch, browser shader configuration, controls and readbacks. Public links above point to main for navigation; the table records the actual examined identities.

No Nexus/Bevy integration binary was built, no native or browser simulation was run, and no frame rate, physical accuracy or throughput was measured. The earlier Chrome relay attempt exited without diagnostics, so no further browser attempt was made for this source investigation. No application changes, engine forks, deployments or external messages were made.
