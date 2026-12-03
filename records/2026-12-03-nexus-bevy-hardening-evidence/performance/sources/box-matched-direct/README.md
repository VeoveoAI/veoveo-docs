# Matched direct Nexus Box pile performance fixture

The source starts from the independently qualified c94 WebGPU Box pile
fixture, including its recorded browser shader portability patch. It keeps
the upstream seeded 4,000 boxes, one ground, four substeps, gravity, 4,001
body slots, 130,000 pairs, 63 solver colors, deterministic mode, and Coulomb
at tick 1 then Simplified. Standard receipts are at 1, 2, 60, 240 and 600.

The patch generalizes the same compute-only reference to native hardware
WebGPU and adds warm per-tick and four-tick group summaries. The separate
completion wait fences each group, without encoding any renderer or HUD.
This deliberately reports solver host cost and the post-submit wait
separately. It does not produce a native or browser render frame rate.

Build in source/:

```sh
cargo build --locked --release -p nexus_examples_3d --features box-browser-reference --bin box_browser_reference
target/release/box_browser_reference > /tmp/nexus-direct-box-perf.jsonl
cargo build --locked --release --target wasm32-unknown-unknown -p nexus_examples_3d --features box-browser-reference --bin box_browser_reference
```

For WASM, use the c94 probe packaging procedure and the matching
wasm-bindgen-cli 0.2.130. The exported run_reference and status_json
interface is unchanged. The resulting JSON has the benchmark object.

Warm means ticks 121–600. Only full groups of four enter group
percentiles. The exact checkpoints fence and read the existing direct
full-pose reference data. That qualification transfer and wait are
outside solver host and group encoding measurements. Bevy extracts small
GPU observations at those same ticks; the receipts separately account
for their different transfer sizes. There is no timer-query instrumentation
in the direct case.
