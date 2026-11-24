# Comparing Go2 motion across two owners in Open Court

The reviewer can see the same controller walk in two different directions in the real camera frames. Bioma started Go2 at 90° with seed 27183. Alex's fork started at 0° with seed 17. Both passed the same stand, forward, turn and stop criteria. Both recorded 301 frames in 15 simulated seconds. [Open the two recordings at the forward observation](https://sim.apps.veoveo.bioma.ai/review/01a20af1-ff61-7a22-8661-a3e54a9fdae0?compare=01a20ae6-9726-7311-94cb-af429a683378&point=run-bd7121ec25d24e750000000000000003%3A4&comparePoint=run-642de65ddd3dbaf60000000000000003%3A4)

| Recorded fact | Bioma's rotated run | Alex's fork |
| --- | --- | --- |
| Pinned scenario SHA-256 | `b85cc5e53e8539d57832b781c34634c73db69c9c7f8dffd5067bc98c63255d79` | `844ee546cc9e47ed138a136d78381dc4495a362dffb83a241b952b997628800e` |
| Native Task | `01a20af0-37d0-7821-8559-9110d2f5cff4` | `01a20ae4-d4a9-7d92-8e4e-93312c3984cb` |
| Tool wall time | 147.172 s | 146.627 s |
| Measured forward displacement along starting heading | 1.29357421 m | 1.29357375 m |
| Camera frame 160, measured robot XY | (−0.01596, 1.28934) m | (1.28934, 0.01598) m |
| Axionomy point for forward pass | `run-bd7121ec25d24e750000000000000003:4` | `run-642de65ddd3dbaf60000000000000003:4` |

GPT-6 Astra submitted `scenarios/locomotion.json` from Rozgo's Computer. The project was `fe56854e227c8a2d4c0f3c98d24cda59` at `784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344`. The same pinned Go2 URDF, controller, runtime and ten files of the executed locomotion package matched across both runs. The admitted projects each contained 28 Rhai files in total. The viewer reported a difference between these broader sets. The per-package readback establishes the distinction for these particular runs. [Alex's original measurement](2026-11-24-fork-locomotion.md) · [Quarter-turn source](2026-11-23-shared-locomotion-inputs.md)

| New output | Artifact | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Report | `01a20af1-ff61-7a22-8661-a3e54a9fdae0` | 95,593 | `74841b2d5e595b00bd4ca9c29bf568d209ad964799cb9ac14369d7b971afa7ca` |
| Axionomy snapshot | `01a20af1-e256-7380-936d-d3653834371e` | 143,360 | `ec49497b8365a5f0fef7807ae4e00396cf66d5409098d4cbf4f8f367ecd2c78b` |
| MP4 | `01a20af1-eaed-7e60-88ac-b29e2ff25e48` | 3,803,597 | `4ba0a7503fb574be5ec7e4bc7a23bf4a51fb31767b97491b3575870bfff45b47` |
| Frame map | `01a20af1-fbc0-7143-ad5c-65d248b08d22` | 164,404 | `a0eb760cefd02d56ef3243d0bcae98690adef4d462145d5f63bb50847dd8af0a` |

Rozgo granted these four outputs to Alex after checking source access. Alex's own Computer downloaded the report, video and frame map and verified their bytes. Its native history projection reached the recorded point. In Alex's signed-in Chrome, selecting **observe/forward/pass** changed both video scrubbers to 8.00 s, both histories to step 4 and both capture labels to physics step 1,600. The visible frames showed the robot facing the two different directions. The earlier inspection recordings remain a separate permission test. [Private comparison check](2026-11-24-comparing-recorded-runs.md)

The browser comparison used two independent single-world executions. Four simultaneous pairs and two-player game outcomes require their own runs.
