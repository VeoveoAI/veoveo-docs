# Go2W moved less at rest using the controller author’s settings

Two runs of the same Go2W controller in Open Court measured the effect of changing the front-thigh reference from 0.80 to 0.50 rad and leg stiffness from 25 to 20. These values come from the author’s pinned inference configuration. Changing them together reduced horizontal travel during the last three seconds of standing from 0.28836 m to 0.12320 m. The latter is still above the 0.12 m reference used in the paired-world hold test. The two recordings are private to Rozgo’s account. [Watch the registered settings](https://veoveo.bioma.ai/view/artifact/01a20ce0-124d-7fb0-8f80-119f349fa15f/Go2W-stand-walk-stop-registered-defaults.mp4) · [Watch the author’s settings](https://veoveo.bioma.ai/view/artifact/01a20ce0-2371-7593-b080-2289b168f1b1/Go2W-stand-walk-stop-policy-author-settings.mp4) · [Upstream settings](https://github.com/fan-ziqi/rl_sar/blob/376d42c9b128f963ab08579762d5a216a976ce39/policy/go2w/robot_lab/config.yaml)

| Measured on the solo robot | Registered settings | Author’s settings |
|---|---:|---:|
| Stand, horizontal displacement from 2 to 5 s | 0.28836 m | 0.12320 m |
| Forward, displacement along the starting heading from 5 to 8 s | 1.35299 m | 1.22285 m |
| Stop, horizontal displacement from 10 to 13 s | 0.28948 m | 0.13161 m |
| Consecutive slow, upright ticks at end of stand | 968 | 968 |
| Consecutive slow, upright ticks at end of stop | 955 | 972 |
| Worker wall time | 74.238 s | 74.100 s |

GPT-6 Luna ran both native Isaac Lab workers on the reference RTX 4090. Both used project `fe56854e227c8a2d4c0f3c98d24cda59@ee62260df1bf2d09a518a9170064fad4023116b0cbaa5b3ed54b708eefe8d683`, seed 17, the same 16-joint model, actor `e7cdb8f0db9da2147ef42eeb7284d2933edf1fdf0770b390ec751c25e832cc5a` and world configuration `5a9e3fb428fccc304f3ed0792023d75caf195fe6c93c4a0b347185d5269ca58b`. The 40-file participant-configuration candidate was mounted on the sealed reference image `sha256:28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`. Both ran 2,600 physics steps at 5 ms with policy decimation four, leg damping 0.5, identical action scales and commands. The initial scratch probe failed on a file permission. The next pair stopped after one tick when a cloned world’s translation was used for a solo spawn. The measured pair used the same solo origin `[0, 0, 0.45]` in both arms.

GPT-6 Astra independently hashed both reports and frame maps and checked the 261 consecutive samples of each recording. Every tenth physics tick had one frame, from zero through tick 2,600. The robot positions in the frame maps matched the worker observations at all three command boundaries. The distance measures above use the displacement between recorded endpoints. Both capture manifests report Newton ViewerGL, headless EGL, CUDA color conversion and CUDA input to NVENC, with zero raw pixel transfers to the host. CPU work handled compressed packets and MP4 muxing. These were solo component runs with a prescribed stand, walk and stop. They establish the combined effect of the two settings at one seed. Turning, an Axionomy mission verdict and mixed-world eligibility require separate runs. Bioma’s newly trained controller has its own evaluation. [Existing paired-world result](2026-11-24-go2w-mixed-gpu-and-zero-command-drift.md) · [Bioma’s trained controller](2026-11-24-go2w-native-controller-open-court.md)

| Retained evidence | Registered settings | Author’s settings |
|---|---|---|
| Original report SHA-256 | `2ff18e7ea4b65d010ea8dfda05013f6b10798d6f68fdb8ee0d573a07ad78fd28` | `da0b188a876b4649c9e4567e9b6f6964719d4989a7b63c7e86f028048bfd09c2` |
| Frame-map bytes and SHA-256 | 142,513 · `1494e986f2024e5d3a8e360326a6ba3f9bb969a9e53a41a64b224bcddc40cf6f` | 142,546 · `8368b90b88e72465a35595b23b694dbf1d65979e7cf43fee0371fb843ee44c79` |
| Original MP4 bytes and SHA-256 | 3,730,742 · `f5f63c9609f7e0ea295b4473b5fc16935c15d155600d0f83abd27fea20048507` | 3,603,358 · `a0b332d06314347b41ecbb5c5bf43115dab6a60b59dd7b0eafcf8b8bcfba4dc7` |

The original run directories are `native.RZf6dp` and `policy.Lq6xiD` under `~/k3s-builds/robot-wars-20261123/go2w-inference-convention-ab/` on the GPU host. After the owner’s principal and Computer were verified, each original MP4 went through native Artifact create-upload, PUT, complete-upload, create-download and GET. The two downloads took 1.286 s and 1.208 s and matched the original sizes and digests. Artifact metadata identifies them as locomotion component recordings. The signed-in links above open those retained bytes.
