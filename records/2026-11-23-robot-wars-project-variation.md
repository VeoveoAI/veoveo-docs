# One changed decision in Alex’s Robot Wars fork

Alex’s Computer published a separately owned project. It selects the same robots and stages as Bioma’s original. In round two, Blue chooses to advance in Alex’s strategy and to tag in Bioma’s. Both users read the two strategy files through their own Computers. Running both strategies against one Axionomy point produced two distinct history branches.

## What to inspect

| Source | Fixed native selection |
| --- | --- |
| Bioma project | [Open Court scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@dca0586359dd7da94951b22a7ed1f8895f9645b53de01d80975178474ee0be71/scenarios/tag-open-court.json) · [Pillars scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@dca0586359dd7da94951b22a7ed1f8895f9645b53de01d80975178474ee0be71/scenarios/tag-pillars.json) · [Original Rhai strategy](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@dca0586359dd7da94951b22a7ed1f8895f9645b53de01d80975178474ee0be71/missions/tag/scripts/tag.rhai) |
| Alex’s project | [Variant Rhai strategy](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed/missions/tag/scripts/tag.rhai) · [Ontology](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed/missions/tag/ontologies/tag.rhai) |

GPT-6 Astra used the owner’s Computer to publish and freshly clone the two scenario selections, seed 17, 5 ms physics steps and policy decimation 4. Red and Blue have distinct articulation and spawn paths. Both scenarios resolve the fixed library revision `7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727`. This check read source files.

Alex’s own Computer used `console__create_repository`, checked Alex’s owner grant with `console__repository_access`, added the fixed native Lore links, committed a baseline and a variation, pushed, then cloned the variation. The baseline was `bffee2878f7db9dd862662e7ae7d6f0c047cbf3fe5e4f0ee93262938096ca4d4`. Its `upstream-mission` link names Bioma’s exact original revision and `/missions/tag`. Alex granted the Bioma reviewer reader access to the fork. The reviewer independently cloned it under their own principal, resolved the original link and read both strategies. The SHA-256 values were `e9add7f17c0c25aaefd49c49d2fbe1fe1b3a09c2ead2d2ba6fd769dc50817fc7` and `faef880debadf205f6a629b9efeaec26fd2c413fe53c628d661d816b0bca2ca5`. Eight other Rhai files, including the ontology and laws, matched byte for byte. The Computer end-to-end times were not instrumented.

## Native branch test

The local Axionomy package CLI built the captured original package, applied a common first round with two synthetic `moved` observations, then applied the second round’s Red decision. It evaluated each verified strategy from that same point in the same store. Three independent queries inspected the balances of `pending/blue/tag` and `pending/blue/advance`.

| State | Native point | Tag | Advance |
| --- | --- | ---: | ---: |
| Common parent | `run-0c38de4443cd106d0000000000000007:8` | 0 | 0 |
| Original choice | `run-0c38de4443cd106d0000000000000008:9` | 1 | 0 |
| Alex’s choice | `run-0c38de4443cd106d0000000000000009:9` | 0 | 1 |

Build, apply, query and store copy took 796 ms. The scratch snapshot contains 172,032 bytes, SHA-256 `1c7c45cab9686aa702b6fabf2c98dcee2604c5ccb58abab8645b74d1c8b4187d`. This proves a source fork, independent grants, and native semantic divergence on fixture observations. Hosted physical trials, sharing their retained reports and recordings, and comparing those results in the App remain open.
