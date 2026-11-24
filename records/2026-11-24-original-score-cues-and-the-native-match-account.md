# Original match films and the exchange that scored a point

The reference RTX 4090 decoded all 1,924 H.264 frames from the [four original Open Court recordings](2026-11-24-six-scored-rounds-on-the-serving-gpu-worker.md). The score state in each frame map agreed with colored indicators in the actual encoded pixels at the first scoring boundary. Both the camera and the native exchange can be inspected at the [22-second observation for Blue](https://sim.apps.veoveo.bioma.ai/review/01a20eda-ecd1-7a40-9a64-e95e5c0e8094?trial=trial-0002&point=run-c4429c245aa2868900000000000000d6%3A65).

GPT-6 Luna read the four Artifact movies and matching maps from the original owner invocation, verified all eight hashes, and checked native world and trial identity on each of 481 map rows per trial. Header inspection reported H.264, 1,280 × 720, 20 fps and 24.05 s for each container. Frame 0 represents the initial state and frame 480 the final state at 24.0 simulated seconds. PyNvVideoCodec used NVDEC with CUDA device output. PyTorch counted red and blue mask pixels on device and returned scalar counts. The measurement kept raw pixel buffers on the GPU.

| Trial | NVDEC frames | Timed decode (s) | Frame 440 red / blue pixels | Frame 480 red / blue pixels | Final game score |
|---|---:|---:|---:|---:|---|
| 0000 | 481 | 0.353 | 168 / 157 | 167 / 159 | 2–2 |
| 0001 | 481 | 0.241 | 0 / 0 | 0 / 0 | 0–0 |
| 0002 | 481 | 0.234 | 144 / 157 | 144 / 164 | 2–2 |
| 0003 | 481 | 0.232 | 166 / 160 | 164 / 171 | 2–2 |

At frames 439, 461 and 479 all four courts had zero pixels meeting either mask. At frames 440 and 441 the three scoring courts had both indicators. At frame 460 their indicators were still visible. The scoreless court had zero mask pixels throughout the sampled windows. These scalar comparisons measure this renderer's visual indicators at selected frames. Project scores come from the accepted native exchanges. The complete GPU diagnostic is 22,971 bytes, SHA-256 `5e883bba88005bed272a1fc97bfadaedca7edff3741dc2eb7fb4bb93db093492`, at `~/k3s-builds/robot-wars-20261124/stock-go2-court-01a20eda/nvdec-score-cues/nvdec-result.json` on the reference host. The initial diagnostic wrapper read a wrong key, then the decoder's confined user could not traverse its scratch input directory. The corrected diagnostic consumed the same eight original members. It started no physics.

GPT-6 Astra verified the GPU output identities against the original Task and opened the scored trial in the owner's Chrome profile. In **Native history tree**, selecting step 65 showed the accepted Blue observation at physics step 4,400. Under **Account changes**, the six recorded changes to the match account were Blue score 0 → 1, finish-round 0 → 1, Blue measured steps 4,000 → 4,400, Blue tag observed 0 → 1, Blue observation 1 → 0 and Blue pending tag 1 → 0. The team screenshot guide shows both the [simultaneous score and miss](2026-11-24-comparing-a-scored-round-with-its-scoreless-sibling.md) and this exchange in the history inspector.
