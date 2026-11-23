# Robot Wars shared sources and first two simulations

Bioma published two USD courts, four additional robot models, and a team project
with native Axionomy packages for tag and locomotion. The project uses a fixed
native Lore link. A fresh checkout from Alex’s own Computer could read the
project and resolve the linked A1 model after the owner granted reader access
to both repositories.

## Where to inspect the sources

| Source | Native Lore identity | Evidence |
| --- | --- | --- |
| Shared robot and arena library | `11f87ec3020fba766819ac5e44e1f8e8@7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727` | Fresh checkout verified SHA-256 for all 80 added files, totaling 64,997,368 bytes. [Library README](https://veoveo.bioma.ai/view/lore/11f87ec3020fba766819ac5e44e1f8e8/@7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727/README.md) |
| Team project | `fe56854e227c8a2d4c0f3c98d24cda59@cb1606fd7df1d19f098b42ac95f2ac601fd6a29de078dd524c4755b50929b5ee` | Fresh checkout verified 22 source files plus both linked stage digests. Native link reports repository root, pinned revision, `tracking=false`. [Project](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@cb1606fd7df1d19f098b42ac95f2ac601fd6a29de078dd524c4755b50929b5ee/README.md) |
| Chassis-specific locomotion scenarios | `fe56854e227c8a2d4c0f3c98d24cda59@9eea20159770d145f2672839f1c9493a999056984f4589335c1c3d2a88fbf9d2` | Four ordinary scenarios select a robot, the composed Open Court stage and the same locomotion ontology. [A1 scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@9eea20159770d145f2672839f1c9493a999056984f4589335c1c3d2a88fbf9d2/scenarios/locomotion-a1.json) |

The original Go2 inspection project retains its previous library revision. The
newer library content is opt-in through an updated pin. Each chassis’ URDF,
referenced mesh/texture closure and license notices came from upstream. The
importer checked Git blob IDs before writing the files. Each model package
includes a SHA-256 source manifest. [Pinned robot_lab sources](https://github.com/fan-ziqi/robot_lab/tree/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/assets/data/Robots)

| Chassis | Referenced upstream files | Bytes | Files matching a manufacturer blob |
| --- | ---: | ---: | ---: |
| Unitree A1 | 7 | 9,117,690 | 6 |
| Deep Robotics Lite3 | 14 | 6,179,152 | 4 |
| Unitree Go2W | 9 | 29,907,558 | 6 |
| Unitree G1, 29 DOF | 36 | 19,717,536 | 35 |

## What ran

GPT-6 Astra used the owner’s existing Computer and native Console and Lore
commands to create the project, assign its group ownership, stage, commit,
push, and verify independent checkouts. The owner’s subject was
`624e4793-e783-43c6-af47-4be53d7b9b92`; owner Computer was
`01a16a8c-8de3-7153-afd6-cb2611105c4f`. Creating and verifying the project
and its owner grant took 5,641 ms. The group is
`039f28b195091959dd11659b2eb7bcdc`. Creating the native fixed link required
both `--pin` and `--disable-branching`. An assertion caught the initial
tracking link in the unpublished checkout.

OpenUSD flattened the project roots with the team overlay and detected one
static collider on Open Court and three on Pillars. Both stages passed
`usdchecker`; Apple's USD build also emitted duplicate connectable-schema
registration messages on one invocation. The flattened layers showed the
two overridden team pad colors. [Open Court](https://veoveo.bioma.ai/view/lore/11f87ec3020fba766819ac5e44e1f8e8/@7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727/OpenCourt/OpenCourt.usda) · [Pillars](https://veoveo.bioma.ai/view/lore/11f87ec3020fba766819ac5e44e1f8e8/@7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727/Pillars/Pillars.usda)

Native Axionomy package validation passed three semantic tests per package.
A separate scripted execution exercised 12 rounds, two choices per round,
and recorded a synthetic 8–0 score. The locomotion fixture exercised the four
commands, threshold boundaries, a late observation, fall and out-of-bounds,
and recorded 3,000 synthetic steps on its passing path. The run-open, score
and pass balances were checked in the resulting native store. These are
source and semantics checks. A GPU trial must supply the actual observations.
[Match strategy](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@cb1606fd7df1d19f098b42ac95f2ac601fd6a29de078dd524c4755b50929b5ee/missions/tag/scripts/tag.rhai) · [Locomotion strategy and criteria](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@cb1606fd7df1d19f098b42ac95f2ac601fd6a29de078dd524c4755b50929b5ee/missions/locomotion/scripts/locomotion.rhai)

The new reader grants are restricted to Alex on the shared simulation library
and team project. The earlier Go2 negative authorization probe records the
grants that existed then. At this revision Alex’s own Computer
`01a176b7-e6cb-7872-9ba6-3d3fc5e5942a`, subject
`c7a5b0f8-6de0-44ea-b5fe-4d2ffb1c2a0a`, independently cloned the pinned
project and read SHA-256 `a189238b1e1282e7df9125d8406c5457f4365be7712f1fa8c05271f70b08cb60`
for the linked A1 URDF. This probe measured source access. Artifact and Task
authorization require their own checks.
