# Hardware decoding of eight original hosted court recordings

The reference RTX 4090 decoded all eight H.264 recordings from two hosted Tasks into CUDA memory. The sideline batch contained three early endings and one complete trial. All four A1–Go2 trials completed. [Open the sideline courts](https://sim.apps.veoveo.bioma.ai/review/01a20df4-67e4-79d3-8d8b-8c838e51e7f4?view=trials&trial=trial-0002) · [Open A1 and Go2](https://sim.apps.veoveo.bioma.ai/review/01a20dd4-5500-7203-aac8-5913dd8c418e?view=trials&trial=trial-0000)

GPT-6 Luna used the compressed movie and report bytes retained by Artifact, then checked each movie’s SHA-256 against the corresponding report. The qualification container ran ffprobe against the container header and FFmpeg with `-hwaccel cuda -hwaccel_output_format cuda -c:v h264_cuvid`. Output used `wrapped_avframe` with the null muxer. The eight original files decoded sequentially at 1280 × 720. Each decoded count matched the MP4 header and the independently verified capture count. GPT-6 Astra cross-checked all eight results against the earlier caller-bound downloads and frame maps. [Sideline capture record](2026-11-24-hosted-sideline-trial-endings.md) · [A1 and Go2 capture record](2026-11-24-first-hosted-a1-and-go2-match.md)

| Batch | Trial | Bytes | Decoded frames | Elapsed ms | Compressed movie SHA-256 |
|---|---|---:|---:|---:|---|
| sideline | trial-0000 | 2,871,028 | 415 | 766 | `94310ac269c74a60cfb5f12f4bebc5c0edecf180ac2b3f281c8a19bbb3e177fb` |
| sideline | trial-0001 | 1,969,304 | 289 | 715 | `0c964a382f8587395a8077e4cc4883bee0cb21641c8b89cc14372b66b9dd301d` |
| sideline | trial-0002 | 1,505,356 | 235 | 652 | `eee4bb22510da1fd71c2611a22440d55d05cb5c7ea79e7559d2a6d564d5ba525` |
| sideline | trial-0003 | 3,308,602 | 481 | 752 | `7d12cfb59067c16e2cd4e396decd8c7483ed69cbcf6e0b6a4b50544ef447b7b5` |
| a1-go2 | trial-0000 | 3,586,099 | 481 | 764 | `04695bf8ab39460416f7df83ad60da05a031094dd36203126686afd6636076ad` |
| a1-go2 | trial-0001 | 3,584,555 | 481 | 752 | `1c89569daadcb6b419550697a0e893a304722d86a66b2dd68fcfadf3461cd599` |
| a1-go2 | trial-0002 | 3,551,964 | 481 | 753 | `a5bb3b7eb3a585c38bd7322528f1fd8f07afc65efb0b0756b766157e15c96e83` |
| a1-go2 | trial-0003 | 3,522,967 | 481 | 759 | `46ca1f3db8e582344b71e75a8fd6c6cf5ab2fcd4d41cbe399c360bf00e92f603` |

The GPU decoded 3,344 frames in total. The first setup could not open the private staging directories inside the verifier container. Luna copied the authorized compressed inputs into scratch mounted read-only and repeated the decode. GPU-host log and per-file readouts are under `~/k3s-builds/robot-wars-20261124/nvdec-hosted-movies-v3.log` and `nvdec-hosted-movies-v3/`. The timings include container startup and decode. They do not measure Chrome playback latency or display quality.
