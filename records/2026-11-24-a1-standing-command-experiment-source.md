# Bioma’s A1 standing-command experiment changes one source field

Bioma published `a1-standing-sampling` from the exact revision used by its full A1 learner. The previous controller passed standing, moving forward and turning, then sustained the required stop for 0.385 of 1.0 seconds in the separate Open Court simulation. The new training scenario asks the native velocity command sampler to choose a standing command with probability 0.20 at resampling. The original registered sampler uses 0.02. This is a training hypothesis. The new revision has no training or evaluation result at the time of publication. [New training scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@d3d933e3cf01e9bc7a44cfd7358d9842a3e9e0eec73ce8e0b0d5f0a31989e735/scenarios/train-a1.json) · [Measured stop](2026-11-24-a1-stop-camera-and-native-history.md)

GPT-6 Astra used Rozgo’s Computer to branch, change `training.rel_standing_envs`, push, and clone the new immutable revision in two seconds. Rozgo’s and Alex’s Computers then independently cloned the original and new revisions, read the native revision parent, hashed all 135 materialized files and compared the parsed scenario. Each found exactly one changed file and one changed JSON value. The 4,096 environments, 5,000 updates, seed 17, 28 governing package files, width pilot and separate locomotion scenario were identical.

| Input | Exact identity |
|---|---|
| Original full-width revision | `2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97` |
| Standing-sampling revision | `d3d933e3cf01e9bc7a44cfd7358d9842a3e9e0eec73ce8e0b0d5f0a31989e735` |
| Original training JSON, 231 bytes | `d8e913ac337c26c70a03891c7bc386082d7aaafdb39836855beb8c4dd02af627` |
| New training JSON, 261 bytes | `8cb5d0df195b300e60875d54c429db30f74e7ca7c58a5a39c29e6ec251006f59` |
| Separate locomotion JSON | `f9f668893e06cf92478affc3c32b7e3b5baa1126811c2cf92052606c414c1745` |

The worker and server candidates that carry the field are separate from the serving release at publication. The next training evidence must record the native default, authored probability and effective constructed command configuration. A new checkpoint must face the same separately authored stopping rule. [Original trained checkpoint](2026-11-24-a1-full-width-hosted-checkpoint.md)
