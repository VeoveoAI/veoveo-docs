# Training and testing a controller through two ordinary simulations

Bioma pinned a short Unitree A1 learner and a separate Open Court locomotion trial. Training uses robot_lab’s flat terrain. The trial takes a checkpoint as its controller and measures stand, forward travel, turn and stop on the project’s composed USD stage. Both inputs are ordinary scenarios in the same project. [Training scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@f186ee0de2f8e546d1655a6c756eb4d7de81e736944e6f48f288faaba4f4bceb/scenarios/train-a1.json) · [A1 trial](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344/scenarios/locomotion-a1.json) · [What counts as a pass](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344/missions/locomotion/scripts/locomotion.rhai)

GPT-6 Astra used the two owners’ existing Computers under their separate principals. Rozgo cloned project revision `dca0586359dd7da94951b22a7ed1f8895f9645b53de01d80975178474ee0be71`, created native branches, staged the selected source files, committed, pushed, and verified the inputs in fresh clones. The training branch `a1-short-training` selects 256 environments, 25 optimizer updates and seed 17. The fresh scenario SHA-256 was `c8bd1761fda013b90394bb8b1df2a16b2dd4a467763536ad5109ec72c50f59f8`. Branch preparation and verification took 2 s.

The separate `locomotion-quarter-turn` branch starts all four robots facing 90° around the stage’s Z axis, with seed 27183. Each uses its original spawn height, 5 ms physics period, policy decimation, body-frame commands, project stage, and Rhai scoring thresholds. The changed heading gives the forward-distance check a physical condition distinct from the baseline. A changed seed alone would establish little in a rollout with reset randomization disabled.

| Chassis | Scenario bytes | Selected scenario SHA-256 |
| --- | ---: | --- |
| Unitree Go2 | 627 | `b85cc5e53e8539d57832b781c34634c73db69c9c7f8dffd5067bc98c63255d79` |
| Unitree A1 | 613 | `4be1b050535b8686735cc7fe1f953411a90acf3f98c3eb5b3770c017fb2946b9` |
| Deep Robotics Lite3 | 624 | `31238a17d66d79b6a4a4d8121e554eb23a8c4fe35354514b879e4e2e4415be13` |
| Unitree Go2W | 629 | `b48bfd345dc962e98df27424a32ba24e1961646c44204f44526372bdcf5acf1a` |

Alex cloned both exact project revisions through Alex’s Computer and hashed the scenario bytes, each selected URDF, the project composition, its shared Open Court base, and the locomotion rules. The two clones and reads took 1,265 ms. The stage digest was `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`, base `af43dc8cf25675469ffbd2e823f0ec1814d600b3db481e68cb303926479caf8b`, and strategy `3021bbee0a21abf5110e94f2ae707d33066b723e6b7725e472437021c3a3328b`. The four URDF digests matched the reviewed runtime bindings.

These native reads establish source selection, cross-account access and a reproducible trial definition. Passing requires a retained physical outcome for the selected robot and checkpoint. The previous A1 development run missed two criteria. [Measured A1 performance](2026-11-23-a1-held-out-motion.md)
