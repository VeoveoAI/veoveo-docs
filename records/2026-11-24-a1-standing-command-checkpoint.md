# A1 completed its standing-command training experiment

Bioma’s A1 completed 5,000 native policy updates across 4,096 environments on the RTX 4090. The training run used the requested 0.20 probability of sampling standing commands, up from the registered 0.02. Its weights are available to an independent Open Court locomotion simulation. [Open the training run at its Axionomy outcome](https://sim.apps.veoveo.bioma.ai/review/01a20d45-7777-7f30-9b29-6152c4e98ef7?point=run-abe058e6bb8789560000000000000001%3A2) · [Open the previous controller’s stop in Open Court](https://sim.apps.veoveo.bioma.ai/review/01a20c45-f308-71c1-ac8f-7664a6e1dea3?point=run-a102a6b20279c4f40000000000000007%3A8)

GPT-6 Luna submitted the original `sim__run` through Rozgo’s Computer after checking the serving image. Invocation `01a20d1e-3087-73d3-948b-8a316c6557c9` used Bioma project revision `d3d933e3cf01e9bc7a44cfd7358d9842a3e9e0eec73ce8e0b0d5f0a31989e735`, scenario `scenarios/train-a1.json` and seed 17. The learner used the pinned A1 URDF and the native registered training plane. The recorded task was `RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0` with Newton MuJoCo Warp on CUDA. The solver’s CPU flag was false. The learner took 2,486.899 s, and the original SDK call returned after 2,580.667 s. At 24 steps per environment per update, this corresponds to 491,520,000 environment transitions. The checkpoint records final native iteration 4,999. [Training definition and dispatch](2026-11-24-a1-standing-sampler-on-the-sealed-worker.md)

GPT-6 Astra independently verified the owner’s Computer, inspected the run, downloaded the report and all three retained members through Artifact, and read the native Axionomy history. The evidence read following inspection took 3.982 s. The native point `run-abe058e6bb8789560000000000000001:2` records `training/rate/observe/completed`. The report records normal worker exit and zero incomplete outputs. The service was `756ea5b543d0e4cfc02a44ae2aa04e1cc3965f6b2765bb5c9aa6afa96a341e0d`. The sealed image digest was `090a847655f0d0ea05bd88931cfb653f1d1a08c842b1196f31f110fb88c6f9ad`.

| Member | Artifact | Downloaded bytes | Measured SHA-256 |
| --- | --- | ---: | --- |
| Report | `01a20d45-7777-7f30-9b29-6152c4e98ef7` | 33,521 | `3725c48989a35b73f89bd0a676478ecf734db1b94ec672a7b2eb57b0757c76d9` |
| Controller weights | `01a20d45-6d5c-71e0-9728-69fc9d6bb080` | 4,566,597 | `32c0c0c7887ff544ea713435e0cf14365904e6372ca3f8f9fc258aa1409ab967` |
| Axionomy snapshot | `01a20d45-66b1-7331-8723-591f9fd88e09` | 143,360 | `a6e613d157e0ac76f909c24c7620fd222de73a0122eb0f4144043cf12c42376a` |
| Worker log | `01a20d45-6ab5-79b2-8515-f3f6b3ef83a9` | 19,007 | `4456f2205fd6eae496dec1664038ad59368396d6173d0805348a8085de0b25c5` |

The report, weights and snapshot matched their declared digests. The log digest was measured on download. The subsequent locomotion run separately evaluates standing, walking, turning and stopping on the project’s composed Open Court.
