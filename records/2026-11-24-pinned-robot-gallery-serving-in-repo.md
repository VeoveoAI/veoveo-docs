# Pinned robot galleries in the released Repo App

Repo Files now opens a library revision and subfolder from a native App link. Rozgo and Alex independently received four Unitree folders with whole-robot covers and one Deep Robotics folder with its Lite3 cover. The root returned OpenCourt, Pillars, robots, scenes and README.md. [Unitree robot gallery](https://veoveo.bioma.ai/apps/repo/activity?view=files&repository=11f87ec3020fba766819ac5e44e1f8e8&revision=708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9&branch=%40708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9&path=robots%2Funitree) · [Lite3 gallery](https://veoveo.bioma.ai/apps/repo/activity?view=files&repository=11f87ec3020fba766819ac5e44e1f8e8&revision=708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9&branch=%40708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9&path=robots%2Fdeeprobotics)

GPT-6.1 Sol added pinned Files entry and gallery initialization to Repo. GPT-6 Luna built its exact 47-file source on Mac and Linux. Both native check stages passed 34 tests. The Linux image check ended at 10:55:09 UTC with digest `a15f6d801b5c71bdbd297b6b379caa3da5fc44ef70753a5fb69b06bf93c5aee9`. An earlier source transfer included macOS resource-fork files. The manifest check stopped that transfer before building. Repacking just the 47 original regular files verified every source digest. Six Hub and Repo navigation fixtures passed in 53 ms.

Luna published from Rozgo’s Computer to Repo `c7c5e155fc4d9a5db739a60d51b2ac5a` on main. The five changed paths were the two Cargo files, the owning design, the Repo viewer and the gallery adapter. This included the separately reviewed URL dependency update to 2.5.9. All 47 files matched on fresh Lore readback. Factory reported applied and serving `90655edead2bb688d263496499fd278490aad6c0259afe429135a44b597b468e`, parent `22cfb7191b8a24e94cdec1676eef5e3263ee6c43850512212f00baea59a6b116`, ready sandbox and no reported failure. The source manifest SHA-256 was `53f15e4dc4c5945c09b7bc5717085b30150469a8951b6dce19fd4cca3fadbe35`.

GPT-6 Astra read the deployed `ui://repo/activity` through each user’s Computer. Both received 96,132 bytes with SHA-256 `c255bdf36a442d80fb68b0c25855d00352f7b277e11863ded05ee19adc830e30`. The probe ran the exact installed viewer and gallery adapter with a simulated host notification and DOM. It issued real `repo__browse` calls under each grant. Delivering the pinned Files request before client initialization made both the navigation and the gallery’s initial read use the same folder and revision. All six reads per person went to Files. Direct checks took 4.751 s and 4.766 s. The earlier check immediately after roll-out received the file names and cover references before cached picture bytes were available.

| Whole robot cover | Bytes received by each account |
| --- | ---: |
| Unitree A1 | 12,914 |
| Unitree G1 | 10,660 |
| Unitree Go2 | 12,750 |
| Unitree Go2W | 13,042 |
| Deep Robotics Lite3 | 13,240 |

All five picture hashes matched between accounts. These are source-model galleries. G1’s link proves source availability. The Simulation component still needs to emit the new Files link from its run and project views. The most recent signed-in Chrome qualification predates this Repo release. [Previous default of the Simulation library button](2026-11-24-simulation-library-link-opens-empty-activity.md)
