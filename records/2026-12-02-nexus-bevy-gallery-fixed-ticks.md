# Nexus gallery fixed ticks and first two consumers

On December 2, 2026, Dynamic insertion and Box pile (4k) compiled as separate
native and WebAssembly consumers of `bevy_nexus3d`. Both use Bevy 0.20.1
entities with a rigid body, a collider, an initial `Transform`, `Mesh3d` and a
material handle. Dynamic insertion authors successive batches in `FixedUpdate`.
Box pile uses a startup system to author a seeded scene. Their shared renderer
takes physical poses from the Nexus GPU buffer. This checkpoint covers compilation,
ECS behavior and slot bookkeeping. Physical parity and visible GPU motion require
separate runtime measurements.

## Source and scenarios

GPT-6.2 Sol implemented the public components and example systems. GPT-6.2 Astra
reviewed the fixed-clock and render integration. GPT-6 Luna ran the commands below
in an isolated checkout of `75a862940ed1c850d99a4e1a27eacc21b7790d62`, tree
`3184090a5dbba4c69b19d6f0062008eadc750cd4`. Bevy was pinned at `=0.20.1`.
The review used Bevy's release source and migration guide.
[Tagged physics example](https://github.com/bevyengine/bevy/blob/v0.20.1/examples/movement/physics_in_fixed_timestep.rs)
and [0.20 migration guide](https://bevy.org/learn/migration-guides/0-19-to-0-20/)

The ECS test runs three complete Bevy fixed iterations at 100 Hz before any
render. It checks the tick, duration and entity identities for deferred body
edits. A second test fills a two-packet queue and verifies that tick 3 is
rejected and the first two packets survive. The slot tests cover swap-removal
and hiding an entity whose previous mesh slot now belongs to another entity.
Four tests exercise the original reference's playback, reset and entity lifecycle.

## Measured checks

Every command used `--locked -p bevy_nexus3d --features gallery`. Timings are
elapsed command time. The linked JSON records the exact argument array, source
tree, UTC start, return code, log byte count and SHA-256.

| Command | Elapsed | Outcome |
|---|---:|---|
| `cargo check --all-targets` | 71.349 s | All native targets compiled. [Receipt](2026-12-02-nexus-bevy-gallery-fixed-ticks/native_all_targets.summary.json) |
| `cargo test --lib` | 27.639 s | Eight tests passed. The harness reported 0.01 s executing the tests. [Test output](2026-12-02-nexus-bevy-gallery-fixed-ticks/lib_tests.log) and [receipt](2026-12-02-nexus-bevy-gallery-fixed-ticks/lib_tests.summary.json) |
| `cargo check --examples --target wasm32-unknown-unknown` | 103.092 s | Both gallery examples compiled for WASM. [Receipt](2026-12-02-nexus-bevy-gallery-fixed-ticks/wasm_examples.summary.json) |
| `cargo clippy --all-targets --no-deps -- -D warnings` | 66.989 s | Exit 101. The shared example report took eight system parameters and used an older fixed-width pixel iteration pattern. [Diagnostics](2026-12-02-nexus-bevy-gallery-fixed-ticks/strict_clippy.log) and [receipt](2026-12-02-nexus-bevy-gallery-fixed-ticks/strict_clippy.summary.json) |

The follow-up at `3755244` groups the window, exit writer and previous error in a
Bevy `SystemParam`. Screenshot validation checks the pixel stride before reading
the image using `as_chunks::<4>()`. That change needs its own strict lint result.
