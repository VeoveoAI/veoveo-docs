# A team-owned Open Court variation for independent trial endings

Bioma added the ordinary Lore branch `open-court-sideline`. Both Go2 robots start at Y = 4.70 m on the same 12 m by 10 m court. Their X coordinates are −3.50 m and +3.50 m. Their headings and authored mission are preserved. This variation provides a physical test of whether a trial can finish when one participant crosses the floor boundary while other trials continue. It has a readable simulation definition. No physical result is claimed for this revision. [Open the sideline definition in Simulation](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=cb78e24344be28abca44830936f1b573344520054996498142163552076e0085&scenario=scenarios%2Ftag-open-court.json)

GPT-6.1 Sol used Rozgo’s Computer and ordinary Lore branch, commit and push operations. Fresh checkout verified child `cb78e24344be28abca44830936f1b573344520054996498142163552076e0085` and direct parent `908d45637de6cad87bc74b762d1ad260eab0b10e25f9632c55be771febef051d` in 2.753 seconds. Two of 141 files changed, the project design and its root Open Court layer. The fixed library remained `11f87ec3020fba766819ac5e44e1f8e8@708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9`. All 11 previous branch heads still pointed at their previous revisions. [Changed project stage](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@cb78e24344be28abca44830936f1b573344520054996498142163552076e0085/open-court.usda)

Native `usdcat` flattened the before and after Open Court and Pillars compositions. After disregarding the generated source-location comment, only the two Open Court spawn translations differed. The Pillars composition matched byte for byte. The nine-file mission package manifest SHA-256 was `099884ca3a72c8991d05d1f8fb9f5a8ff0db3eb21a127d57d1e4cd891efadb67`. The project stage SHA-256 was `3e4c64188ce00987887c75cfba183123a8ec2c7f11656e8549e5a041e990e45a`.

GPT-6 Astra used `sim__list_projects`, `sim__inspect_scenario` and `usd__inspect_stage` independently through both Computers. Each returned both Go2 portraits, the arena picture, nine governing files per role, 14 stage prims and eight cubes. The shared Open Court, team overlay and project root totaled 4,485 bytes with zero missing layers.

| Caller | Resolve project branch | Open scenario | Inspect USD |
| --- | ---: | ---: | ---: |
| Rozgo | 1.429 s | 17.158 s | 0.770 s |
| Alex | 1.389 s | 17.733 s | 0.763 s |

A scored GPU run must still establish which seeds cross the boundary and whether camera and history stop at each individual trial’s last tick.
