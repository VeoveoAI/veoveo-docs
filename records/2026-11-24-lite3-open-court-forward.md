# Lite3 stood, then missed the forward distance in Open Court

The controller from Bioma’s [5,000-update Veoveo training run](2026-11-24-lite3-full-hosted-training.md) passed standing and traveled 0.04744 m along its starting heading during the three-second forward command. The project’s Rhai required 0.60 m. The robot stayed upright and inside the court. Axionomy ended the trial at eight simulated seconds, before turn or stop. [Review the standing decision](https://sim.apps.veoveo.bioma.ai/review/01a20b6e-b7dc-7342-be31-932449d4bfa1?point=run-5266fe363f1dec120000000000000001%3A2) · [Review the forward decision](https://sim.apps.veoveo.bioma.ai/review/01a20b6e-b7dc-7342-be31-932449d4bfa1?point=run-5266fe363f1dec120000000000000003%3A4)

GPT-6 Luna launched one `sim__run` through Rozgo’s Computer with checkpoint `01a20b5c-8607-7390-9e84-08644c554cea`, SHA-256 `f08236a6e28677f5ebc46baa7e8cd72fb191f18ff4cf66b3660ad052c794d319`. The independent evaluation used project `784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344`, `scenarios/locomotion-lite3.json`, seed 27183 and a 90° initial heading. Training used seed 17. The learner and evaluator recorded the same private worker image digest `6fc38f201e12eca32c858767b9d397051c9302a16b6c8edd0a7526e7d3ffd6e7`. The evaluation used Simulation revision `cc7ebfa170fc30895c584956d493a7a0f02a4baed9e3003b123b7db8aab2a69b`. Invocation `01a20b6d-089c-7981-bf8b-93a6a53b5f4f` returned CLI exit 1 after 142.862 wall seconds. Its retained report recorded a failed mission, normal worker exit and no infrastructure error. The investigation retrieved this same report through `sim__list_runs` and `sim__inspect_run`.

| Observed action | Simulated interval | Measurement | Last native exchange |
| --- | --- | --- | --- |
| Stand | 0–5 s, 1,000 physics steps | 807 consecutive slow, upright steps at the end, 200 required | `observe/stand/pass` |
| Forward | 5–8 s, 600 physics steps | 0.04744 m at a commanded 0.4 m/s, 0.60 m required | `observe/forward/fail` |

GPT-6 Astra independently opened the native head and each observation through the owner’s `sim__inspect_history`. Selecting the standing ancestor took 1.881 s and selecting the forward observation took 1.893 s. The last committed exchange at each point matched the observation. An initial lookup constructed an earlier step using the head’s run ID and was refused. Native `ancestors` supplied the actual points in the links above. `sim__inspect_assets` resolved Deep Robotics Lite3, OpenCourt, seed, heading and the exact mission script in 4.000 s. Its SHA-256 matched the inspected source bytes at `3021bbee0a21abf5110e94f2ae707d33066b723e6b7725e472437021c3a3328b`. [Pinned locomotion rule](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344/missions/locomotion/scripts/locomotion.rhai)

The report records 161 same-invocation 1,280 × 720 frames at 20 fps, through physics step 1,600, using headless EGL and NVIDIA NVENC. The capture reported zero raw pixel transfers to the host. The owner downloaded the following members. These measurements locate the failure and establish its evidence. Its physical cause and performance on other seeds are unmeasured.

| Member | Artifact | Bytes | SHA-256 computed on download |
| --- | --- | ---: | --- |
| report.json | `01a20b6e-b7dc-7342-be31-932449d4bfa1` | 105,320 | `15016dd843076b4d8cca7612c79bedd98b553e8192cde371bc4ad7eecce49559` |
| frames.jsonl | `01a20b6e-b4b9-7042-a189-2d13d89f5445` | 87,941 | `7d1429055313499cf37d97d727ef95a01b56d259a962c938000b70ebee553f3e` |
| semanticSnapshot.bin | `01a20b6e-a4ae-7123-8194-ee569948a59d` | 139,264 | `943c66d8a97046bd18849e14934cb530db37920b818f8945cf034de25a496688` |
| video.bin | `01a20b6e-aba9-7491-9217-886c5fc8eb76` | 1,962,009 | `274c97ffdce8f00fe806fd92861e3d8da4addfb64da1f733d3558662455bb8c2` |
| workerLog.bin | `01a20b6e-a898-7852-b43d-4bde3f8d2afc` | 13,335 | `03c3c481b45450f397fe3d83fa95c37c9ee1f6ace2ac109141f81cbd4ab5ed46` |

A separate read from Rozgo’s Computer checked the report and frame-map hashes, then examined the 61 recorded base poses from step 1,000 through 1,600. During the forward command the robot ended 4.744 cm ahead and 0.132 cm to its right, relative to its actual heading when the command began. At its furthest sampled position it was 5.823 cm from its starting point. The horizontal distance accumulated between successive samples was 30.369 cm over three seconds. These measures explain how a moving base can make little forward progress. The robot's yaw changed by −1.888° during that interval. This identifies the observed behavior. Its training cause remains undetermined.
