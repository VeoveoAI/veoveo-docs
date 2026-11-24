# A1 trains at the upstream environment count on the RTX 4090

The Bioma A1 pilot completed 100 native RSL-RL updates across 4,096 environments in 78.671 learner seconds. The independent locomotion criterion still applies to any checkpoint. [Review the pilot](https://sim.apps.veoveo.bioma.ai/review/01a20b75-93ae-7bf0-9084-bf6ec1dfcf58) · [Pinned scenarios and previous A1 measurements](2026-11-24-a1-training-width-and-court.md)

GPT-6 Luna ran `console__computer` (735 ms), `console__status` (654 ms) and `sim__run` (223.125 s) through Rozgo’s own Computer on Simulation revision `cc7ebfa170fc30895c584956d493a7a0f02a4baed9e3003b123b7db8aab2a69b`. The project revision was `2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97`, scenario `scenarios/train-a1-width-pilot.json`, seed 17, invocation `01a20b72-ac9d-7430-8437-da203fbe57ed`. The retained training report identifies `RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0`, an origin tensor of shape [4,096, 3], 24 policy steps per environment per update, a 5 ms physics period and decimation four. Those counts give 9,830,400 environment transitions and about 124,955 transitions per learner second. The 100 updates include rollout and optimization. Task wall time includes setup and retention.

GPT-6 Astra sampled the entire device 18 times between 2026-11-24T02:49:10Z and 2026-11-24T02:49:45Z. The highest observed allocation was 10,042 MiB of 24,564 MiB. Sampling covered only the tail of this run and includes other GPU contexts. The peak allocation of this individual learner is unmeasured.

| Member | Artifact | Bytes | SHA-256 computed on download |
| --- | --- | ---: | --- |
| report.json | `01a20b75-93ae-7bf0-9084-bf6ec1dfcf58` | 101,791 | `57918a4e9d1d5922d86cf5eb470460f29859ed3fe05d128885847a71b42bfdb2` |
| checkpoint.pt | `01a20b75-8e30-7af1-85d4-394ca7faa2ac` | 4,566,597 | `b2ed281e729d4fe58e7a7592ddea6b369690392e4eb762e40bcc77718d34f8a6` |
| semanticSnapshot.bin | `01a20b75-876f-7371-84f6-13eb4a2d8a60` | 143,360 | `2fec1d7992ac202a66d9a9db17fbb7508a8cb8249d61b36e9f22c3081990fdd6` |
| workerLog.bin | `01a20b75-8b49-7aa2-b4c9-2df17e516d3b` | 18,861 | `8c46aecf406cf08ac0daf46783981a08292ab0449103205304dac713d73dffde` |
