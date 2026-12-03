# Direct Box pile device feature fix

The native direct pilot failed at `request_device` before tick 1 because it
requested every advertised adapter feature. The Metal adapter advertised
experimental ray queries, mesh shader features and cooperative matrices.

`cpu` is a copy of `../box-matched-direct/source`. It requests baseline
WebGPU features. `gpu` is a copy of `../box-matched-direct-gpu/source`. Its
explicit timing run also requests `TIMESTAMP_QUERY` when available. The
portable Nexus kernels use core compute. Native Nexus Metal-only subgroup
kernels are selected against `GpuBackend::Metal`, while this fixture uses
`GpuBackend::WebGpu` on both platforms. Adapter limits, core code, scene,
physics configuration, exact checkpoint schedule and measurement code are
unchanged. See the two single-file patches and `SHA256SUMS`.

Build once from each required source, using separate output paths or copying
and hashing the artifact before reusing a target directory:

```sh
cargo build --locked --release -p nexus_examples_3d --features box-browser-reference --bin box_browser_reference
```

Run the CPU executable with no flags. Run the GPU executable with
`NEXUS_DIRECT_GPU_SAMPLING=1` to sample timestamps. A device without this
feature can complete physics with no GPU timing samples. Confirm tick 600
and exact receipts at 1, 2, 60, 240 and 600. Preserve stdout, stderr, binary
hash and elapsed time for each execution. Use a fresh pilot output directory.

For a new Chrome artifact, build with `--target wasm32-unknown-unknown`, run
`wasm-bindgen` with the original matching version (0.2.130) and stage on a
fresh route. The `run_reference`, `run_timed_reference` (GPU fixture) and
`status_json` exports are unchanged. Recompare exact checkpoint physics and
GPU timing availability before using the new artifact in comparisons. The
previous Chrome artifacts and receipts remain valid at their original paths.
