# Four Lite3–Go2 recordings decoded on the reference GPU

The RTX 4090 decoded 1,924 frames from the four original cameras in the shared Lite3–Go2 batch. In Alex’s signed-in Chrome profile, the Hub run review identified both robots, their scores, the selected seed and the measured rounds. [Open this batch in Hub](https://veoveo.bioma.ai/apps/sim/runs?report=01a20e45-3d1c-7683-aa77-d5ec7ae85e8e) · [Original recordings, inputs and run histories](2026-11-24-lite3-and-go2-four-recorded-trials.md)

## Original recordings

GPT-6 Luna checked each MP4 against its digest in report `01a20e45-3d1c-7683-aa77-d5ec7ae85e8e` from invocation `01a20e41-d6d2-7872-adbc-dd395b6522c9`. Every H.264 stream was 1,280 × 720 and declared 481 frames. Sequential NVDEC decoding returned 481 CUDA frames per stream. GPT-6 Astra independently read the machine’s per-film result file and compared it with the published report identities.

| Trial | Seed | Movie bytes | SHA-256 prefix | Frames | Decode wall time |
| --- | ---: | ---: | --- | ---: | ---: |
| 0000 | 17 | 4,563,760 | `91c7eab658ca` | 481 | 813 ms |
| 0001 | 27183 | 4,461,606 | `67e6013f655e` | 481 | 828 ms |
| 0002 | 31415 | 4,491,711 | `b6fabf6096ed` | 481 | 829 ms |
| 0003 | 16180 | 4,531,338 | `796aaed8e1b0` | 481 | 819 ms |

The per-film measurements are in `~/k3s-builds/robot-wars-20261124/nvdec-lite3-go2-hosted/results.txt` on the reference host. A separate extraction selected frames by their original maps, combined the four A1–Go2 camera views on CUDA and used the installed torchvision CUDA JPEG encoder. Only compressed JPEG bytes were copied to the host. The first proposed encoder required Ninja, which was absent in the image. Random-index decoding also failed with a CUDA error. Sequential decoding reached the requested samples. The grid is a composite of the four original camera recordings. These measurements cover post-run inspection.

| Evidence image | Simulated time | Frame / physics step | JPEG bytes | SHA-256 |
| --- | ---: | --- | ---: | --- |
| A1–Go2, four cameras in trial order | 10.0 s | 200 / 2,000 per camera | 104,124 | `00441176e079fd00176fa6b719735468b9ea77877f65500ea65756bf6a190a0d` |
| Lite3–Go2, trial 0000 | 12.0 s | 240 / 2,400 | 71,244 | `f93700aa1e46a6d591ed7fd78deb5951eb37762b3f9d91379aea91a7a15f1dec` |
| Sideline, final sample for trial 0002 | 11.7 s | 234 / 2,340 | 59,326 | `a657d81e746435cc9f243b57ba179a228551b0e22745a75fed56e9dd3a59390a` |

## Signed-in Hub review

Astra opened the shared report in a new tab in the real desktop Chrome profile labeled Alex. The run heading was **Lite3 and Go2 in Open Court**. The page assigned Red to Deep Robotics Lite3 and Blue to Unitree Go2. For seed 17 it showed a 0–0 score, 12 rounds, 24.0 simulated seconds and 4,800 steps at 200 Hz. The page exposed both locomotion links, the composed USD, nine governing source files, measured rounds and the native history. The selected Recent runs row named Lite3 alone while the run heading named both participants.

Opening the Hub report with `view=trials` displayed the run overview. Pressing **Review all four trials** was observed, but the resulting grid and its playback controls were not verified in that interaction. The Chrome profile check used native window access while the extension provider was unavailable. The signed-in page check and the GPU media check establish separate outcomes.
