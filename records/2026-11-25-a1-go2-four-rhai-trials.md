# A1 and Go2 finished four trials from a Rhai project using existing controllers

Unitree A1 and Unitree Go2 ran together in four Open Court worlds. Both remained active for all twelve rounds in each world. All four trials finished 0–0 after 24 simulated seconds. The match used the controllers and independent walking results from their earlier mixed match. It performed inference only. [Watch the four original recordings](https://sim.apps.veoveo.bioma.ai/review/01a20fda-0a64-76e1-be4d-363c53e18fa6?trial=trial-0000&view=trials) · [Earlier mixed match and controller evidence](2026-11-24-first-hosted-a1-and-go2-match.md)

## Inputs and execution

Rozgo’s Computer selected `scenarios/tag-a1-go2.rhai` from Bioma project `fe56854e227c8a2d4c0f3c98d24cda59@f2f11f4f1da3456f0335d8f345392fc1ce105c08bd731c377133ea1e1efbbeb3`. Its shared library was pinned to `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`. The selected native Sim revision was `abf9bd0fd0b576e21fae7740a02408ecceb63042820a7b8fb74d86a946e9c911` and the sealed worker image was `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`.

| Participant | Controller Artifact | Accepted walking report |
|---|---|---|
| Red · Unitree A1 | `01a20d45-6d5c-71e0-9728-69fc9d6bb080` | `01a20dba-1d51-7833-a376-1fb161c1a8a6` |
| Blue · Unitree Go2 | `01a2007c-8e98-7e70-8987-54a2e077efa4` | `01a20dce-f79e-70d0-b21a-16f7ce1fc07c` |

GPT-6 Luna checked the caller, serving branch, scenario, model identities and controller bindings, then submitted one `sim__run` via the installed Hub SDK CLI. The client began its call at 23:13:03.197 UTC on November 24. Native Console recorded provider invocation `01a20fd6-2327-7991-9f6d-f5c9061b100a` at 23:15:40.979 UTC. The 157.782 seconds include checks and server work before dispatch. The source of that elapsed time was not separately instrumented. The CLI returned exit 0 and the retained report. It did not expose an intermediate public Task handle. This was a fresh run with no parent-report claim. During the match, the 4090 showed 11,271 of 24,564 MiB in use and 82% GPU utilization with the existing learner also present. These measurements span the device.

## Retained evidence

The 309,593-byte report `01a20fda-0a64-76e1-be4d-363c53e18fa6` has SHA-256 `267ec41cb799ad4521ff732543259aa7a582aabd93ec6a7a73802e77db3b32b5`. It recorded a completed mission, an empty missing-output list, and a 1,118,208-byte native history snapshot. Each trial retained its own 73 exchanges and a 481-frame movie and map through physics step 4,800. The original capture identifies CUDA device input, NVENC encoding and zero raw-pixel transfers to the host. The verifier compared all 96 participant poses at native round boundaries to their corresponding camera records.

| Seed | Final Red–Blue score | Original MP4 bytes | Original MP4 SHA-256 |
|---:|---:|---:|---|
| 17 | 0–0 | 3,576,960 | `218b55498108293ef81b48b6aad09987f52fb01fcec7f168165becefb58a1aa7` |
| 27183 | 0–0 | 3,571,011 | `e4b79d23600db630a4a3dcfecdda2bc6b837ffec381b32aee3ea259bb0dc92dd` |
| 31415 | 0–0 | 3,559,016 | `b6ef1f2947550e7e40e7ba4bc0fc7cbfdc7acc765ddd0cbf24d1127e0f4763d3` |
| 16180 | 0–0 | 3,492,454 | `8912a87cdeb84c8104508762c1693ac55d0b7bfb8f00c7b07ce8dbac902ab5df` |

GPT-6 Astra opened the report in Rozgo’s signed-in Chrome and clicked **Review all four trials**. The four original players each loaded at 1280 × 720. Clicking **Play available recordings** started all four. At a later observation their media clocks read 11.1424, 11.1425, 11.1285 and 11.1303 seconds. All four were playing with no media error. These samples confirm playback and do not measure continuous synchronization. [Viewer and per-trial access checks on the same release](2026-11-25-rhai-match-project-and-per-trial-recording-access.md)
