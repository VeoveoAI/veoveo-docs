# Nexus/Bevy browser shader diagnosis

Date: 2026-12-02. Intermediate evidence following the
[first native runtime](2026-12-02-nexus-bevy-first-native-runtime.md).
Chrome rendered the initial reference geometry but rejected a Nexus compute
shader before the first physical tick. Browser physics remains unqualified.

The custom builder GPT-6 Luna drove the owner's Chrome through the existing
approved DevTools relay. The custom coder GPT-6.2 Sol traced generated shader
control flow; the coordinator reviewed the evidence and authorized the narrow
portability correction described below. No OpenCode model acceptance ran.

## Artifact and browser result

The builder packaged the frozen fifth WASM build with wasm-bindgen 0.2.129 in
2.67 seconds, exit 0. Staged files in
`/tmp/nexus-bevy-qualification-2026-12-02/site-fifth/` were:

| File | Bytes | SHA-256 |
|---|---:|---|
| `index.html` | 7,725 | `78abd457773800cf16202d85de673bda2f8d3773a2d53d058626fef5aea504c4` |
| `nexus_bevy_reference.js` | 109,883 | `ae7b908390b0be3beb9880114468cbe749e534e99eb147cb0b055527e7f980ab` |
| `nexus_bevy_reference_bg.wasm` | 56,974,474 | `c7599c2641b0d3cff7cecf80c1cd26bbccdd43b9b25ae3c4577784f4e8179cf3` |

The page was served on `http://127.0.0.1:8786/` in the builder's own Chrome
window/tab. An initial five-second CDP evaluation bound expired during startup;
that harness failure was recorded separately from application behavior. The
subsequent status capture ran 21:02:54.953–21:02:55.089 UTC and reported:

- Actual WASM status `phase=error`, submitted tick 0, observed tick null, no
  physical observations, and zero mapped observation bytes.
- Backend `BrowserWebGpu`; equal Bevy/Nexus device and queue handles. Browser
  adapter name is empty, so this report does not independently identify its GPU.
- Device limits: 10 storage bindings per stage, 32,768 bytes workgroup storage,
  4,294,967,292-byte maximum buffer/storage binding. Timestamp queries enabled,
  but no timing result available before failure.
- Pipeline initialization CPU wall time 131.899999 ms; scene initialization
  4.8 ms. These values are not browser shader execution or GPU timings.
- WGSL creation error at line 2870: `workgroupBarrier` is reached from control
  flow the browser considers nonuniform. Diagnostic notes identify the branch
  at line 443 (`if _e95`) and private-global read at line 410 (`global_1`).

The screenshot visibly contains the colored box stack, ground grid and orange
arm, together with the error and tick-zero diagnostics. It establishes the
initial raster path, not physical advancement or a completed frame at tick 600.
`browser-fifth-initial.png` is 406,603 bytes, SHA-256
`23f2711320e49699f90630ed359df980783b678c1e172a198703949de3edab4b`.
Status and tool results are in `browser-resume.json` and `browser-resume.log` in
the same temporary evidence directory. The coordinator inspected the image.

## Shader identity and diagnosis

A task-tab-only `GPUDevice.createShaderModule` interception was installed before
reloading the immutable fifth site to attempt direct shader capture. After a
bounded 90-second wait, the page remained Loading with null application status
and zero intercepted modules. JS/WASM resource entries showed completed fetches,
but the cause of this stalled reload was not established. This attempt produced
**no shader capture** and is not treated as a successful probe.

The coder instead prepared an out-of-tree Naga matcher, which the builder ran
against the exact fifth WASM SPIR-V artifacts using cached Naga 30.0.2 and the
same SPIR-V parser/WGSL writer options as wgpu. In **1.18 seconds**, it found one
candidate matching all three diagnostic lines exactly:

`dynamics-multibody-compute_dynamics_pre-gpu_mb_compute_dynamics_pre.spv`.

The translated WGSL is 185,256 bytes, SHA-256
`697f8ef762087e6e59bbb0c77b7299c572bf0e707f9a5f66edb6138439c7be2e`, at
`/tmp/nexus-bevy-qualification-2026-12-02/wgsl-line-match/dynamics-multibody-compute_dynamics_pre-gpu_mb_compute_dynamics_pre.wgsl`.
Two Coulomb-kernel candidates matched only one line and were excluded. This is
reproduced translation of the build artifact, not claimed direct capture of
Chrome's module source. Exact line correspondence identifies the failed kernel.

The barrier's own `t > 1` guard uses the uniform packed-lane count. The coder
traced nonuniform escape paths introduced by standard Rust stepped iteration
and fixed-array indexing into the generated outer switch. The approved change
uses existing Khal `StepRng` and Nexus unchecked-index helpers in three locations:
the direct body-Jacobian iteration, CRBA ancestor-mask access, and parallel matrix
addition. The CRBA access requires the existing `lane < ndofs <= 64` invariant.
The change must preserve iteration order, arithmetic, ownership of each matrix
element and all synchronization barriers. It does not disable shader validation.

Design/fork documentation is updated before implementation. Qualification must
include affected multibody/CRBA correctness tests, a real Chrome shader-validation
sweep and the original native/browser reference scenarios. The reference's
impulse hinge does not itself exercise this multibody kernel; passing that scene
alone would not validate the shader correction's numerical behavior.

## Sixth source checks

Before the shader correction, the sixth revision added the separated hinge
geometry, explicit tonemapping, raw timestamp diagnostics, optional native PNG
capture and CI/README instructions. Lock generation, native and WASM checks,
three library tests and scoped Clippy with denied warnings passed. Build/check
logs are `checks-sixth-*` in the temporary evidence directory.

The post-lock source snapshot is `source-snapshot-sixth-checked.txt`, SHA-256
`afc2606b94f43a9cff8c94967fd6fffa86cc237fac8cb594d61f713fb6da184e`.
Cargo.lock SHA-256 is
`10b4735798b90bea012766721bb0429b5593637649d49c29108f24254975cd7b`.
No sixth release binaries or runtime probes were produced before source release
for the shader correction.

Workspace formatting failed only on three unmodified upstream macro invocations
in `gravity_and_lu.rs`, where rustfmt requires multiline arguments. The coordinator
approved those bounded formatting changes so the required formatting check can
pass with the shader correction. No broader formatting rewrite was authorized.

The task tab and temporary server were closed after diagnostic collection. The
approved Chrome relay remains running for subsequent checks. Final source,
runtime artifacts and model-driven acceptance are still pending.
