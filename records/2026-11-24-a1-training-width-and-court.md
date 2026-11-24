# A1 training inputs and the standing test

The original A1 learner finished 5,000 updates. Its held-out Open Court run ended the stand interval with 28 consecutive slow, upright steps. Passing required 200. The counter resets when either condition fails, so the 28 describe the end of the interval. The training log does not say why this policy failed standing. [Watch the held-out A1](https://sim.apps.veoveo.bioma.ai/review/01a20b01-c804-7f82-9bf6-a6c2d7c695a0?point=run-6ed1e0b92c55598f0000000000000001%3A2)

GPT-6 Astra read the original training host’s saved environment configuration and all 5,000 TensorBoard scalar samples. The following are means over the last 100 recorded updates. The original training was performed on the reference host outside Veoveo Tasks. [Original training inputs and checkpoint](2026-11-23-a1-training-origin.md)

| Metric reported by the native learner | Final 100 updates |
| --- | ---: |
| XY velocity error | 0.395908 |
| Yaw velocity error | 0.601531 |
| Native success rate | 0.006667 |
| Time-limit termination fraction | 1.000000 |
| Out-of-bounds termination fraction | 0.000000 |

The training configuration selected 512 environments. Its upstream parent declares 4,096. The fraction of environments assigned a standing command was 0.02. The training reset sampled roll and pitch between −3.14 and +3.14 radians. The training plane had restitution 1.0. The qualification scenario starts the robot upright on an authored floor with restitution zero. Standing in the mission is evaluated at its measured physical boundary. The training metrics cover a different command distribution and contain no direct measure of that gate. The training configuration was 52,557 bytes with SHA-256 `df325299cc6669018e3654a4da1d2131bfc82c877fe3c91dc150ba9097b12017`. The 11,020,050-byte event file had SHA-256 `6cbe0106558b2a51df8f4a11662b8ca0c47f8b9c77c6855d5f0ee94cf3e521b2`. [Pinned upstream environment](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/velocity_env_cfg.py)

Rozgo’s Computer published an ordinary training variation on the Bioma branch `a1-native-width`. It cloned `5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2`, checked the original budget and source identities, created the branch, staged the two scenario files, committed, pushed and verified their bytes in a fresh clone. Publication and readback took four seconds. The resulting revision is `2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97`.

| Scenario | Parallel environments | Optimizer updates | Bytes | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| [Native-width pilot](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97/scenarios/train-a1-width-pilot.json) | 4,096 | 100 | 230 | `d0251f5adb2084368af396560b1dc3f7753b773d02cbc9f576444bbf73f15430` |
| [Full budget](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97/scenarios/train-a1.json) | 4,096 | 5,000 | 231 | `d8e913ac337c26c70a03891c7bc386082d7aaafdb39836855beb8c4dd02af627` |

The branch keeps the original policy architecture, training distribution, robot, seed and mission laws. The pilot measures whether native width fits the reference GPU and what throughput it achieves. Source readback establishes neither throughput nor a passing policy. The separate held-out Open Court evaluation at revision `784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344` remains the test of the resulting checkpoint.
