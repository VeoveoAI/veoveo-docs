# Native planar bodies and particles in Bevy 0.20.1

The initial 2D build simulated the dam and lattice, but Bevy could not
resolve its material shader's import of `bevy_sprite_render::mesh2d::constants`.
The dam's separate particle rendering pass made a colored image while the
rigid tank and obstacle were missing. The lattice had only rigid meshes, so
its single-color frame caused the finite probe to fail. Both examples
produced numerical physics observations before the render failure. The
gallery now returns Bevy's `AppExit` from `main` so a failed probe also
produces a failing native process exit status.

Bevy 0.20.1's shader cache supplies its `constants` module directly. Removing
the invalid path lets the material resolve `constants::MATERIAL_BIND_GROUP`
as Bevy's own 2D material does. The revised fragment and vertex shader draw
ordinary `Mesh2d` rectangles by indexing Nexus's GPU pose buffer via Bevy's
mesh tag. [Source fix](https://github.com/VeoveoAI/nexus/commit/9473b4fb2ef1754e596801ea28612d21ca6e90f7)

On December 2 local time, GPT-6 Luna ran both release examples on the owner's
Apple M3 Max through Bevy's wgpu Metal backend with `--probe-ticks 1,60
--fixed-per-frame 4 --screenshot <path>`. GPT-6.2 Astra reviewed each actual
saved frame. GPT-6.2 Sol implemented the shader repair. Both applications
reported a shared graphics/compute device, returned the requested two
observations, captured 2,400 × 1,560 pixels, and exited successfully.

| Scene | Physics at tick 60 | Presented output and cost |
|---|---|---|
| Dam break | 80,000 particles and five rigid boundaries. The 99th-percentile front moved from the 2.15–2.20 m bin at tick 1 to 6.90–6.95 m at tick 60. | Gray tank edges and floor obstacle are visible. The blue surge flows around the obstacle. Each physical observation used 6,448 bytes. The process finished in 6.050 s and produced a 400,045-byte PNG. [Run](2026-12-02-nexus-bevy-gallery-evidence/planar-shader/dam-break/summary.json) and [frame](2026-12-02-nexus-bevy-gallery-evidence/planar-shader/dam-break/capture.png) |
| Joint lattice | 4,096 rigid bodies and 8,064 active GPU impulse joints. Both orange top corners stayed pinned while the blue lattice sagged between them. | Each physical observation used 80 bytes for the two pins and two center poses plus health metadata. The process finished in 2.019 s and produced a 152,023-byte PNG. [Run](2026-12-02-nexus-bevy-gallery-evidence/planar-shader/joint-lattice/summary.json) and [frame](2026-12-02-nexus-bevy-gallery-evidence/planar-shader/joint-lattice/capture.png) |

The wall durations include window setup, pipeline creation, sampling and PNG
capture. The receipts distinguish that elapsed time from the fixed-step clock
and copy sizes. These two native snapshots cover the first 60 ticks.
