# Upstream Nexus measurements for the Bevy gallery

The reference executable runs Dimforge's authored physics scenes at revision
`c94e14bd1a8a20408a1fb159364b57a5347c0198`. A patch to the six example
entry points and stress-scene adapters adds bounded-in-frequency measurements.
It reads physical poses or particle positions after the specified simulation
step. Those reference observations can copy entire GPU arrays. The Bevy
adapter uses independently implemented, selective GPU copies for its receipts.
[Instrumentation manifest](2026-12-02-nexus-bevy-gallery-evidence/upstream-match/manifest.json)

GPT-6.2 Sol prepared the patch and checked that 234 core solver, shader,
viewer and workspace files matched the upstream revision byte for byte.
GPT-6 Luna built the original 2D and 3D viewers in a separate checkout using
the frozen dependency lock. The locked release build took 98.377 seconds.
`all_examples2` is 31,285,936 bytes, SHA-256
`43c6efd8ef02c0c2a2b68fd1fdb98fe612abdc4efaff172454a5af4877de85de`.
`all_examples3` is 41,446,768 bytes, SHA-256
`ed71c06ae46c2388b73e311c596bcc9b2eea8aee1260a5d1b146e330457c750a`.
[Build receipt](2026-12-02-nexus-bevy-gallery-evidence/upstream-match/summary.json)
and [verified input hashes](2026-12-02-nexus-bevy-gallery-evidence/upstream-match/core-source.sha256)

## Reproduction

From a clean checkout of that upstream revision, apply
`tracked-instrumentation.patch` from the manifest's directory.
Copy `upstream_probe_2d.rs` to `crates/examples2d/upstream_probe.rs` and
`upstream_probe_3d.rs` to `crates/examples3d/upstream_probe.rs`. Copy
the frozen `Cargo.lock` to the repository root, then run the following.

```sh
cargo build --locked --release -p nexus_examples_2d -p nexus_examples_3d --bins
target/release/all_examples3 --example boxPile4K --run --headless --snapshot 602 /tmp/pile.png
```

Use the viewer frame two greater than the desired final physics tick. The
first frame initializes the viewer and the second presents the initial
synchronized state. Check `NEXUS_MATCH` JSON in the combined output for
every required physics tick, and verify the PNG. An exit status alone does
not distinguish an accepted scene selector from a selector that the viewer
prints help for.

| CLI selector | Dimension | Measured ticks | Selected quantity |
|---|---|---|---|
| `dynamicInsertion` | 3D | 1, 2, 3, 999, 1000 | First four physically inserted handles and the live body count |
| `boxPile4K` | 3D | 1, 60, 240, 600 | All 4,001 body-origin extrema and authored IDs 211, 1411, 2611, 3811 |
| `jointsMultibody` | 3D | 1, 60, 120, 300 | Actuated slider travel/perpendicular error, spherical child orientation and anchor separation, and finalized topology |
| `damBreak` | 2D | 1, 60, 120, 240, 300, 600 | Particle count, exact 99th percentile of x, and extreme positions |
| `sandEmitter` | 3D | 1, 11, 21, 1381, 1391 | Particle count and positions at slots zero and last |
| `jointLattice64X644K` | 2D | 1, 60, 120 | Two pinned corners, center pair's two transformed weld anchors, total rigid and GPU impulse-joint counts |

The spherical fixture in upstream sets LinX and LinY bounds. To measure an
actual angular stop, use the separate revolute supplement over the frozen
bundle in a fresh checkout. It records the same source scene's two limited
platforms with authored angular limits of ±0.2 rad. Both angles are the
signed twist of the child relative to its parent about local Z. The
supplement reuses the joint probe's existing GPU copy. [Additional patch
and hashes](2026-12-02-nexus-bevy-gallery-evidence/upstream-match/revolute/manifest.json)

An earlier frozen reference failed to compile because the joint hook omitted
two body handles required by its reader. It produced no physics measurements.
[Earlier build result](2026-12-02-nexus-bevy-gallery-evidence/upstream-v2/build-summary.json)
