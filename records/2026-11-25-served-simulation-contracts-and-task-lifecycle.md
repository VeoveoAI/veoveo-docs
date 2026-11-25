# Final two-team deployment, retained evidence and Task controls

Both teams ran their pinned robots with the existing Go2 checkpoint on service `a0de8810718466a784e0e2c14d4523d1f3e506221764a2f8cc6171368f511c7c` and worker manifest `sha256:f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203`. GPT-6 Luna used the installed Hub SDK CLI in each team’s own Computer. Bioma’s Warehouse reached A, B and dock at the original cumulative physics steps 1,296, 2,804 and 4,780. Alex’s stand, forward, turn and stop sequence finished 3,000 steps with its 0.12 kg survey housing. [Warehouse run](https://sim.apps.veoveo.bioma.ai/review/01a210d2-4a6d-7a81-ba8f-758e43051954) · [Survey run](https://sim.apps.veoveo.bioma.ai/review/01a210cf-95c5-73c3-aa47-7ea2fa33bcab) · [Inputs and caller identities](2026-11-25-two-team-simulation-contracts.md)

| Final-build positive | Warehouse | Alex survey |
|---|---|---|
| Invocation | `01a210d0-c431-7c80-b98b-6a6100667c07` | `01a210cd-c275-79a1-b907-9ef5546c3216` |
| Report Artifact | `01a210d2-4a6d-7a81-ba8f-758e43051954` | `01a210cf-95c5-73c3-aa47-7ea2fa33bcab` |
| Report bytes | 37,450 | 132,729 |
| Downloaded report SHA-256 | `e72164f42943e684b05db907b7db8e0d4bd5857989344f88b26c2462245a0287` | `cebac871840bdce03a8dbecf2ba1b92689d333f7dd228435d22cd9429c8496ba` |
| Task call / dispatch script elapsed | 108.853 s / 120.682 s | 149.064 s / 162.871 s |

## Survey event and camera

In the actual native history, `survey/passage-recorded` was accepted at `run-4de37ffb6bc841530000000000000003:4`, after 1,600 cumulative physics steps. The original frame map places the first captured frame at or after that boundary at frame 160, physics step 1,600, media time 8.000 s. The native report records a 1280 × 720, 20 fps Newton ViewerGL headless EGL camera and 301 frames. Its encoder reported NVIDIA NVENC via PyNvVideoCodec with CUDA-device input. [Recorded passage](https://sim.apps.veoveo.bioma.ai/review/01a210cf-95c5-73c3-aa47-7ea2fa33bcab?point=run-4de37ffb6bc841530000000000000003%3A4)

Alex’s project defines the passage as a completed 600-step forward interval covering at least 0.60 m along its starting heading, with neither a fall nor a boundary exit. The native observation recorded 1.287875 m over those 600 steps. The project selected the exchange name and enabled the turn after accepting the measurement. [Survey measurement classification](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c/missions/survey/scripts/survey.rhai) · [Survey exchange law](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c/missions/survey/laws/survey.rhai)

| Survey member | Artifact | Bytes | Downloaded SHA-256 |
|---|---|---:|---|
| Video | `01a210cf-7e7f-7050-a464-043b627e11b7` | 4,181,999 | `7a96249b7ca9181fe0caa17dc71fc20661dcdd48349838df0015849eb053dc7d` |
| Frame map | `01a210cf-9130-71d2-bf93-cdfbd396d109` | 164,320 | `dd0a1aebc8d150d7b82b6a4a7e3f51326851827434ba51e40ed6ea337a654574` |
| Native snapshot | `01a210cf-7581-7fc1-99c6-795f4a474153` | 143,360 | `0a0c98822f826bf783c38a1f34267ee2dd19adc2e2fb599f6fe3cd8d42163bff` |

The robot and composed scene are pinned to the same Alex project revision. The selected URDF has SHA-256 `f1919cf4e100dc4e6a012625e1622fb10ed5596e101358330ce571805b13601a`. The stage `open-court.usda` has SHA-256 `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`. [Pinned survey robot](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c/robots/alex_survey_go2_description/urdf/alex_survey_go2.urdf) · [Pinned composed stage](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c/open-court.usda)

Alex’s Computer supplied its already-verified original movie through its ordinary authorized file read. GPT-6 Luna checked the complete 4,181,999-byte movie against its retained SHA-256, then used local FFmpeg to decode the H.264 stream and select zero-based frame 160. The resulting 1,280 × 720 PNG contains 71,082 bytes, SHA-256 `62ab64ac6bd1c9122c19bf997e6cace3b52c17e258ceec450c3412243d6b0dab`. The frame shows the yellow sensor housing on Alex’s white robot on the marked court. The local robotics update includes this frame and its measured passage.

## Public Task cancellation

GPT-6 Luna started a separate pinned Warehouse Task with Rozgo’s existing personal Hub SDK grant on the reference Linux workstation. The grant used the public Hub’s `local` profile. The starter retained the returned public handle and cancelled that same handle through the same profile. The SDK returned the public handle at start. The native Simulation report separately records its provider invocation UUID. The Linux client independently verified its caller, selected branch and serving revision before starting. The Mac’s older personal sign-in had expired on November 2.

For invocation `01a210dc-998a-7b71-b4e0-250cc3801446`, Simulation logged the first A command at 04:01:16.078606144 UTC. Its ordinary log observer saw the event 6.879 s later. The SDK requested cancellation at 04:01:38.078 UTC, 22.000149 s after dispatch. The worker’s accepted A observation was recorded at 04:01:43.714152147 UTC. The public Task and mission both ended cancelled. The mission completed one 5 ms step and zero stations. The measured terminal chassis position was approximately (0.00001252, 0.00000280, 0.419888) m. The encoder finalized a two-frame 1280 × 720 MP4. The original map places physics steps 0 and 1 at media times 0.000 and 0.050 s. [Cancelled Warehouse exchange](https://sim.apps.veoveo.bioma.ai/review/01a210dd-f50b-7a90-87bc-060dae7b2db2?point=run-977940ad68fbd6c50000000000000001%3A2)

| Cancelled run member | Artifact | Bytes | Downloaded SHA-256 |
|---|---|---:|---|
| Report | `01a210dd-f50b-7a90-87bc-060dae7b2db2` | 35,699 | `819dd83cf4a3827051380bf63bec6c09cc8afca46c22d3778e3d37e480f8fc96` |
| frameTimeMap | `01a210dd-f204-70d3-a237-5256f721abe9` | 1,022 | `f973a44381ac110f588922679caa7f5ecf545596d843c64d468c6d5a8b5fd23a` |
| semanticSnapshot | `01a210dd-e759-7582-a085-a4e654ac6d73` | 143,360 | `114cbe1194dba2905c57b76bc7a67cd01008934ecb69751a9f8e72b46694fe42` |
| video | `01a210dd-ee06-7de3-a89c-1482239a9706` | 18,325 | `2da01e95f2648e79996db5b4c52bdb389a794675a3bc80f2b4c33ba94c8808d5` |
| workerLog | `01a210dd-eb1d-7eb0-bbba-923f445eb5af` | 16,240 | `1f4a3e0e0f7dfbea42a44587735e0e1a0e9630772547d7af9b80f988550c8ca4` |

The caller’s native history read returned `run-977940ad68fbd6c50000000000000001:2`, 143,360 snapshot bytes and SHA-256 `114cbe1194dba2905c57b76bc7a67cd01008934ecb69751a9f8e72b46694fe42`. GPT-6 Astra compared these with the separately downloaded native snapshot. The report and original output download/readback script took 4.631 s.

A later attempt sought a stop after arrival A. Two local starts stopped during argument validation before the SDK preflight. The helper requires a fresh receipt path. With that path corrected, the native client reserved one submission, then failed in its start call without returning a public handle. The release logged a file-read credential acquisition failure at 04:23:17.196 UTC, with no HTTP status. Five milliseconds later RMCP returned `-32603`. The complete 12-line service window and the owner’s subsequent run listing yielded no provider invocation or new report. The same failure stage had occurred twice on the prior release. The bounded same-caller reads enabled the successful final Tasks above, but the supplementary start establishes that admission can still fail intermittently. The client issued no second submission after the ambiguous start. The one-step stop above is the measured cancellation on this release. The exact upstream credential refusal and elapsed time spent per input were unrecorded. The final Warehouse report lists 26 distinct pinned file paths totaling 25,996,255 bytes. Alex’s final report lists 179 distinct pinned paths totaling 126,216,550 bytes. The failure occurred on Warehouse, the smaller input set.

The pinned SDK binds ordinary upstream calls to a request with a maximum 60-second lifetime. Its bearer cache is scoped to the binding and audience, with a five-second refresh margin. The durable Task has its own scoped authority after admission. The first server initialization in this window was logged at 04:21:33 UTC, about 104 s before the file-read failure. Those timestamps make expiry plausible. They do not identify the OAuth error or measure time spent reading the failed file. GPT-6.1 Sol found bulk tree metadata in the installed Lore interface and a per-file route for original bytes. Source inspection yielded no existing equivalent bulk byte read for the same authorized closure. This release preserves both full authorization passes. [Pinned SDK authority and lifetimes](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/18a6e8c5f8a69ca57a6e12f8b752203574efa231/crates/veoveo-hub-sdk/DESIGN.md) · [Request and Task binding implementation](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/18a6e8c5f8a69ca57a6e12f8b752203574efa231/crates/veoveo-hub-sdk/src/hosting/calls.rs) · [Service admission and Task creation](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/6e6f8fc3ffffa610b7cb87221cf0faa24a2760bc/crates/veoveo-mcp-sim/src/mcp/tasks.rs)

## Warehouse repeat

Using the Linux SDK and its existing owner grant, GPT-6 Luna submitted the exact six arguments from the final Warehouse run’s `sim__inspect_run.replay.arguments`. GPT-6 Astra compared the complete JSON before and after the repeat. Repository, revision, scenario, controller, controller SHA-256 and the entire runtime guard matched. The guard covers the server repository and revision, image manifest, worker file hashes, Python version and package versions. This first attempt at a timed cancellation completed the route before a stop could be issued. It qualified as a full independent repeat. [Repeat report](https://sim.apps.veoveo.bioma.ai/review/01a210d8-efab-7c62-9274-b72652a6cda3)

| Warehouse measurement | Final positive | Pinned repeat |
|---|---|---|
| Invocation | `01a210d0-c431-7c80-b98b-6a6100667c07` | `01a210d7-66f7-7371-aeac-26d4127a14d4` |
| Final native point | `run-ced66f379f67c9d20000000000000005:6` | `run-d1400412031951740000000000000005:6` |
| Report Artifact | `01a210d2-4a6d-7a81-ba8f-758e43051954` | `01a210d8-efab-7c62-9274-b72652a6cda3` |
| Report bytes and SHA-256 | 37,450 · `e72164f42943e684b05db907b7db8e0d4bd5857989344f88b26c2462245a0287` | 37,447 · `24a6d81015572409577dc14f809fc9c4ce9820a1a49e735f0db091144b7699b7` |
| Video Artifact | `01a210d2-2c82-7f13-9b80-e936b5be2fa7` | `01a210d8-d1fa-7b80-98d9-fae6fc428e91` |
| Video bytes and SHA-256 | 6,674,905 · `8bbfd0e59c213193899a5571972e20a76f5172f82207218e8b7bed8814d506b7` | 6,674,905 · `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a` |
| Frame map Artifact | `01a210d2-45fa-7b70-a22a-bfe4e41518a5` | `01a210d8-eb42-78b3-8651-ac2f9ac94597` |
| Frame map bytes and SHA-256 | 259,282 · `d8a9d493a958b1e8985009762d02cbf0fe40f98005213cd7ba999533360962c0` | 259,269 · `9d5c309e9d6226b96411a11211e9935ea570ca4ffb814513a31bbad63d504d6b` |
| Native snapshot Artifact | `01a210d2-2379-7ae3-9468-9a56000aca8c` | `01a210d8-c8d3-7102-90e9-0d389b72dd3a` |
| Native snapshot bytes and SHA-256 | 139,264 · `6d605977e4a9fb4053505253b8e2880989e6c4e7f11df8224de622cbf18d1dc2` | 139,264 · `98c672431c414db50fd9691a566067fed553a2c9259b36777b20eedfbe9397e8` |
| Worker log Artifact | `01a210d2-286b-71d0-a322-2db99d95f046` | `01a210d8-cdba-7eb0-986f-e916275d790c` |
| Worker log bytes and SHA-256 | 16,247 · `2783f31b71dfa2a96601a88fd1a4d8b72a98e10082d84f3c4b8b7f4448f3413c` | 16,247 · `5b43a06e644bbe82f007c6d91a0dc5838c12f482f0cb107d7f935ff8baccb950` |

Both runs recorded three accepted arrivals and 4,780 completed physics steps, with 1,296, 1,508 and 1,976 steps per leg. Each worker exited after stdin closed. Each original NVIDIA-encoded camera contains 479 frames at 20 fps. The two 6,674,905-byte videos differ by SHA-256. The repeat movie matches the original baseline movie by length and SHA-256. In the final positive frame map the first captures at or after arrival A, B and dock are frame 130 at 6.50 s (step 1,300), frame 281 at 14.05 s (step 2,810) and frame 478 at 23.90 s (step 4,780). [Baseline movie and source identity](2026-11-25-simulation-baseline-source-and-go2-controller.md)

GPT-6 Luna extracted zero-based frame 130 directly from the final positive MP4 with FFmpeg’s frame select filter. The extracted PNG is 1,280 × 720, 49,267 bytes, SHA-256 `7471126f81d8ae5d7102c1493e2f2cbcdd842d7c99208e5cb8c943f5c4e19101`. GPT-6 Astra inspected the still and added it to the local robotics engineering update with the measured event and capture steps.

## Component, deployed and browser boundaries

The final service source is Git `6e6f8fc3ffffa610b7cb87221cf0faa24a2760bc`. Both callers’ served revisions matched the published source. In the final component gates 179 Rust library tests and 185 UI tests passed. The worker passed 84 tests against its pinned native configuration. The deployed negative Task used Alex’s robot with one required joint renamed. Its worker log identifies `FR_hip_joint`, its report records zero physics steps and observations, and the caller can retrieve both through the Task’s report link. [Final service tests and negative Task](2026-11-25-simulation-missing-joint-and-pinned-repeat.md) · [Pinned worker tests](2026-11-25-package-selected-controller-cleanup.md) · [Buildable service](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/6e6f8fc3ffffa610b7cb87221cf0faa24a2760bc) · [Buildable worker](https://github.com/VeoveoAI/veoveo-runtime-sim/tree/a356e679f422e1f7bf8a821b3416572e66354976)

On the owner’s Mac, GPT-6 Luna attempted the signed-in review with the actual Alex report, its expected native point and frame, and independently verified URDF, stage and media identities. The direct connection to the owner’s running Chrome timed out after 300.007 s at 04:10:52 UTC. The Chrome DevTools connector in the originating thread had also timed out establishing the connection after 60.010 s. The browser returned no target or page state. The participant and scene navigation, selected event, visible camera seek and playback for this release remain open. The run’s native history and original camera map establish the expected point and time independently. The workspace requires the final OpenCode qualification after the deployed checks, so the `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro` run is pending.
