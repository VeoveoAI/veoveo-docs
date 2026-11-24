# Four seeded pairs through the private worker in both USD arenas

Bioma’s pinned Open Court and Alex’s pinned Pillars each ran four worlds with two Go2s per world on the reference RTX 4090. This check exercised the ordinary worker entry point `python -m veoveo_runtime_sim` through its real stdin/stdout protocol in the Thumb GPU sandbox. The experiments verified independently commanded bodies, reproducible starts and recorded frames. A hosted match must additionally execute the project Rhai, score each trial in Axionomy and publish its own evidence to Veoveo.

GPT-6 Astra prepared the native message driver. GPT-6 Luna ran each project under the verified image for Git `263fcc8a2ebf00da6a0426f2309e0c0b9e73919f`. Its local image configuration SHA-256 was `0005c8af28a530cce22ddb789fd2808ee7c44791860566609d503449fcf17e31`. The Bioma and Alex inputs came from their respective Computers. [Caller verification, project revisions and checkpoint digest](2026-11-24-four-court-runtime-and-launch-inputs.md)

After the two runs passed, Luna published the image to the reference registry. Registry GET returned a 5,154-byte manifest. The SHA-256 of those bytes, the response digest header and the subsequent HEAD all agreed on `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`. Its configuration digest and source label matched the image exercised above. The scored Simulation candidate now pins this registry manifest in its Dockerfile. Hosted deployment and game execution require their own evidence.

| Project and arena | Worker invocation | Launch through exit and media checks | Advance along start heading | Drift along start heading while holding |
|---|---|---:|---:|---:|
| Bioma, Open Court | `f73be251-41ea-4aa9-90ff-42f392453e9f` | 119.247 s | 0.2652–0.3045 m | 0.0045–0.0047 m |
| Alex, Pillars | `00e2491c-0a8e-45cc-85de-ac3c3274ba9c` | 120.751 s | 0.2711–0.3023 m | 0.0045–0.0047 m |

Each invocation sent `initialize_pairs`, waited for `pairs_ready`, then submitted six `advance_pairs` messages in sequence. The replies reported steps 400, 800, 1,000, 1,400, 1,600 and 2,000. The worker received `shutdown` and exited normally. Across the four trials the driver asked red alone, blue alone, both, or neither to advance during the three-second movement interval. All 16 participant checks passed across the two arenas. Each trial retained 10.0 simulated seconds. These commands come from the protocol check, so they do not measure a team's game strategy.

Astra separately calculated heading from every measured start quaternion. Both immutable base USDs place red at (−3.5, 0) m facing 0° and blue at (3.5, 0) m facing 180°. The identical team overlay only changes pad colors. Seeds 17, 27183, 31415 and 16180 gave the same measured XY and heading for each corresponding participant in the two arenas. The maximum absolute difference between measured heading and the authored heading plus the seeded offset was below 0.0000002°. Each world identified its own two participants throughout the recording.

## Same-invocation GPU media

Each film contains 201 frames, including the initial frame and step 2,000. The frame maps and capture receipts bind all 1,608 frames to their trial and world. Each capture reported CUDA input to NVIDIA NVENC with zero raw-pixel host transfers and no CPU video processing.

| Arena | Trial | MP4 bytes | MP4 SHA-256 | Map bytes | Map SHA-256 |
|---|---|---:|---|---:|---|
| Open Court | trial-0000 | 1,578,770 | `bbbe5f9886551f438104dbe1f1dedb11056df592609e502610f2229cf3b67b61` | 445,777 | `26a7f08c8ff43507e56cb98df5fd03b2d9bb3f9ff1af1350a0f237d8e0fb8caf` |
| Open Court | trial-0001 | 1,617,936 | `b9cb92334b040261e52658483ed4225a06e32894b177a0a03b5470729569ffde` | 444,929 | `d9ac8b6734722b18ce559b51ffd0a3d3c475e112c67d550c8845853a3728ca97` |
| Open Court | trial-0002 | 1,541,730 | `1afd9ef853d27b71cc8a4ffeb5c2f85e726f96e71e0f5d81f2a668f8f9893cde` | 446,568 | `4b02c043f4cbf827c03386338a07f1520846b30b3aa172476ea7c33ff4cc6af7` |
| Open Court | trial-0003 | 1,167,772 | `9e8a5cd0256c42cc5ce13f06fd0e6fa34b36186ffb1b22e95f5bf5f9315ba15f` | 446,416 | `bbe73036f244ae6dce5a0454697e8018bd37f7dfa50c24f74439077762178a8d` |
| Pillars | trial-0000 | 1,729,209 | `724c8230245ba9d92c5a9cb44defdb74622b31c571ea7bc9111cf22cb6d93c86` | 446,189 | `4c114a3469dad677d4321ef04076f55c6ff84b78c75018ebb50387f940189e76` |
| Pillars | trial-0001 | 1,714,513 | `42496ff191d78f4219b1d67bd6263f157837b9c8b0b205e615575971a114df02` | 445,112 | `e484de2076100d0dfb196fa563ec448e390f04886be69437cac3a29a3cfc9350` |
| Pillars | trial-0002 | 1,691,611 | `8baac8ba30fb330533f91949aa9525b02ca21bd176daf414117f71e5fcff9581` | 446,469 | `45d0388a12f4ba11ceece57892e744ca7039a31fa5cb4672d2a4c272266490d4` |
| Pillars | trial-0003 | 1,227,619 | `622c959ac60386343e5b594a686e63df9b504f92e96b31d54457c072c18fa417` | 446,530 | `61d9d9a0bc7704e69f6c4e76686783e34ff9f734b92c26c3d46914daa0656220` |

Astra independently checked both protocol transcripts, the six measured end steps and each set of movement and capture results.

| Source | Qualification summary SHA-256 | Protocol transcript SHA-256 |
|---|---|---|
| Bioma | `ad05f16c75db9315df1711defec184b6ab883195f0fd78fda8eb431c6326e1e6` | `92534a0f25ca0f7783b25a916f8d7da3cf5c149aa018d1ecd16fdefbe313a1bd` |
| Alex | `a1fe4411837fc13d8c2a875e297820ea42d3ebcc4c65ce4d878803f396fb7bf4` | `bda9684caeaab265d735e35f248f3223ab342dc9b584c2813cea5d44a2d131fc` |

GPT-6 Luna also decoded every film on the RTX 4090 through H.264 CUVID/NVDEC. All eight yielded 201 CUDA frames at 1280 × 720, H.264 High, 20 fps, in 628–656 ms per file. Each MP4 lasts 10.05 s because the final sampled frame occupies one 0.05 s media interval. The simulated terminal time is 10.00 s. The decoder log SHA-256 is `2f7678fd98c67d5898f51b9c07c0a8f2d86205518277c99427d82497f22bcaf0`.
