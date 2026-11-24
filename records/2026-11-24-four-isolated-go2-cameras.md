# Each Open Court recording shows its own pair of robots

GPT-6 Astra opened all four original camera MP4s at five seconds in the owner’s desktop Chrome. Each showed two Go2s, their orange and cyan pads, a center line and one court boundary. The neighboring pairs and lines visible in the [previous camera test](2026-11-24-four-go2-courts-and-cameras.md) were gone. The camera is wide and the robots occupy a small part of the picture.

GPT-6.1 Sol selected the current solver world through Newton’s native viewer before each camera sample. GPT-6 Luna verified 38 frozen source hashes and 48 component tests, then ran the same four paired worlds on the reference RTX 4090 under Thumb confinement. The job started at 01:43:57 UTC and ended at 01:45:56 UTC. The base image configuration digest was `4096fff3a27d1c013ef1ab53b48e23f202540eee1d01767d9a6a7bd2ef81fae4`. It ran the frozen visibility change over runtime Git `a3c12f49f2d3c0fcf605ca42bde3d49ce7b24bc4`. All 38 frozen source files subsequently matched [runtime commit 528ae81](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/528ae815ef6a8cf07059a2eb71f9623b582a601c). The Open Court scenario digest was `6c5b21014e844f860f4b92dc04b3bda73e41e65b738afa973f26925b74131b40`; both actors used Go2 controller `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`.

All 804 frame records reported exactly one selected world, 128 shapes from that world, zero foreign shapes and zero global shapes. Each world ran 2,000 steps of 5 ms. Its MP4 contains 201 H.264 frames at 1280 × 720 and 20 fps, including step 2,000. Each frame names both participants and carries its own physics and video time. Newton rendered through EGL, CUDA converted the pixels and NVENC encoded the video. The MP4 muxer handled compressed packets.

| Trial | Motion commanded (red / blue) | Measured horizontal travel (m) | MP4 bytes | MP4 SHA-256 | Camera and encoder API wall time |
| --- | --- | --- | ---: | --- | ---: |
| 0000 | Forward / stand | 0.273 / 0.005 | 1,577,055 | `26ff99368574e104b5e41a706bf1dbe6a116d257ce38b41ef605ab055eae886b` | 3.770 s |
| 0001 | Stand / forward | 0.005 / 0.277 | 1,577,568 | `bac91732c5726af44a81ef902f4b8b45373f76cdc4b1b049b93ed1ca9414ddd0` | 2.994 s |
| 0002 | Forward / forward | 0.294 / 0.282 | 1,566,874 | `beb17eaffbf72cc966201a0b0af3a6904b607b6f8191686daf7c41264f93ea0a` | 2.974 s |
| 0003 | Stand / stand | 0.005 / 0.005 | 1,156,728 | `1a89fdd72857e46d0ca7e7e3f544d8da333ea5ae145c1b7f1dc24297b98b1d31` | 2.985 s |

The sum of the camera and encoder API timings was 12.72 seconds for ten seconds of shared simulated time. The preceding unisolated capture measured 2.96 seconds across the four cameras. These are single-run timings. They include more than encoder work and do not establish an NVENC speed limit.

The 59,258-byte component report has SHA-256 `48521aa20b913f415ade534a8926a46c6c5fb428dcfc65f1b34664b724bcde04`. The reference box retains it with the original movies in `~/k3s-builds/robot-wars-20261123/paired-go2-fourcameras-native-visibility-20261124/component-one-20261124/job`. The workspace copy is `.tmp/robot-wars/four-isolated-go2-open-court-evidence`. Each trial has its own `live-camera.mp4`, `frames.jsonl` and `capture.json`. This component reports `hostedTask=false`. Scored paired matches, publication through Artifact, and playback of that batch in the hosted App need separate deployed evidence.
