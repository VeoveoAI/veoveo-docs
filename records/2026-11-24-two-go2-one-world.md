# Two independently controlled Go2s in Open Court

Two Unitree Go2 articulations shared one Newton/MuJoCo Warp world on the RTX 4090. One received a forward velocity command while the other received a stand command. Red advanced 0.278 m horizontally and Blue moved 0.0047 m over the measured motion block. Both robots were visible in the same spectator recording. This was a confined runtime component check using the shared court. Multiplayer scoring, the four-world batch and a hosted Veoveo match remain separate qualification steps.

GPT-6.1 Sol implemented the two-participant runtime. GPT-6 Luna checked the frozen source, verified the source-mounted court and both controller bindings and ran the paired worker under Thumb GPU confinement. GPT-6 Astra copied the MP4 and component report from the reference box, verified the movie digest, opened it in the owner's real Chrome and observed both robots during playback. The camera holds a wide view of the court. The robots use the same model appearance and their pads distinguish their starting positions.

The project scenario SHA-256 was `6c5b21014e844f860f4b92dc04b3bda73e41e65b738afa973f26925b74131b40`. Both participants used the Go2 URDF at `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3` and checkpoint `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. Each had a 45-value policy observation and 12 joint actions. The native integration checked shared GPU storage for the per-robot Torch views. The 10 s trial advanced world 0 from step 0 to 2,000 and identified both participants as members of `trial-0000`. [Project scenario and source variation](2026-11-24-tag-branch-inputs.md)

Two earlier attempts stopped before stepping physics. The runtime initially required a raw tensor for a native articulation field whose API returns a ProxyArray. Using its documented Torch view passed the GPU device, shape and storage checks. Native observation setup then required the scene to expose its keys for entity selection. The corrected per-participant scene exposed its own robot through the standard mapping interface.

| Recording measurement | Value |
| --- | --- |
| Renderer and encoder | Newton ViewerGL headless EGL with CUDA geometry interop, Warp CUDA conversion to NV12, NVIDIA NVENC through PyNvVideoCodec 2.2.4 |
| Output | 1280 × 720 H.264 at 20 fps, 201 frames and packets, including the initial and final observations |
| Duration | 10.00 s of physics, 10.05 s of MP4 including the final frame |
| Measured timing | 45.006 s capture wall time, 1.298 s in camera and encoding API calls, 0.0185 s in NVENC calls |
| MP4 | 1,566,671 bytes, SHA-256 `f1c14c44b600a1ef85e52b4831b1769c90b7e019e7a4b9ce1821279dc09c9ff6` |
| Frame map | 269,880 bytes, 201 lines, SHA-256 `a8484d3f622b7a5efba57658e6c2a840edcfade81fbb5914fc8a788d7a7651d7` |
| Capture metadata | SHA-256 `f68557e98317cbd1e384207f9dc6fcc2a93ea579d6d0bdc3aaa6cf5e7a77f772` |

Raw pixels stayed on the GPU. The host wrote compressed packets and muxed the MP4. On the reference box the report is at `~/k3s-builds/robot-wars-20261123/paired-go2-mapping-20261124/component-one-20261124/job/paired-component-report.json`. The sibling `recording/` directory contains `live-camera.mp4`, `frames.jsonl` and `capture.json`. The local workspace copy is `.tmp/robot-wars/paired-go2-open-court-evidence/two-go2-open-court.mp4`.

The component report is 15,541 bytes, SHA-256 `a16dacd82b61b07abdc9f9b76b34fd9937c29d161716ebd87755cf6fa530fa33`.
