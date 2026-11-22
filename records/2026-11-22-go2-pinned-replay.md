# Replaying a completed hosted mission after main moved

The owner's Computer submitted the first report's actual `replay.arguments`
to `sim__run` after `main` advanced from `4f951d7d…` to `554a49b5…`.
The server still served native revision `11b2a50b…`. This run used the Rust
adapter, Rhai, native Axionomy store and the RTX 4090. The earlier sandbox
restart also made it a new server process.

| Measurement | Original Task | Replay Task |
|---|---|---|
| Invocation | `01a200a2-4a65-7443-b5d7-f8a42ba2362e` | `01a200af-b412-76f2-9429-d13c63a8a919` |
| Report Artifact | `01a200a3-959d-7231-8758-aac768bb00a7` | `01a200b0-fadb-79a0-ab2e-4feadf69914e` |
| Report bytes | 21,996 | 21,996 |
| Report SHA-256 | `85203e57f721056375192fda9aa2b37ad3b910547561a4d3f5cff6756882cd21` | `e19bdd8775d7ce46bb6fec6bb046e808aad71f9fe7a8975276ee897fcfb9d4cd` |
| Semantic snapshot bytes | 143,360 | 110,592 |
| Native mission history | Six transitions | Six transitions |
| Visited balances, A / B / dock | 1 / 1 / 1 | 1 / 1 / 1 |
| Observed physics steps, A / B / dock | 1,296 / 1,508 / 1,976 | 1,296 / 1,508 / 1,976 |

GPT-6 Astra compared the entire input objects, including source revisions,
mount, paths, byte counts, native addresses, SHA-256 values, controller,
executable identities and replay constraints. They matched. Both invocations
met the physical tolerances independently. The two Tasks published distinct
reports, worker logs and semantic snapshots. Native `Engine::reach` recovered
the six transitions and 4,780-step balance from each retained store.
These measurements establish replay for these pinned inputs on this device.
[Initial hosted mission and station measurements](2026-11-22-go2-hosted-first-mission.md)
