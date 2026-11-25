# Two teams ran their models on one simulation worker

Bioma’s Go2 reached station A after 1,296 physics steps, B after 2,804 and the dock after 4,780. Alex’s survey robot finished a 3,000-step stand, forward, turn and stop mission. Its reported chassis position changed from (−0.004, −0.002, 0.320) m to (1.388, 0.093, 0.317) m. Both teams submitted ordinary Tasks through their own Computers. Both reports identify worker manifest `sha256:f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203` and the same serving revision. [Warehouse replay](https://sim.apps.veoveo.bioma.ai/review/01a21095-3a95-7853-84f8-5131aa28b04e) · [Alex’s survey replay](https://sim.apps.veoveo.bioma.ai/review/01a210a2-1f6f-7002-aab3-0faea7211570)

## Release and caller inputs

GPT-6 Astra reconciled the published Git, Lore and OCI sources, recovered the Go2 learner’s saved configuration and reviewed the implementation. GPT-6.1 Sol implemented the contracts, viewer and project sources. GPT-6 Luna built the releases, ran the component suites, submitted the native Tasks and retrieved the original Artifact bytes through each caller’s existing grant. The hosted service runs from Lore `c5115e2706a42636c7bf5461be4d9b20@a51e4c8baf809aa5731a1a6d8b2ef3a365d3ee8b7ec5aaec4ec09d293e8aa5ed`, on `dev/rozgo/native-rhai-sealed-inference`. The two Computers selected this branch. The installation’s default branch retained its existing scenarios. The corresponding private Git service tree is `a6659b3a86768f80a23467d222ff20f219cd5b03`. [Buildable service](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/413e3747db47c5aaf7f4235f0e174c223312116e) · [Buildable GPU worker](https://github.com/VeoveoAI/veoveo-runtime-sim/tree/a356e679f422e1f7bf8a821b3416572e66354976)

| Input | Bioma Warehouse | Alex survey |
|---|---|---|
| Caller principal | `624e4793-e783-43c6-af47-4be53d7b9b92` | `c7a5b0f8-6de0-44ea-b5fe-4d2ffb1c2a0a` |
| Computer | `01a16a8c-8de3-7153-afd6-cb2611105c4f` | `01a176b7-e6cb-7872-9ba6-3d3fc5e5942a` |
| Project | `c73f861c4f9c928fb9d7a53eaa5d9f20@27543d93bb861c125ddfdf18e3e626c328a251d9151451810082542479c91935` | `55a164b326fc0d5b8c26158eb91a863c@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c` |
| Library revision in project | `b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e` | `821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370` |
| Scenario | `scenarios/go2-inspection.rhai` | `scenarios/survey-go2.rhai` |
| URDF SHA-256 | `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3` | `f1919cf4e100dc4e6a012625e1622fb10ed5596e101358330ce571805b13601a` |
| Invocation recorded in report | `01a21093-a220-78f0-94ab-bbdf68fe987c` | `01a2109f-7203-77a2-b836-1456a74609b1` |
| Report Artifact | `01a21095-3a95-7853-84f8-5131aa28b04e` | `01a210a2-1f6f-7002-aab3-0faea7211570` |
| Task call / complete dispatch script | 116.055 s / 129.947 s | 228.597 s / 243.594 s |
| Final native observation point | `run-e9dbe3dfa11b31140000000000000005:6` | `run-4c52a6f75f933b1b0000000000000007:8` |

The original Go2 checkpoint `01a2007c-8e98-7e70-8987-54a2e077efa4` contains 4,566,197 bytes, SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. Both Computers could already read it. Its independently authored interface companion has SHA-256 `ea487de823a5dd8ed978c1be9d8f8fc07376e1a227bfe05159998b197a2ecba7`. A separate A1 controller considered for the survey was private to its producer. Alex’s Artifact service returned “no such artifact” for it. The qualification therefore used the existing Go2 controller for both robots and required no change to an Artifact grant. [Checkpoint and saved learner parameters](2026-11-25-simulation-baseline-source-and-go2-controller.md) · [A1 producer and candidate inputs](2026-11-25-survey-controller-and-worker-image.md)

Alex’s 28,361-byte URDF defines `alex_survey_go2`, a new package with the original twelve actuated joints and seven referenced meshes. It adds visual geometry, collision and inertia for a 0.12 kg survey housing measuring 0.12 × 0.08 × 0.05 m. A fixed joint mounts it at (0.06, 0, 0.09) m in the base frame. The diagonal moments are (0.000089, 0.000169, 0.000208) kg·m². This exact model was absent from the original worker’s four model digests. In the positive Task its source manifest and admitted package matched. [Pinned survey URDF](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@e732d1670e0b11482b0acaa575e1d61b6875d650d3c7137c1b4f150b34afa64c/robots/alex_survey_go2_description/urdf/alex_survey_go2.urdf) · [Original worker binding](https://github.com/VeoveoAI/veoveo-runtime-sim/blob/ded1a1c1322ea5b6492b90bdcfc79f8f46451074/veoveo_runtime_sim/bindings.py)

## Original Artifact readback

Luna read each report using `sim__inspect_run`, obtained caller-bound downloads through `artifact__create_download`, and compared byte counts and SHA-256. The semantic history API returned the digest and byte count of the native snapshot. The independently downloaded snapshot matched both in each run.

| Run | Product | Artifact | Bytes | SHA-256 |
|---|---|---|---:|---|
| Warehouse | report | `01a21095-3a95-7853-84f8-5131aa28b04e` | 37,450 | `daa44666a3a9c777ab3f9edf48f3082daa5b51d252586769c33eb4dcb62e71b2` |
| Warehouse | semanticSnapshot | `01a21095-1120-78b0-95d9-ba032ce7a84b` | 143,360 | `d5b4e707ea81644dd182b8fa69808fae9e8eb1b31236515b2fe1f1281fd5066f` |
| Warehouse | frameTimeMap | `01a21095-3627-75d3-9641-c28687db5d92` | 259,267 | `5a4592c362a390c39f12935f37940a52769ed985385f046c9232f4cd6a63175d` |
| Warehouse | video | `01a21095-1a1c-7c32-a295-04880503bb71` | 6,674,928 | `f2b6fb6819c8343f523ab490c1d495642a71b44fc0788d06884d8cc8ad95f783` |
| Warehouse | workerLog | `01a21095-1638-73a3-bddb-3bb488fb0b4c` | 16,246 | `a4d31751952b1d54976c6666b81918045ed53f4b6b0dba805b840178978b1ee4` |
| Alex survey | report | `01a210a2-1f6f-7002-aab3-0faea7211570` | 132,727 | `13e1029dbcb756711e6f23828ef4a9ff5d96fe013a31e2834173aa1144356002` |
| Alex survey | semanticSnapshot | `01a210a1-f8fd-7fd3-9aa1-d32847466041` | 143,360 | `f1fd0fe07038dc61b2424c1504d4c10c64b9ae5fec5c15f15902ae6a876b13c7` |
| Alex survey | frameTimeMap | `01a210a2-1ac9-7761-9e4c-3d258d48d822` | 164,342 | `3ac88f4918503c362ede62e5b6dfb472b1a91d9426f0d6089e7b1f3979afde32` |
| Alex survey | video | `01a210a2-0263-7761-bab5-16789359dcc7` | 4,181,999 | `7a96249b7ca9181fe0caa17dc71fc20661dcdd48349838df0015849eb053dc7d` |
| Alex survey | workerLog | `01a210a1-fe05-7970-bc05-71acf7032a04` | 16,327 | `a187ab6085288565e97133d829bef8378098053161dcb7e3ff1fec5b56060323` |

The four survey commands contributed 1,000, 600, 400 and 1,000 physics steps. Both reports record normal worker exit after stdin closed. The Warehouse result reproduces the original arrival steps across the service and worker change. The survey result establishes compatibility for this physical variant and its existing policy. The original encoded streams and native snapshots are retained for event-aligned browser review. [Component gates and first Warehouse comparison](2026-11-25-simulation-contract-gates-and-warehouse-regression.md)
