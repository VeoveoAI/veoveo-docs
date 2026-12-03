# Bevy applications outside the Nexus workspace

Two independent Cargo projects built and ran from the Git dependency at
`9473b4fb2ef1754e596801ea28612d21ca6e90f7` with Bevy pinned to
`=0.20.1` and default Bevy plugins. Each project generated its own
lockfile from its manifest, resolved `khal 0.4.1` and `vortx 0.5.0`
from crates.io, and built a locked release. The 3D project enabled the
adapter's `mesh` feature. The 2D project used the planar crate. The
[2D instructions](https://github.com/VeoveoAI/nexus/blob/bevy-0.20.1/crates/bevy_nexus2d/README.md)
and [3D instructions](https://github.com/VeoveoAI/nexus/blob/bevy-0.20.1/crates/bevy_nexus3d/README.md)
include the Git dependency and shader toolchain setup.

GPT-6.2 Sol prepared the external apps and their assertions. GPT-6 Luna
built and ran them on the owner's native GPU. GPT-6.2 Astra checked the
resolved sources and actual reports. The cold 2D release build took
363.094 s. The 3D build reused common dependencies and took 56.438 s.
The source, lockfiles, build commands and hashes are preserved.
[Consumer inputs](2026-12-02-nexus-bevy-gallery-evidence/consumers/sources.json)
· [build receipts](2026-12-02-nexus-bevy-gallery-evidence/consumers/build-receipts.json)

Both apps authored one body at y=3, requested its pose at tick 30, opened
a native Bevy window and exited after reading y=1.7635317 m on the same
device as the renderer. The 2D app mapped 32 bytes and completed in
5.189 s. The 3D app mapped 60 bytes and completed in 3.768 s. The initial
offline parser expected three translation coordinates in the 2D receipt.
The dimensional parser correction was applied to the original report.
[2D evidence](2026-12-02-nexus-bevy-gallery-evidence/consumers/runtime/2d.json)
· [3D evidence](2026-12-02-nexus-bevy-gallery-evidence/consumers/runtime/3d.json)
· [corrected analysis](2026-12-02-nexus-bevy-gallery-evidence/consumers/runtime/analysis-corrected.json)

## Removal, insertion and physical identity

A separate out-of-tree 3D app authored three falling bodies. Tick 4 returned
the three live poses. In the next group of fixed updates (ticks 5 to 8),
the app despawned the middle Bevy entity at tick 6 and spawned a replacement
at tick 7. Both deferred commands ran in render frame 6 while the most
recently submitted GPU physics tick was still 4. A single physical body
moved slots.

At tick 24 the application found the original left and right entities at
y=3.7070255 and 5.207025 m, below their tick 4 heights of 4.476837 and
5.976837 m. The replacement had reached y=7.0524187 m according to its
own time in the simulation. The GPU observation returned the retired
entity as missing. The final counts were three active bodies, four total
additions, one removal and one moved slot. Each of the two named observations
mapped 124 bytes. Total mapped physics data including health sampling was
276 bytes. This run exercised GPU slot reuse. Bevy assigned a different
entity index to the replacement.

The first harness build failed on an incorrectly formatted diagnostic
line. The correction named its formatting arguments and supplied the
measured frame tick array. Its assertions remained identical. The rebuilt
executable obtained all receipts and exited successfully in 2.323 s.
[Source](2026-12-02-nexus-bevy-gallery-evidence/consumers/lifecycle-3d/src/main.rs)
· [actual run](2026-12-02-nexus-bevy-gallery-evidence/consumers/lifecycle-runtime/run.json)
