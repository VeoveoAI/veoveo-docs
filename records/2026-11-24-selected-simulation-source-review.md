# Reviewing the robot, scene and rules of an actual run

GPT-6 Astra opened the bare [Simulation App](https://veoveo.bioma.ai/apps/sim/runs) in a fresh tab in the owner's authenticated desktop Chrome. Recent runs opened on the completed 25-update A1 training job. This job correctly showed Native Flat terrain, 256 environments and seed 17. There was no recording for the learner. Two separate Go2 trials in the list were both labeled “Locomotion.” These are observed limitations of the landing view at this revision.

Selecting the earlier failed A1 evaluation showed Unitree A1 in OpenCourt, seed 27183 and a 90° initial heading. The inspected report and project criterion explained the failure. The robot was upright and slow for the final 0.14 s of the 1.00 s required at the end of the 5.00 s standing command. The App exposed the exact URDF and composed USD links. Expanding **All verified source (10)** exposed the selected ontology, strategy, law, definitions, initial instance, package and four tests. The accepted observation opened at exchange `rate/observe/stand/fail`. [A1 trial](https://veoveo.bioma.ai/apps/sim/runs?report=01a20b01-c804-7f82-9bf6-a6c2d7c695a0)

Selecting the filmed Nov 23 23:22 CET warehouse inspection showed “Unitree Go2 visited A, visited B, and returned to dock in 23.9 simulated seconds.” The report records 4,780 steps at 200 Hz and arrivals at 6.48, 14.02 and 23.90 s. Clicking **Review recording** opened the original camera. Clicking **B · arrived** opened native history point `run-d55d89215eb6b8330000000000000003:4` and sought to captured step 2810 at 14.050 s for an observation at step 2804. Chrome's video scrubber subsequently advanced to 19.6188 s and the frame showed the Go2. The recording shows a white robot on a pale floor. In this historical view the stations are hard to identify from the video alone. [Warehouse camera at station B](https://sim.apps.veoveo.bioma.ai/review/01a20a80-a5a7-77f0-a487-9d82a362ffb5?point=run-d55d89215eb6b8330000000000000003%3A4)

## Caller-specific readback

Each user's own Computer called `sim__inspect_assets` under that caller's grant. Both resolved the ten Rhai paths and digests of the governing locomotion package. Bioma's Go2 run selected the OpenCourt scene with a quarter-turn start. Alex's fork used seed 17 and a zero-degree start. Other mounted scenarios do not determine the selected ontology.

| Caller | Read Bioma Go2 | Read Alex's Go2 | Read Bioma A1 imported / freshly learned |
| --- | --- | --- | --- |
| Rozgo | 4.957 s | 4.042 s | 3.889 s / 3.622 s |
| Alex | 4.802 s | 4.054 s | Outside this probe |

The prior [two-account comparison](2026-11-24-open-court-comparison.md) exercised synchronized playback for both Go2 runs. The current browser check covered single-run selection, authorized source disclosure, playback and seeking as Rozgo. The Computer probes tested projected source as both callers.

## Delivery

GPT-6.1 Sol updated the Simulation server and App. GPT-6 Luna checked 79 Rust library tests, ten inspection, five motion and three learner fixtures, 38 JavaScript tests, the UI build and typecheck, formatting, locked Rust checks and Clippy. The terminal-dwell wording adjustment then passed all 38 JavaScript tests, formatting and the embedded App test. The 82,678-byte source archive had SHA-256 `793096a908cf147a24d48f57306ec96d183873c505e6692bf2cd3319c897df5e`. The owner's Computer published the 13 changed paths and independently read the new native source. Factory served revision `a00b8ae18a3cd7904073c68309aef29ae381c560f5302acaedc5eba412df8c21`. The pinned runtime manifest was `6fc38f201e12eca32c858767b9d397051c9302a16b6c8edd0a7526e7d3ffd6e7`. OpenCode acceptance was not run. [Server source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/4cbd9b2556605ed26716e2f807f98405cc2d2d54)
