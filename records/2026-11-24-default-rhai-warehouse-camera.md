# Go2 completes the Warehouse mission through the Rhai default

Rozgo submitted one native `sim__run` request through the installed Hub SDK CLI. The request omitted `scenario` and pinned the inspection project, controller and serving runtime. The terminal response arrived at 21:58:40.573712 UTC. Simulation selected `scenarios/go2-inspection.rhai`, 734 UTF-8 bytes, SHA-256 `2eee920963ec99407878a9a271eae550c860082989d7973c92aff21c33613f45`. The original request and retained replay arguments both omit the optional field. [Run in Hub](https://veoveo.bioma.ai/apps/sim/runs?report=01a20f91-6f29-7bf2-9466-6fa8bb9653d4) · [Original camera](https://veoveo.bioma.ai/view/artifact/01a20f91-4d4d-7fa3-baf5-ffa8239faba4/simulation-01a20f8f-7e86-7a30-bee8-8db9513b3392-video.mp4)

The Task and invocation were `01a20f8f-7e86-7a30-bee8-8db9513b3392`. The project was `c73f861c4f9c928fb9d7a53eaa5d9f20@ec7619d6cc9c4111d07127fc8ba9ccdbddb1681929a785bf473c22e4adbeb641`. It retained its original library pin `11f87ec3020fba766819ac5e44e1f8e8@b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`, Go2 URDF SHA-256 `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`, and controller Artifact `01a2007c-8e98-7e70-8987-54a2e077efa4` at SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. Simulation served revision `877bd39f26fd84cfeb83daeeed679ce633b586c271f031e43e0fb090d3c54d07` on native worker image `sha256:8c3c523292d12d39484431180e4a2a8d9d408cdf27d9061c53823c412c70d5fc`.

| Observed arrival | Physics step | Simulated seconds | Distance to waypoint | First camera frame at or after the event |
|---|---:|---:|---:|---|
| A | 1,296 | 6.48 | 0.2388 m | 130 at 6.50 s |
| B | 2,804 | 14.02 | 0.2410 m | 281 at 14.05 s |
| Dock | 4,780 | 23.90 | 0.2380 m | 478 at 23.90 s |

The worker recorded 201 consecutive dwell steps at each arrival, exited after its input closed and identified zero incomplete outputs. GPT-6 Astra used the owner's own grant to read the terminal report, download its original members, hash their bytes and inspect its native history. The history ended at `run-5035364c03f9bf390000000000000005:6`. Every frame index 0 through 478 corresponded to its observed physics step at ten-tick intervals. Newton ViewerGL rendered the live model with headless EGL, Warp converted color on CUDA, and NVENC accepted device memory. The worker reported zero raw-pixel transfers to the host.

| Retained member | Artifact | Bytes | SHA-256 |
|---|---|---:|---|
| Report | `01a20f91-6f29-7bf2-9466-6fa8bb9653d4` | 36,510 | `f87ae65bfc7cfba654096210bc927f67ae2a2909c75562b2182fa87b457467eb` |
| MP4 | `01a20f91-4d4d-7fa3-baf5-ffa8239faba4` | 6,674,905 | `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a` |
| Frame map | `01a20f91-69fa-7fe2-aed4-6f747209df9f` | 259,297 | `4a2ad23898b8aec481db793dfb8ba777741358fe125b893152169dc6a8e93680` |
| Native history | `01a20f91-424b-7d21-833e-25c4926cb845` | 143,360 | `b08f3a30b44d132074b08ce14a05d2359a1bea501f46e2e53ef74433761fc1b9` |

In the signed-in owner Chrome session, the run page displayed the three arrivals and their 23.9-second total. The content viewer played the original 1280 × 720 MP4 to its 23.95 s container endpoint, with zero reported dropped frames and no playback error. The MP4 digest also matches the earlier filmed run of this pinned controller and warehouse. The new frame map, native history, filenames and worker capture describe this invocation. [Earlier camera and measurements](2026-11-24-warehouse-on-bounded-cancel-release.md)

One earlier project inspection returned a temporary warning about the governing source. A subsequent signed-in read at the same project revision displayed all eight mission source files. The **Ontology** button opened the exact declarations for A, B and dock. The old library pin supplied no robot preview in these reads. The warehouse stage preview displayed successfully. [Pinned ontology](https://veoveo.bioma.ai/view/lore/c73f861c4f9c928fb9d7a53eaa5d9f20/@ec7619d6cc9c4111d07127fc8ba9ccdbddb1681929a785bf473c22e4adbeb641/missions/visit-stations/ontologies/inspection.rhai)
