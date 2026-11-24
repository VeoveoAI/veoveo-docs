# Veoveo trained A1 and evaluated the returned weights in a second Task

Rozgo's Computer submitted two ordinary `sim__run` calls. The first trained Unitree A1 using Isaac Lab with the registered robot_lab flat environment. The second admitted the exact checkpoint Artifact returned by the first and tested it against Bioma's Open Court locomotion rules. The training outcome was completed. The held-out outcome was failed. [Training run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20b16-7fd7-7622-a7d1-849a374202c7) · [Held-out result](https://sim.apps.veoveo.bioma.ai/review/01a20b18-e155-7aa1-8e1f-2463c0c9e634?point=run-ec744c7dc4768d0f0000000000000001%3A2)

GPT-6.1 Sol repaired the official ground-plane spawn in the worker. A relative material asset lookup had invoked the network asset client in the confined learner. The worker now references the verified local USD through the native spawner. GPT-6 Luna verified the image source, sealed assets, existing confinement and real GPU learner before release. Under Thumb on the reference host the component completed 25 optimizer updates in 36.190 s. Its independently produced checkpoint had SHA-256 `3ebcf06111e1f1edc9fdc0256b923b694d00d0be8e6632ef61f939e65c576472`. A transient reset during the build-time ground-plane fetch resolved on retry with the original checksum checks. GPT-6 Astra released the one-line runtime pin through the authenticated Computer and verified the native readback. A script initially failed to parse literal newline escapes in the publisher's success log. It resumed from the independently verified revision without making a second push. [Runtime fix](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/a3c12f49f2d3c0fcf605ca42bde3d49ce7b24bc4) · [Server pin](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/33967e932c1b1c34d37177cac24f2d95fbf4348f)

Both Tasks checked the owner's principal, Computer ID and serving revision. Factory served `27488dc9990fc9b084717239e44778ba9ad2480f8b19fd73531eacfe30a27176`. Both reports named OCI manifest `6fc38f201e12eca32c858767b9d397051c9302a16b6c8edd0a7526e7d3ffd6e7`. The Bioma project is `fe56854e227c8a2d4c0f3c98d24cda59`.

| | Hosted learning | Separate held-out trial |
| --- | --- | --- |
| Task and invocation | `01a20b14-4cac-7e31-a4b2-1f2c8e571c68` | `01a20b17-2136-7610-bf2c-03f90729daea` |
| Source | `f186ee0de2f8e546d1655a6c756eb4d7de81e736944e6f48f288faaba4f4bceb`, `scenarios/train-a1.json` | `784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344`, `scenarios/locomotion-a1.json` |
| Environment | Native flat plane, 256 environments, seed 17 | Project-composed Open Court USD, initial heading 90°, seed 27183 |
| Wall time for hosted call | 178.065 s | 150.502 s |
| Native Axionomy point | `run-72785929437307050000000000000001:2` | `run-ec744c7dc4768d0f0000000000000001:2` |

The registered native learner, `RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0`, completed 25 updates through native iteration index 24 in 36.232 s. The report recorded the NVIDIA GeForce RTX 4090, CUDA device 0 and Newton/MuJoCo Warp with the CPU solver disabled. The admitted A1 URDF SHA-256 was `a189238b1e1282e7df9125d8406c5457f4365be7712f1fa8c05271f70b08cb60`. Its learning environment used the registered plane. The separately admitted trial used the USD stage. The first held-out action was **stand** with native verdict **observe/stand/fail**, 295 elapsed steps, 0 consecutive upright-and-slow steps at its endpoint, signed travel -0.144 m and signed yaw 0.139 rad.

| Retained output | Artifact | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Training report | `01a20b16-7fd7-7622-a7d1-849a374202c7` | 93,786 | `0aa739add969562d4ba5ad6b81ee70a5af9fc08be838624c233cc6a659ec54a8` |
| Trained checkpoint | `01a20b16-75e4-7301-ad96-5e3698f69796` | 4,566,597 | `8df28d84c2c592277cb46802fdef7c1c8cf18e6ea2f376f837bf6733b1aae830` |
| Trial report | `01a20b18-e155-7aa1-8e1f-2463c0c9e634` | 91,904 | `04b34add6b22d34fb1b07a52fb18783e82f02683d3253e3deb8eb1789dd644a7` |
| Held-out camera | `01a20b18-d681-7903-a39e-4d1835d934e6` | 279,036 | `90c82c33c0ad61869ceecb7684af9c3f7ccf3a2075c140f2f5a59da80349362d` |
| Frame map | `01a20b18-dd82-7cd1-b352-f06c351d6e7c` | 16,741 | `4432438839c2db9e7880e1ad36a729fe84e4e15468455e444d27c3ec0898d2ee` |
| Learning history | `01a20b16-6a50-7a12-81f5-9db379d3579a` | 143,360 | `06a0a2363962bf9bee82c504e507af57d162e330afc406a488aa1f276eff0a83` |
| Held-out history | `01a20b18-ccbe-7860-acb5-aec25dc0cf8c` | 110,592 | `cddd2911531752f5d9a4cc47b7cf9344524af5e0235610ef23f93fdb3c44fae3` |

The caller inspected both native histories, downloaded both reports, and verified the returned weight bytes against the training observation and the next run's input. The camera and frame map belong to the held-out trial. No physical robot was involved. The 25-update budget establishes the hosted train-to-evaluate path; readiness to use a controller in a mission depends on its measured trial outcome.
