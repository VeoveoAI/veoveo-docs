# Survey robot, existing controller and published simulation worker

The new worker for the two-team qualification is available by registry manifest `sha256:f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203`. GPT-6 Luna built and pushed the Linux amd64 runtime on the reference host from Git `a356e679f422e1f7bf8a821b3416572e66354976`. The build script recorded six seconds for the cached build, import checks and push. Its SHA-256 check covered all 42 source archive files. The registry response body and `Docker-Content-Digest` agreed, and its image configuration matched the local `sha256:fd8ec446d1a4647c0dd02bff5e28e446fea3e539008feb27cff53cdd948f2e16`. The reference host recorded Python 3.12.12, Isaac Lab 28.0.0 and Robot Lab 3.0.0. The source is available through the worker repository's `qualification/data-driven-sim-contracts` branch. [Worker source](https://github.com/VeoveoAI/veoveo-runtime-sim/tree/a356e679f422e1f7bf8a821b3416572e66354976) · [Native configuration checks](2026-11-25-package-selected-controller-cleanup.md)

## Alex’s survey robot

GPT-6.1 Sol used the A1 source and its notices to create `alex_survey_a1_description`. The URDF adds a fixed survey sensor above the trunk. Its visual and collision box measures 0.12 × 0.08 × 0.05 m, centred 0.06 m forward and 0.09 m above the trunk origin. The model declares a mass of 0.12 kg and principal moments of inertia of 0.000089, 0.000169 and 0.000208 kg·m². The twelve movable hip, thigh and calf joints retain their original names. An independent negative input changes one joint name from `FR_hip_joint` to `FR_hip_joint_missing`.

| URDF | Bytes | SHA-256 |
| --- | ---: | --- |
| Upstream A1 | 31,866 | `a189238b1e1282e7df9125d8406c5457f4365be7712f1fa8c05271f70b08cb60` |
| Alex Survey A1 | 32,700 | `1c8b25d6afcca2f863f53c6da0e702fe843e91334eb02a73847cc672633758c4` |
| Survey A1 with the missing joint | 32,708 | `5ed1383d97515ef1d1a6ca9635b9a832965ab35c50bc6d1e997cf2f1078a58df` |

## Independent A1 controller expectations

Both survey definitions select A1 checkpoint Artifact `01a20d45-6d5c-71e0-9728-69fc9d6bb080`, SHA-256 `32c0c0c7887ff544ea713435e0cf14365904e6372ca3f8f9fc258aa1409ab967`. Its original training report `01a20d45-7777-7f30-9b29-6152c4e98ef7` identifies producer image `sha256:090a847655f0d0ea05bd88931cfb653f1d1a08c842b1196f31f110fb88c6f9ad`. The reference host initially lacked the image under the cluster registry name. Luna recovered the original manifest through the installation's registry port-forward and ran a network-isolated configuration export from that image. The export constructed zero physics environments and advanced zero physics steps. [Original A1 checkpoint and report](2026-11-24-a1-standing-command-checkpoint.md)

The recovered environment class source is 962 bytes, SHA-256 `438bdda819ede11ca1233f85786e2ae22c12923a59108974bf1f330d80588edc`. The runner class source is 1,337 bytes, SHA-256 `11ce1d2ab0d70e3f28591026db2995239d946db6a4962284120b3ba052493dd3`. Both match the producer report. The export checked the six policy terms, 12 ordered action joints, 5 ms native physics period and four-step policy cadence. The 7,743-byte parameter projection has SHA-256 `f254489b2ec93c4beee5266bf6838fd9aded428282f944a6dc8f502eccbf4143`. The corresponding 4,455-byte Rhai companion has SHA-256 `8800dee773aa1062f9fd47de3bc92617465b085aa34de81a409b75227080b84a`.

The Warehouse comparison uses the separate original Go2 checkpoint and its 6,546-byte Rhai companion, SHA-256 `ea487de823a5dd8ed978c1be9d8f8fc07376e1a227bfe05159998b197a2ecba7`. Its interface came from the archived learner parameters. These measurements establish the candidate inputs and registry identity. The two ordinary deployed Tasks, native history and original films require separate execution evidence. [Warehouse source and original film](2026-11-25-simulation-baseline-source-and-go2-controller.md)
