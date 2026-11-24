# Go2W passes its first held-out Open Court simulation

Unitree Go2W passed stand, forward, turn and stop in a hosted Veoveo Task on the RTX 4090. In the three-second forward interval it advanced **1.353 m along its starting heading**. In the two-second turn it rotated **1.111 rad (63.7°)**. The project tests stopping by consecutive upright, slow steps. Go2W met that criterion for the final 942 steps, or 4.71 simulated seconds. It moved 0.459 m along the starting heading over the five-second stop command, so “passed stop” describes the project's dwell criterion. [Watch the forward observation](https://sim.apps.veoveo.bioma.ai/review/01a20bc4-6f7e-79c1-95f4-faf883b30b77?point=run-22d5bfd0ef8fb1e40000000000000003%3A4) · [Watch the stop](https://sim.apps.veoveo.bioma.ai/review/01a20bc4-6f7e-79c1-95f4-faf883b30b77?point=run-22d5bfd0ef8fb1e40000000000000007%3A8)

GPT-6 Luna submitted `scenarios/locomotion-go2w.json` through Rozgo's Computer with controller Artifact `01a20bb5-8c82-7892-9fff-6ef43fd9fdc5`. The native `sim__run` call took 147.241 wall seconds. The controller is an external deterministic inference policy imported from `fan-ziqi/rl_sar`. Veoveo executed the held-out evaluation. The platform's Go2W training scenario requires its own training result. [Controller provenance, conversion and download verification](2026-11-24-paired-release-and-go2-walk.md) · [Pinned evaluation scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@151d44f5f1e70b9a6f55d417d32a1949691bddbf12dc6c59d6d49126ff283e06/scenarios/locomotion-go2w.json)

| Command | Axionomy outcome | End step | Simulated time | Camera frame |
| --- | --- | ---: | ---: | ---: |
| Stand | `observe/stand/pass` | 1,000 | 5.00 s | 100 |
| Forward | `observe/forward/pass` | 1,600 | 8.00 s | 160 |
| Turn | `observe/turn/pass` | 2,000 | 10.00 s | 200 |
| Stop | `observe/stop/pass` | 3,000 | 15.00 s | 300 |

GPT-6 Astra inspected the authenticated report, opened the native history, and inspected the selected robot and scene. Each observation's root position exactly matched its frame-map row in all three coordinates. All 301 frames came from this invocation. The capture reports Warp CUDA color conversion, CUDA device input to NVENC, zero raw-pixel transfers to host and no CPU video processing. The CPU wrote compressed packets and muxed the MP4. The Task and invocation were `01a20bc2-a827-7862-ac30-219414988f4b`. Worker cleanup completed normally. No missing outputs or infrastructure error were reported.

| Output | Artifact | Bytes | SHA-256 of downloaded bytes |
| --- | --- | ---: | --- |
| Report | `01a20bc4-6f7e-79c1-95f4-faf883b30b77` | 106,196 | `bbc31649cfd8ee3ec60276286127957494bd8ccd531a47290a47f0e400bafd39` |
| Camera MP4 | `01a20bc4-5b09-7220-b167-5f25c3fbe5fc` | 5,022,909 | `5a51c7884dd2956ac6e82ba1d750a614ff580a59eacd2ed2d34e71c2e0d53f29` |
| Frame map | `01a20bc4-6c55-7ae1-9862-40b690a8314f` | 163,576 | `8bf320e4459d474a35b4d69903936dc56ed79c13c9846d8d7173e7b7325204e4` |
| Axionomy snapshot | `01a20bc4-5479-72c2-9da2-78ae42b91863` | 143,360 | `d7f9b87aa0e23ea760b887d92db109ee5bf7b805a029beb4945067eea0a5f5d9` |

The first verifier expected a digest directly on the Artifact download grant. The trace with the saved response recovered this original Task's report and checked the report against `sim__inspect_run.sha256` and its media and history against the report's declared member digests. The worker log declares no digest in the report. Its separately measured download was 17,239 bytes, SHA-256 `e5486bc85096dc3222119ae0f52b049c604e89c2a8c2deb803f1218e5a7015b9`. Checking the native history and asset identities took 1.425 and 3.282 seconds in the first event probe. Its frame-field lookup used an incorrect name. Reading the retained map's `rootPositionM` field established the four exact matches above without repeating the simulation.

The service was native revision `7c39632d0dcbbba621c3ad1f067a77ba506b189b73ed55f195f0de31772833b0` with runtime digest `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`. This proves ordinary simulated locomotion for Go2W. The paired worker on this release accepts only Go2. A mixed-chassis match needs a worker that uses each participant's own action and observation bindings and new qualifying evidence on that worker. The [walking report terminal-flag defect](2026-11-24-paired-project-provenance-and-match-admission.md) also applies to this release. No physical robot or mixed match was exercised here.
