# First hosted Go2 walk on the paired simulation release

Bioma's Go2 completed stand, forward, turn and stop in Open Court on the same GPU image that runs the paired trials. Its four observations cover 1,000, 600, 400 and 1,000 physics steps, respectively, or 15 simulated seconds in total. The hosted call took 152.772 wall seconds. [Open the walking run](https://sim.apps.veoveo.bioma.ai/review/01a20bb0-fa6d-7f01-8a5b-86b4bd3916b6)

| Input or output | Recorded identity |
| --- | --- |
| Bioma project | `fe56854e227c8a2d4c0f3c98d24cda59` at `5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2` |
| Controller SHA-256 | `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` |
| GPU image SHA-256 | `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c` |
| Task | `01a20baf-1f80-7f41-a486-d038c4862582` |
| Report SHA-256 | `987bd3514834647f1d1eb0db6f8193c4576701ef4f442cf9097e3802a00e2369` |
| Camera MP4 | `01a20bb0-e523-7b51-be8d-4004394d5d5c`, 4,151,487 bytes |
| Frame map | `01a20bb0-f71e-7052-bc4e-78f0b44e5402`, 164,335 bytes |
| Axionomy snapshot | `01a20bb0-de6f-73d1-9b08-b3ccc0834265`, 143,360 bytes, head `run-e7538679e25332920000000000000007:8` |

GPT-6.1 Sol implemented the service and trial viewer. GPT-6 Luna ran the component checks and published the reviewed 28-path change after GPT-6 Astra corrected the deployment's starting revision to the one Factory actually served. The resulting native Lore revision was `7c39632d0dcbbba621c3ad1f067a77ba506b189b73ed55f195f0de31772833b0`. Factory reported it listening. Rozgo's and Alex's Computers each listed the new participant and trial arguments and read the same 373,452-byte App resource, SHA-256 `9ae5a4e0eeaea30b3e54dc70cd89fd0ca07219da319d89b5569fa774b6147dee`. Listing tools and reading the resource took 652 and 518 ms for Rozgo, and 560 and 507 ms for Alex. [Simulation source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/9dadc587c37a84148da4c5d317215d929fff249d)

The match preflight then found `manifestMatchesPackage=false` in the walking report. That pinned library contains the Go2 URDF, seven meshes and two license files. It lacks the provenance file that identifies the complete model package. The walking result stands. A scored hosted game still requires project pins with verified model provenance, fresh qualifying runs on those pins and a real batch with its own scores, videos and histories. The earlier eight camera recordings came from the [worker checks in both arenas](2026-11-24-native-worker-both-seeded-arenas.md).

## Go2W controller candidate

Luna imported an external Go2W inference controller through Rozgo's Artifact service and independently downloaded it. The original TorchScript and the reloaded eight-layer-parameter export produced identical values across 243 test observations and 3,888 action values. These inputs check inference equivalence. The platform records no walking result for this candidate in this check. The conversion initialized the unused stochastic standard deviation to one. It imported the eight affine tensors used for deterministic inference. [Pinned upstream controller and configuration](https://github.com/fan-ziqi/rl_sar/tree/376d42c9b128f963ab08579762d5a216a976ce39/policy/go2w/robot_lab)

The upstream file was 796,120 bytes, SHA-256 `eda0c490dfc75428fb6706d50924ebe2a91fca40ef21fae8747565699c81a2ac`. The imported Artifact `01a20bb5-8c82-7892-9fff-6ef43fd9fdc5` was 787,209 bytes, SHA-256 `e7cdb8f0db9da2147ef42eeb7284d2933edf1fdf0770b390ec751c25e832cc5a`. Import and digest-checked readback took 2.032 s. Hosted training and a held-out walking run are separate outstanding checks for Go2W. [Training admission investigation](2026-11-24-go2w-source-admission.md)
