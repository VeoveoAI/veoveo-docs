# Go2 recorded inside the running simulator

[Play the native camera recording](https://veoveo.bioma.ai/view/artifact/01a209bf-b31e-7263-bb90-489667747fb5/go2-inspection-live-nvenc.mp4) · [Open the mission guide](https://veoveo.bioma.ai/view/artifact/01a209c0-7fea-79a2-a7fd-d1fd66eabe9d/go2-inspection.html)

A camera followed Go2 during a fresh run of the private Isaac Lab worker on
Bioma’s RTX 4090. Newton rendered the robot, the composed floor and three
visual-only station rings while the trained controller was stepping the world.
The qualification harness sent the A, B and dock goals directly to the worker.
The earlier hosted invocation exercised Rhai, Tasks and Artifact admission.
Its report provided the input identities and observations for comparison.
[Original hosted run](2026-11-22-go2-model-acceptance.md)

## Motion and media

| Stop | Leg steps | Simulated time from start | Horizontal error |
|---|---:|---:|---:|
| A | 1,296 | 6.48 s | 0.239 m |
| B | 1,508 | 14.02 s | 0.241 m |
| Dock | 1,976 | 23.90 s | 0.238 m |

For all three observations the reported position, orientation, linear velocity,
arrival distance, leg steps and 201-sample dwelling interval equalled the
retained measurements in the original report. The camera sampled physics
step 0 and every tenth step through 4,780, yielding 479 frames at 20 fps.
The 1280 × 720 H.264 High MP4 lasts 23.95 seconds because the last frame has
a 50 ms display interval.

## Device path and timing

1. The capture enabled Newton’s native visual-shape import at world construction.
   This loaded the meshes the headless mission normally omits. Native Newton
   ViewerGL rendered the current state through EGL with CUDA interoperation.
2. Newton retrieved the rendered framebuffer into a CUDA buffer through an
   OpenGL pixel buffer object. A Warp CUDA kernel converted RGB to limited-range
   BT.709 NV12 in device memory. PyNvVideoCodec 2.2.4 accepted device planes
   and supplied the frames to the RTX 4090’s H.264 NVENC engine on the
   producer’s CUDA stream.
3. The host wrote the compressed bitstream to an MP4 using FFmpeg stream
   copy. Raw frames stayed on the GPU. The recording path sampled four numeric
   diagnostic values on 24 frames. The worker’s normal pose observations and
   control orchestration ran as before.

The capture measured 16.614 seconds from entry to media finalization,
including world initialization, for 23.90 simulated seconds. Camera and encoder
API calls occupied 1.292 seconds of host wall time in aggregate.
The NVENC submission calls occupied 0.032 seconds.
GPU and codec work can overlap, so these API timings cannot be used as device
execution timings or as a baseline comparison. The encoder emitted 8,617,436
compressed bytes. The finalized MP4 measures 8,620,394 bytes, SHA-256
`fbc4f7a4cc26ab6be8e534a03a115cffd930ad6ba230f2d54fd20b9fb640516b`. A fresh download from the private Artifact matched the
file written on the GPU machine. The owner’s Chrome played and sought the
published recording.
An independent NVIDIA NVDEC pass decoded all 479 frames to CUDA memory at
1280 × 720 in 0.272 seconds. Raw pixels stayed on the GPU during this check.

## Reproduction and scope

The component harness and encoder are preserved under
`~/k3s-builds/go2-mission/go2-live-camera-20261123/` on the reference GPU
machine. They run the original worker’s navigation and controller. The
project and library contributed 24 verified files, the six worker Python
files matched the hosted release, and the controller was the original
4,566,197-byte model 6498 with SHA-256
`82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`.
The harness SHA-256 is `a152e444c7eb5a33f828409569571ee3f42071d04f45405b3021ff3986681b56` and the encoder
SHA-256 is `2b0804394c16977534a6b09e3d0115e6099a5c3f77a3c9ed2691c5bc4b0802d3`.
The executable `run_full_capture.sh` in that directory checks the pinned
inputs and writes each recording to a fresh output directory.

GPT-6.1 Sol wrote the capture harness and device encoder. GPT-6 Luna staged
and checked the pinned inputs and ran the simulation and hardware codec
checks. GPT-6 Astra verified the actual images, measured observations,
authorized Artifact bytes and signed-in browser playback. Initial probes
identified an out-of-closure checkpoint path, the missing robot visual meshes,
and the case-sensitive NVENC preset spelling. The final run used the admitted
checkpoint, loaded visual meshes and uppercase P4.
