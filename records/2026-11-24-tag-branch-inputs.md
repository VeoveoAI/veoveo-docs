# The two project owners published comparable game strategies

Bioma's project and Alex's fork each have a native Lore branch named `proximity-tag-check`. They use the same round boundaries, observations and native laws. Alex's strategy chooses one additional Blue advance in the second round. Both choices are fixed in ordinary project Rhai that a reviewer with read access can inspect.

| Project owner | Parent revision | New revision | Strategy SHA-256 |
| --- | --- | --- | --- |
| Bioma | `dca0586359dd7da94951b22a7ed1f8895f9645b53de01d80975178474ee0be71` | `d93e499607be9124ee7041f0a21f0d916052ba2b3d88dff3d3b697d172d3158b` | `b69133dcfbad446b0d45a4e6eb2b793c431d41809bc91bc11a303406f326ff7d` |
| Alex | `d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed` | `50e378b93959c475c9f55ea636248139a535c53b96b235249803c592a6b1473f` | `53999bd3e4c663aed1d6733100c5a8cc380cfb472cb44dc79fb92412c413a015` |

GPT-6 Astra used Rozgo's Computer to stage the nine checked source changes. The transfer contained 6,575 bytes, SHA-256 `ffd829ed38ee9373e6f9133cb5b637919d3d3c6ecf5b658240a744b5d111489a`. A fresh checkout of the published Bioma revision matched every file. Publication and readback took two seconds inside the Computer. Alex's Computer updated its own fork's `upstream-mission` link to that exact Bioma revision and verified the branch from a fresh clone. Comparing all Rhai files in the local mission against the linked package identified precisely `scripts/tag.rhai`. [Bioma strategy](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@d93e499607be9124ee7041f0a21f0d916052ba2b3d88dff3d3b697d172d3158b/missions/tag/scripts/tag.rhai) · [Alex's strategy](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@50e378b93959c475c9f55ea636248139a535c53b96b235249803c592a6b1473f/missions/tag/scripts/tag.rhai)

These are inputs for a bounded virtual proximity-tag test. The evidence covers native source ownership, exact ancestry and the intended variation. It provides no measured game winner, physical response, occlusion result, or paired-world recording.
