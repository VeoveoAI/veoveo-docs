# Eight completed Robot Wars trials in Open Court and Pillars

Rozgo ran Bioma’s Open Court scenario. Alex ran the team fork’s Pillars scenario under Alex’s own grants. Each Task hosted four simultaneous 24-second trials on the reference RTX 4090. Each court included two Go2 robots with independent commands and recorded its own camera. The native Axionomy histories contain 73 exchanges per trial. [Bioma’s first scoring event at 22 seconds](https://sim.apps.veoveo.bioma.ai/review/01a20be0-498b-74d1-96b0-dbac9afe2bcc?trial=trial-0002&point=run-0e84e9b7ed86dc6e00000000000000d6%3A64) · [Alex’s Pillars run](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0)

| Seed | Bioma Open Court, red–blue | Alex Pillars, red–blue | Open Court film bytes | Pillars film bytes |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 0–0 | 2–2 | 4,019,371 | 4,267,953 |
| 27183 | 0–0 | 0–0 | 3,975,862 | 4,319,659 |
| 31415 | 2–2 | 2–2 | 3,887,870 | 4,387,585 |
| 16180 | 2–2 | 2–2 | 3,984,991 | 4,273,500 |

GPT-6 Luna used each caller’s Computer, checked the serving revision and the earlier walking report, then called `sim__run`. The calls took 229.860 s for Open Court and 235.202 s for Pillars. Both selected the Go2 controller with SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` and their own qualifying locomotion report. The service revision was `3907cd9e041e537c572e20c002a524ef55ac1f7ba1f7d43f19c2149078254196`. The worker image digest was `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`. [Earlier pre-launch failure and controller verification repair](2026-11-24-first-hosted-paired-task-and-team-evidence.md)

| Input or output | Bioma Open Court | Alex Pillars |
| --- | --- | --- |
| Scenario in Lore | [Open Court](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@151d44f5f1e70b9a6f55d417d32a1949691bddbf12dc6c59d6d49126ff283e06/scenarios/tag-open-court.json) | [Pillars](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@ed643d002ce103a1044676a4804d82c32c462b91a437c491ec1e2615a90f6eaf/scenarios/tag-pillars.json) |
| Task and invocation | `01a20bdd-3d65-7dd1-9c60-e1858ba6e129` | `01a20be1-d0af-73f3-8afa-f42e6fb53834` |
| Report | `01a20be0-498b-74d1-96b0-dbac9afe2bcc` | `01a20be4-ec5a-7702-86b7-70457da423e0` |
| Verified report bytes | 288,117 | 288,084 |
| Report SHA-256 | `a87b633efe5a01f11eb2161f180cfba8fe5b786befbef8fd33f6b4e30f160054` | `4728bc512213a832532076521ea54f4a452018c0df0062dcd7ab21b2673545de` |

Each owner’s verifier read back the report, requested the native history of each trial, retrieved each film and frame map and checked the declared digests. All eight trials finished 12 rounds, 4,800 physics steps and 481 frames. The verifier compared the red and blue robot positions at every accepted round boundary with the corresponding camera record. All 192 positions agreed within 0.00001 m. The recordings declare CUDA device input to NVENC, zero raw pixel host transfers and no CPU video processing. Each run had no missing outputs.

GPT-6 Astra independently joined Bioma’s observation rates to all four native histories. Counting successful tags by team recovered the four reported scores. On seed 31415, Red’s first accepted tag is native point `run-0e84e9b7ed86dc6e00000000000000d6:64`, at physics step 4,400. Before sharing, Alex’s own walking report was readable while the Bioma match report could neither be inspected nor downloaded. After Bioma granted access to the report, snapshot, four films and four frame maps, Alex downloaded all ten members and verified their byte lengths and SHA-256 digests. Together they measured 21,534,373 bytes. Alex independently recovered all four scores from the native histories.

The two runs change both arena and strategy. A same-arena fork comparison is necessary to isolate the source variation. The authenticated tool and byte checks do not establish Chrome playback of these new match reports or acceptance of the four-camera viewer.
