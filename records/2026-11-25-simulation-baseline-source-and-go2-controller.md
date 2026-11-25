# Reference simulation source and Go2 controller inputs

At 01:10 UTC, the reference Factory reported Sim main healthy at applied and serving Lore revision `e2cb573aa071d44ab5abf9b1963f72626db635937606dde00ea439bf22656770`. GPT-6 Luna read the implicit main route independently from Rozgo’s and Alex’s Computers in 815 ms and 728 ms. Deployment `01a2008c-04a9-7c70-831f-e06e1eef9b35` reported a ready sandbox. The earlier publication log ties this Lore revision to service Git `160db1d` and its 105,589-byte deployment archive, SHA-256 `61ee788f24fa232410be811fc62ac7eb18bb24116ac7d2a78ff4deacc123f851`. That publication checked the changed paths. A full-tree comparison is a separate measurement. [Serving factory entry point](https://veoveo.bioma.ai/view/lore/c5115e2706a42636c7bf5461be4d9b20/@e2cb573aa071d44ab5abf9b1963f72626db635937606dde00ea439bf22656770/openshell/run)

GPT-6 Astra used the owner’s authenticated GitHub CLI to read the two private canonical repositories. Both returned HTTP 422 for the expected commits. The coordinator published the existing commits on a new `release/simulation-contract-baseline` branch in each origin. The two pushes took 2.38 s and 1.92 s. Authenticated reads then returned the following commit and tree objects in 0.47 s and 0.48 s.

| Source | Git commit | Git tree |
| --- | --- | --- |
| [Simulation service](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/160db1dab2b5597ac7e40a1d1c469ca4d4eaeb74) | `160db1dab2b5597ac7e40a1d1c469ca4d4eaeb74` | `3a9d028cc6309ad28fc78ce4308c538248d7d914` |
| [Private worker](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/ded1a1c1322ea5b6492b90bdcfc79f8f46451074) | `ded1a1c1322ea5b6492b90bdcfc79f8f46451074` | `83104439a70c1312c7e41f7172e6f003dbde48ae` |

The serving service tree’s Dockerfile names worker manifest `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. Its original build script used the worker checkout above with `--platform linux/amd64 --target runtime --build-arg PYTHON_VERSION=3.12.12 --build-arg REVISION=ded1a1c1322ea5b6492b90bdcfc79f8f46451074`. The factory builds the Rust service with its checked-in `Cargo.lock` and `openshell/run`. This identifies the source and build inputs. A fresh build and its resulting digest require their own run. [Worker build definition](https://github.com/VeoveoAI/veoveo-runtime-sim/blob/ded1a1c1322ea5b6492b90bdcfc79f8f46451074/Dockerfile) · [Service image pin](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/160db1dab2b5597ac7e40a1d1c469ca4d4eaeb74/openshell/image/Dockerfile)

## Original Go2 Warehouse comparison

The original filmed inspection completed A at physics step 1,296, B at 2,804 and dock at 4,780. Its report is `01a20f91-6f29-7bf2-9466-6fa8bb9653d4`, its project is `c73f861c4f9c928fb9d7a53eaa5d9f20@ec7619d6cc9c4111d07127fc8ba9ccdbddb1681929a785bf473c22e4adbeb641`, and its checkpoint Artifact is `01a2007c-8e98-7e70-8987-54a2e077efa4`. That historical invocation used worker manifest `sha256:8c3c523292d12d39484431180e4a2a8d9d408cdf27d9061c53823c412c70d5fc`. The original NVIDIA-encoded MP4 is 6,674,905 bytes, SHA-256 `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a`. [Original run, history, movie and measurements](2026-11-24-default-rhai-warehouse-camera.md)

On the reference machine GPT-6 Astra located the producer’s archived run directory, `2026-11-21_17-10-33_resume-from-model1499-seed17`, and recovered its two parameter files. The host’s ordinary LAN address timed out. The existing local SSH tunnel reached the directory. The first file-transfer pattern used unsupported brace expansion. A glob for the two YAML files succeeded. SHA-256 readback at the source took 1.61 s. The local hashes of both parameter files matched.

| File in original training run | Bytes | SHA-256 |
| --- | ---: | --- |
| `model_6498.pt` | 4,566,197 | `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` |
| `params/env.yaml` | 57,098 | `5068186ec3d55b55fe1df5aeba7484ecfa1ee075a92e7d27007a2adae6964af4` |
| `params/agent.yaml` | 1,409 | `25728835a6a1642ea1c1781cd948d15747e97f23f4ed12fdde7d4f5a4d0f4640` |

The environment parameters record a 5 ms physics period, decimation four, joint observations in FR, FL, RR, RL leg order and twelve joint-position actions. The action scale is 0.125 for hip joints and 0.25 for the other joints. The actor configuration names ELU, hidden dimensions 512, 256 and 128, and disabled observation normalization. These files provide controller expectations independent of the candidate worker. This evidence covers source access, producer inputs and an existing recorded run. The replacement worker and second team require fresh deployed Tasks. [Original training and Artifact verification](2026-11-22-go2-project-and-adapter.md)
