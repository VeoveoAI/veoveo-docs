# The shared arena geometry is present and both team galleries lose it at the link

GPT-6 Astra used each person's own Computer on November 24 before the Hub and USD linked-stage rollout. Both callers read the exact same two shared stages and their native JPEGs. Across 24 project selections, the gallery listed the roots every time. Every project stage returned zero composed prims and no JPEG. The missing path named the shared library sublayer in every case. [USD scenes in Hub](https://veoveo.bioma.ai/apps/usd/scenes) · [Earlier signed-in gallery observation](2026-11-24-both-team-arena-previews.md)

The probe checked the Computer and caller identity, used `usd__list_scenes` for each project selector, called `usd__inspect_stage` and then `usd__thumbnail` at size `small`. It checked the JPEG marker, dimensions, terminal marker, byte length and SHA-256 in that person's Computer. Both accounts returned the following controls at library revision `821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370`.

| Pinned shared stage | USD bytes | Prims | Cubes | 480 × 270 JPEG bytes | JPEG SHA-256 |
|---|---:|---:|---:|---:|---|
| Open Court | 3,748 | 14 | 8 | 7,628 | `7a854a40d445b53bee7b4a2713b7ddbbdd47c6222a60ef8b92c4266fbc4617c6` |
| Pillars | 5,338 | 18 | 12 | 7,889 | `0f4ddcdc43869ae798642f174bf3e0c7b8728b48dc52e9f037675a6f3b73ffd5` |

Each person selected both `bioma-robot-wars` and `alex-robot-wars`, both arenas, and three source selectors per project. These were `main`, `paired-trial-library-provenance` and the absolute revision of the completed match. Bioma's revision was `151d44f5f1e70b9a6f55d417d32a1949691bddbf12dc6c59d6d49126ff283e06`. Alex's was `ed643d002ce103a1044676a4804d82c32c462b91a437c491ec1e2615a90f6eaf`. The Open Court report read 516 bytes from the root and team layer and listed `library/OpenCourt/OpenCourt.usda` as missing. Pillars read 512 bytes and listed `library/Pillars/Pillars.usda` as missing. Both source layers in the reports were present, and the two stage root addresses agreed across selectors within each project. The named revisions are those used in the [same-arena fork comparison](2026-11-24-same-court-strategy-fork.md).

| Caller | Listed team stages | Complete stages with picture | Inspect time | Thumbnail time |
|---|---:|---:|---:|---:|
| Rozgo | 12 of 12 | 0 of 12 | 594–649 ms | 471–1,641 ms |
| Alex | 12 of 12 | 0 of 12 | 578–688 ms | 472–2,302 ms |

All tool operations terminated normally. The source and image controls narrow the fault to resolving the project composition. The post-rollout test must recover the library geometry, retain the project overlay and return a picture through each caller's grant. The native viewport and the Simulation App's selected environment still require signed-in browser checks. Scripts and per-caller JSON measurements on the reference box are in `~/k3s-builds/robot-wars/{bioma,alex}-gallery-before-20261124.sh{,.log}`.
