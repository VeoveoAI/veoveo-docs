# A1 and Go2 in the same Open Court project

Bioma published a simulation definition that selects a Unitree A1 for Red and a Unitree Go2 for Blue. The Open Court stage, team overlay and Axionomy game rules come from the same project as the existing Go2 and Go2W pairing. The new definition uses four seeds, 17, 27183, 31415 and 16180. [Open A1 and Go2 in Simulation](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e&scenario=scenarios%2Ftag-a1-go2.json)

Each robot has an ordinary simulation for evaluating a controller. A paired run requires a readable passing motion report for each selected model and checkpoint on the paired worker image. A1’s earlier evaluations document the physical performance of its trained checkpoint on their own worker and model revision. A filmed match between A1 and Go2 on the new definition remains to be qualified. [A1 walking and stopping](2026-11-24-a1-standing-controller-in-open-court.md)

## Source publication

GPT-6.1 Sol prepared the scenario, GPT-6 Astra reviewed the role assignments and project design, and GPT-6 Luna published it through Rozgo’s Computer. Native Lore created the `a1-go2-open-court` branch in repository `fe56854e227c8a2d4c0f3c98d24cda59` from `b54b62eba836ab8e1a32a56158db65d3a20e33f1e6c98e3fdeb34efa73af9d27`. Publication and a fresh immutable readback took 2.646 s. The child revision is `16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e`. Of 44 project-owned files, the delta adds `scenarios/tag-a1-go2.json` and updates `DESIGN.md`. The scenario is SHA-256 `8287778624334ee46cb5b4c0ee8ac9a9db4d70a02b824438a5f4035330ac98b6`. [Read the exact definition](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e/scenarios/tag-a1-go2.json)

The fixed `library` link resolves to repository `11f87ec3020fba766819ac5e44e1f8e8` at `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`. Red selects `robots/unitree/a1_description/urdf/a1.urdf`, and Blue selects `robots/unitree/go2_description/urdf/go2_description.urdf`. Their ordinary evaluation routes in the project are `scenarios/locomotion-a1.json` and `scenarios/locomotion.json`, respectively. [Inspect the pinned A1 model](https://veoveo.bioma.ai/view/artifact/01a20d50-4e6c-7213-bbd2-76b1f8d3fdb1/a1-source-model.usdz)

## What each account could open

Luna used Rozgo’s and Alex’s Computers independently. Each cloned the immutable revision, checked all 44 project-owned file hashes and the linked model packages, then called `sim__inspect_scenario` through the installed Hub SDK. The Simulation response took 15.445 s for Rozgo and 15.978 s for Alex. Both responses contained the following selections, the court thumbnail and nine governing Axionomy/Rhai files for each participant.

| Participant | Model in Simulation | URDF SHA-256 | Media returned |
|---|---|---|---|
| Red | Unitree A1 | `a189238b1e1282e7df9125d8406c5457f4365be7712f1fa8c05271f70b08cb60` | Portrait and 3D model link |
| Blue | Unitree Go2 | `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3` | Portrait and 3D model link |

Both roles resolved the same project stage, SHA-256 `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`. These checks exercise the hosted Simulation service and the two real grants. A visual check of this specific pairing in signed-in Chrome is outstanding.
