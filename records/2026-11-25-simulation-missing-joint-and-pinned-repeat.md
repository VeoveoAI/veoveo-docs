# Named missing joint before physics and pinned survey repeat

Alex’s ordinary missing-joint Task reached the deployed worker. Its diagnostic named `FR_hip_joint` and reported zero physics steps. The retained report independently records zero completed steps, zero observations and normal child exit after stdin closed. The only outputs were the native snapshot and the worker log. [Failed run review](https://sim.apps.veoveo.bioma.ai/review/01a210c8-1b36-7cf1-b8ce-3e0f24dcdbf9)

## What the caller could verify

GPT-6 Luna used Alex’s Computer, its original project `55a164b326fc0d5b8c26158eb91a863c@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c` and the existing Go2 checkpoint. The scenario `scenarios/survey-go2-missing-joint.rhai` selects `robots/alex_survey_go2_description/urdf/alex_survey_go2_missing_joint.urdf`. The selected URDF has 28,369 bytes, SHA-256 `734bb67c2424c18bfd7a71539222cad11e770ed9afa49aa689db08fed8f12b73`. Its sole content difference from Alex’s positive model is the defining joint name `FR_hip_joint_missing` in place of `FR_hip_joint`. Both files and the scenario were read back through Alex’s grant.

The installed Hub SDK CLI’s `sim__run` call returned after 73.130 s with a failed public Task. `tasks get` returned `simulation_infrastructure_failed` and a report URI in `error.data.details.report`. Luna used `sim__inspect_run` and the caller’s Artifact download to read the report, then downloaded its original worker log. The top-level Task diagnostic was generic. Line 21 of the retained worker log gives the precise compatibility failure.

> ValueError: controller requires missing admitted model joint 'FR_hip_joint'; physics_steps=0

| Output | Artifact | Bytes | SHA-256 |
|---|---|---:|---|
| Failed Task report | `01a210c8-1b36-7cf1-b8ce-3e0f24dcdbf9` | 125,587 | `e234fdb59530253c6b5681f13d2c9fdfbeafe657860c099cd332978286c907af` |
| Worker log | `01a210c8-1756-7050-944e-5d79db80ab47` | 1,605 | `94371a8969e795c574ca0c6d9a131ee58ec617a399842661f592a34aaf05890b` |

The served Python code checks the URDF joints while admitting the model, before `launch_simulation` and `gym.make`. The report records `interrupted`, a closed worker IPC stream and missing native capture. The report and log establish the zero-step execution boundary. The deployed output did not include a video or frame map for the invalid model. [Worker model validation](https://github.com/VeoveoAI/veoveo-runtime-sim/blob/a356e679f422e1f7bf8a821b3416572e66354976/veoveo_runtime_sim/bindings.py) · [Native environment construction](https://github.com/VeoveoAI/veoveo-runtime-sim/blob/a356e679f422e1f7bf8a821b3416572e66354976/veoveo_runtime_sim/isaac.py)

## Why the first two attempts stopped earlier

On service revision `a51e4c8baf809aa5731a1a6d8b2ef3a365d3ee8b7ec5aaec4ec09d293e8aa5ed`, two attempts stopped after 59.469 s and 64.448 s before creating a Task. Both fatal service records said `phase=file`, `failure_stage=credential_acquisition` and `http_status=None`. No HTTP request for that read had started. Both traces also contained an optional robot-preview HTTP 404. The preview code caught that separate display error, and scenario inspection returned the correct selected source. The request binding’s 60 s lifetime makes expiration during serial file reads plausible. The OAuth failure subtype was not recorded. [Earlier source admission timing](2026-11-24-go2w-source-admission.md)

GPT-6.1 Sol reused the service’s existing group of four verified reads during initial admission and independent Task materialization. Both phases authorize each file as the current caller, verify the same complete input set and keep its metadata in stable order. Each group’s size is checked before its bytes are staged. The Rust library passed 179 tests in 4.43 s, the full UI suite passed 185 in 662 ms and all package fixtures, type checks, formatting, build and lint passed. An initial focused command without the server features selected zero tests. The corrected command ran all three materialization regressions and four existing closure tests. [Release source](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/6e6f8fc3ffffa610b7cb87221cf0faa24a2760bc)

GPT-6 Astra checked the Git tree `4c4dd219f035c1d65cc9d5710186ab161dbefadd`. Luna published the release on the existing Factory development branch as `a0de8810718466a784e0e2c14d4523d1f3e506221764a2f8cc6171368f511c7c`. The publication readback matched 89 files, their executable modes and 2,086,713 source bytes. Both Computers reported the new revision applied and serving. The first packaging attempt exposed macOS auxiliary archive entries, and the next exposed a mismatched publisher manifest schema. The release check rejected both before publication. The corrected bundle preserved the frozen source. The worker manifest on both releases was `sha256:f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203`.

## Alex’s pinned survey repeat

Alex’s Computer used all six fields from the original report’s replay arguments. The source repository, immutable project revision, scenario, checkpoint Artifact and SHA-256, and entire expected runtime tuple matched the retained request. The initial report and its repeat are separate invocations on the same release. [First survey](https://sim.apps.veoveo.bioma.ai/review/01a210a2-1f6f-7002-aab3-0faea7211570) · [Pinned repeat](https://sim.apps.veoveo.bioma.ai/review/01a210ad-8593-71b2-b441-f0c9e0002947)

| Observation | Original | Pinned repeat |
|---|---|---|
| Invocation | `01a2109f-7203-77a2-b836-1456a74609b1` | `01a210ab-4827-74f1-960b-f171d0b42230` |
| Report Artifact | `01a210a2-1f6f-7002-aab3-0faea7211570` | `01a210ad-8593-71b2-b441-f0c9e0002947` |
| Report SHA-256 | `13e1029dbcb756711e6f23828ef4a9ff5d96fe013a31e2834173aa1144356002` | `4bbf7ad8bc1233f0af2d792d6043a67abede99ce43c318c4a05977fd46705038` |
| Final native point | `run-4c52a6f75f933b1b0000000000000007:8` | `run-c5fe8715a471a33d0000000000000007:8` |
| Downloaded semantic snapshot SHA-256 | `f1fd0fe07038dc61b2424c1504d4c10c64b9ae5fec5c15f15902ae6a876b13c7` | `2ccb13eec91457396171572ec170f1298580b3ba971cef7154f1fb9d63b6581c` |
| Camera Artifact | `01a210a2-0263-7761-bab5-16789359dcc7` | `01a210ad-6980-7a13-9dfe-1ff7d7161415` |
| Frame-map Artifact | `01a210a2-1ac9-7761-9e4c-3d258d48d822` | `01a210ad-80ba-7890-9523-329d1f8fbeee` |
| Frame-map SHA-256 | `3ac88f4918503c362ede62e5b6dfb472b1a91d9426f0d6089e7b1f3979afde32` | `2f897ed4929134825f0fb7faee7157073e956795145cfcd571b474e7c415de07` |

GPT-6 Luna used the ordinary `sim__run` Task from Alex’s Computer. The repeat call took 197.261 s and the full dispatch script took 213.719 s. Both runs finished 3,000 physics steps. Both original MP4s were 4,181,999 bytes, SHA-256 `7a96249b7ca9181fe0caa17dc71fc20661dcdd48349838df0015849eb053dc7d`. Each Task produced a distinct native history, frame map, report and camera Artifact identity. [Source, controller, final service and outputs](2026-11-25-two-team-simulation-contracts.md)
