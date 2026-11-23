# A1 completed 25 optimizer updates in the offline GPU worker

The native A1 learner finished 25 updates over 256 simulated environments, seed 17, and strictly reloaded its finite actor state. The resulting checkpoint is 4,566,597 bytes, SHA-256 `c1e8bf6cc0803fc28d82e5d9bd0f7e89128974c182fa5ffd28df5dc22ecfe495`. This check exercised the component directly. An independently launched Veoveo Task and a measured locomotion run provide the next two pieces of evidence. [Bioma training scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@f186ee0de2f8e546d1655a6c756eb4d7de81e736944e6f48f288faaba4f4bceb/scenarios/train-a1.json)

GPT-6.1 Sol bound the registered Flat environment to Isaac Lab's original ground-plane USD and textures installed in the immutable image. The existing native plane construction uses the same material, dimensions and axis. GPT-6 Luna passed 37 pinned Python checks, built Git `786ce1a73bd37e8b3bf5413d2af63c00f9eb41ef`, and verified all three official files inside image configuration `sha256:b8f35377d5f4c2abbc76d196d284dff0609090ac97589a07fbe816fcf8b8bace`. The runtime identity JSON SHA-256 is `a45704b981c754a6c07abdd111f0a88e3be9e52a06e6ddd1bcf91c6e99f44f46`. Its first harness invocation used host scratch directories the worker UID could not write. It stopped before physics. A fresh scratch job granted that UID its own output directories. [Runtime source](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/786ce1a73bd37e8b3bf5413d2af63c00f9eb41ef) · [Asset identities and earlier cold-start failures](2026-11-24-a1-gpu-training.md)

| Measured quantity | Value |
| --- | --- |
| Invocation | `e8370fff-8128-48a8-bf43-5af349a829e2` |
| Task and frontend | `RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0`, Torch `ManagerBasedRLEnv` |
| Physics | `NewtonMJWarpManager`, `SolverMuJoCo`, CPU solver disabled, `cuda:0`, RTX 4090 |
| Scene | 256 distinct origins with 2.5 m spacing. Native collision prim `/World/ground/terrain/GroundPlane/CollisionPlane`. Solver friction 1.0, restitution 1.0 |
| Physics and training cadence | 5 ms physics steps, 24 environment steps per update per environment |
| Completed work | Post-update indices 0 through 24, 36.224 s in the learner, 104 s total |

Luna launched one worker with its network disabled, read its native readiness event, dispatched training and checked its terminal observation. GPT-6 Astra independently read the invocation ID in both protocol messages and hashed the actual checkpoint on the GPU host. The evidence directory is `~/k3s-builds/robot-wars-20261123/a1-native-pilot-786ce1a-retry1/`. The readiness JSON is 3,977 bytes, SHA-256 `bff7b178ad2c4be3ca785b1a99c84e48fbb076370638b112a77dfe1a1d12ae33`. Worker responses are 3,546 bytes, SHA-256 `37cdb8cc7c25a2336026dd973dc2953e159b928636378b24f62d005e51d2a4df`. The harness log is 1,457 bytes, SHA-256 `9e38d6e0e360565b69cd269cb8430954380a7a2e2e9d7b76fd32b01ee91ecf98`.
