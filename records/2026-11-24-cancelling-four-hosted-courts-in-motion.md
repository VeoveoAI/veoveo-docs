# Four hosted courts stopped in motion and retained the final observed frame

Lite3 and Go2 completed three rounds in every Open Court trial. The fourth interval stopped at physics step 1,351. All four courts recorded a cancelled result, 0–0, after 6.755 simulated seconds. Their last recorded frame maps to 6.800 media seconds. Rozgo played all four cameras to their endpoints in desktop Chrome. [Review the four interrupted trials](https://sim.apps.veoveo.bioma.ai/review/01a20f26-a513-7ca3-a05f-5787fd53b9e8?view=trials&trial=trial-0000) · [Open seed 17 at its last physical observation](https://sim.apps.veoveo.bioma.ai/review/01a20f26-a513-7ca3-a05f-5787fd53b9e8?trial=trial-0000&point=run-1f78c5f388a50a650000000000000048%3A23)

## Native Task and recorded physics

GPT-6.1 Sol prepared the scratch observer. GPT-6 Luna ran nine Linux Rust checks before using the owner's native SDK grant. The owner dispatched one fresh invocation at 19:58:12 UTC and the canonical Task handle was recorded at 19:58:56. At 20:01:35 the Factory log identified this same invocation dispatching sequence three across four trials, with 800 steps already accepted. At 20:01:38 the runner requested cancellation on the original handle. The terminal report became observable at 20:02:03. The measured cancellation-to-retention time was 24.961 wall seconds. This includes shutdown and publication. The measured physical endpoint comes independently from the worker.

Each world accepted the intervals 0–400, 400–800 and 800–1,200, followed by the interrupted interval 1,200–1,351. The worker acknowledged cancellation with `measured_reply`, exited successfully after its input closed and listed zero incomplete outputs. It did not report a separate descendant-process check. The frozen inputs and participants matched the previously completed Lite3–Go2 result. That report is the explicit parent.

| Identity | Value |
|---|---|
| Task and invocation | `01a20f23-d3ac-7b00-bd65-a60b58f1f8fb` |
| Report | `01a20f26-a513-7ca3-a05f-5787fd53b9e8`, 224,607 bytes, SHA-256 `f17bfb94a1f32d3cc6b91925c878d770a2341cba84a5ad743897ccca1b0d4346` |
| Parent | `01a20e45-3d1c-7683-aa77-d5ec7ae85e8e`, SHA-256 `b7f68e09bf900d2a9a6a5b3b07d1a22ced36fe9eb0da64d3c7c1b6ccd764b934` |
| Snapshot | `01a20f26-61c3-75c0-9c80-99b2ede98c50`, 561,152 bytes, SHA-256 `e30be202a0db29b3c1a2d9d9595a643b0ed2999890b21738d760220489687397` |
| Bioma project / shared library | `ad61971fcf836a29df4906a0dd9c0e7afd8b58a8defb89814dcd8c7b1013bdfe` / `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b` |
| Serving simulation / worker | `d8bfa3ef1f8fbd14c61df3af1aa4d73cc3634d4c34b669e5372d23f4f44f2a5c` / `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531` |

## Byte, history and camera verification

GPT-6 Astra re-read the report through the owner's SDK, obtained each of the four native histories and fetched all ten report, snapshot, movie and frame-map artifacts. The 6,492,987 actual bytes matched their expected lengths and SHA-256 digests. An initial readback used a Computer-only CLI location on the host. The host's installed SDK and owner profile recovered the retained data without another launch.

The original verification functions checked every frame's trial identity and permitted world, both chassis and controller identities, all 32 recorded participant poses at the interval boundaries, and the correspondence between sixteen accepted physical observations and their native exchanges. Each history contained 24 committed exchanges. Each map had 137 frames. The largest displacement column is the maximum horizontal endpoint displacement of either participant during one measured interval of that trial.

| Trial / seed | Largest displacement | Film bytes | Film SHA-256 | GPU decode wall time |
|---|---:|---:|---|---:|
| trial-0000 / 17 | 0.799 m | 1,029,732 | `a2936847ee5145b7010b6fef1b5265a36756001d8b1c62998abb6d7267f9fa39` | 635 ms |
| trial-0001 / 27183 | 0.813 m | 975,050 | `41163193fe771c535e234a91995c3b09b44755c1fc14fc429ebb8f1422871352` | 618 ms |
| trial-0002 / 31415 | 0.797 m | 1,160,526 | `afaa71ffcc72b93625877f73f708a1cb1a7a04184256bc71e6630181b942019c` | 609 ms |
| trial-0003 / 16180 | 0.776 m | 1,116,814 | `856eddd33d42d4f17476ecdd4f3ac2447bc6597c1d3a31968f42c1b31a79d45e` | 619 ms |

Astra counted 137 H.264 packets in each original without decoding pixels. On the RTX 4090, Luna independently decoded all **548 frames** with NVIDIA CUVID, CUDA output and a null output sink. All four streams were 1,280 × 720. The capture manifests identify live Newton ViewerGL, headless EGL, CUDA geometry interop and device-memory input to NVENC, with CPU video processing disabled. GPU decode logs are in `~/k3s-builds/robot-wars-20261124/nvdec-sustained-cancel-d8bfa3ef/` on the reference host. Original authorized byte receipts and map files are in `~/k3s-builds/robot-wars-20261124/hosted-paired-sustained-cancel/readback-sustained-d8bfa3ef-owner-final/`.

Astra verified Rozgo’s Computer identity and chose **Play available recordings**. All four players started at 0 and ended at 6.8 media seconds. Opening the first trial's last physical observation showed Blue’s recorded response at semantic step 23, physics step 1,351 and 6.755 simulated seconds. Its account's measured-step balance changed from 1,200 to 1,351. The subsequent cancellation exchange is semantic step 24. In Alex’s Computer the shared parent opened; the new child report and history returned the native unavailable-or-unreadable response and the direct Artifact download request failed. No new grants were applied. The earlier pre-physics failure is a separate invocation with its own retained report. [Earlier failure](2026-11-24-first-active-cancellation-attempt-failed-before-physics.md) · [Original completed match](2026-11-24-lite3-and-go2-four-recorded-trials.md)
