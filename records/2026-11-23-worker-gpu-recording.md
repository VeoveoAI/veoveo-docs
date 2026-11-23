# Go2 worker video and the measured moment of arrival

The private worker at runtime revision [862076e](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/862076e1453f535f046bd96549f4ce064ebed3a7) recorded the actual robot while advancing the simulation. A separate hardware decoder read all 543 frames. The dock observation and frame 478 both refer to physics step 4,780, at 23.90 simulated seconds.

## Inputs and execution

GPT-6 Luna ran the immutable, unmodified Linux image under Thumb confinement on the reference RTX 4090. Local image configuration digest was `sha256:957c6453236fb084a42f8d3d47d152969870579342e0e45528f9e501b0744be0`. Invocation `af14336f-7dbd-4515-88eb-e7d1ec0da5bc` used Bioma inspection revision `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19`, library revision `b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`, and controller SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`.

The driver used the private protocol directly. It initialized one world, issued A, B and dock commands, then requested another trip to A to measure cancellation. The first three legs each produced a 201-step dwell. Initialization took 41.93 s, and the entire process exited successfully after 79.32 s of wall time. Newton/MuJoCo Warp ran physics at 200 Hz on CUDA.

| Observed event | Cumulative physics step | Simulation time | First retained frame at or after the event | Media time |
| --- | ---: | ---: | ---: | ---: |
| A arrived | 1,296 | 6.48 s | 130, step 1,300 | 6.50 s |
| B arrived | 2,804 | 14.02 s | 281, step 2,810 | 14.05 s |
| Dock arrived | 4,780 | 23.90 s | 478, step 4,780 | 23.90 s |
| Subsequent move cancelled | 5,415 | 27.075 s | 542, step 5,415 | 27.10 s |

The last frame was captured off the regular 10-tick cadence. The media presentation clock advances at 20 frames/s. The last column comes directly from each retained frame record.

## Byte and device evidence

Newton ViewerGL rendered through EGL. Warp converted the CUDA image to NV12. PyNvVideoCodec 2.2.4 submitted it to NVENC. The CPU wrote compressed packets and muxed them into MP4 with stream copy. The capture reported 1.44 s cumulative camera API wall time and 1.67 s cumulative camera-plus-encoder API wall time. These are host API timing measurements.

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| H.264 MP4, 1,280 × 720 | 7,584,023 | `edacd4d908baf4ad8ead45d4b2cbf51963de82876d36c987f3c457bfa9b2a72a` |
| Frame map | 294,266 | `ee6803b041eaf6062e88ba501bd94b657519800190d57f5cdaa4a13ec31c8b4d` |
| Capture metadata | 1,212 | `5caa3e9cf7c6ba9263d1137078e339a81b9742ed6a99b735e0f4673cd9ed3923` |
| Decoder receipt | 877 | `9762f64b85041450abc73a242176938040ad8d8b6004e3284d76c8e4474cad12` |

NVDEC returned 543 of 543 device-resident frames in 0.323 s. GPT-6 Astra independently verified the copied hashes and frame mapping. In the earlier read-only source-overlay probe, Chrome opened the 7,569,571-byte movie, sought to 23.90 s and displayed the robot standing on the floor. The inspection USD authors its waypoints as transforms without visible geometry. Its camera footage alone gives little indication of which station the robot reached.

GPT-6.1 Sol corrected an import-order regression exposed by this test. OpenUSD’s registry had been queried before the robot importer registered its joint schema. The initial process failed before any physics or video. Loading the digest-selected native binding before stage inspection restored the schema in the confined process and the immutable rerun. An earlier attempt had a separate scratch-directory permission error.

These are worker component invocations. They have no hosted Veoveo Task or Artifact IDs. The additional command after dock tests the worker’s cancellation measurement. Hosted cancellation, Artifact publication and synchronized playback in the App require their own evidence.
