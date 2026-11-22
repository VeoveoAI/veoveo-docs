# Go2 inspection release on the Bioma reference installation

## Release and executables

GPT-6 Astra coordinated the release and inspected the reports in the owner's
signed-in Chrome. GPT-6.1 Sol implemented the Rust server and private Python
worker. GPT-6 Luna ran the build, component checks and deployed cancellation
and failure probes. The measurements below use native Hub Tasks, the RTX 4090,
the actual trained controller and the retained Artifact bytes.

| Input | Identity |
|---|---|
| Bioma inspection project | `c73f861c4f9c928fb9d7a53eaa5d9f20@37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19` |
| Nontracking Lore mount at `library/` | `11f87ec3020fba766819ac5e44e1f8e8@b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`, source path `/` |
| Shared Go2 controller | Artifact `01a2007c-8e98-7e70-8987-54a2e077efa4`, 4,566,197 bytes, SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` |
| Simulation server | [Git source d169fb7](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/d169fb7e6098f2d4c82a43b21c2c27670d2bee77). Native factory repository `c5115e2706a42636c7bf5461be4d9b20@4762719888cc6d6e79ccf7b7d461d9d22b87aad5db362e06e23c4237a069ef5c` |
| Private worker | [Git source 5e89068](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/5e8906802df27f209e0ff38524f1acd6070337bc). Runtime manifest `sha256:853cadb623021188bb6a65f44001c7f600c3b80d5ecb8cc8ec1de42ceda701f3` |
| Runtime dependencies | Isaac Lab 3.0.0 tag `e3f7d9ff…`; robot_lab 3 `26acb225…`; Newton 1.6.1, SolverMuJoCo on CUDA, MuJoCo Warp 3.12.0, Warp 1.17.0; Axionomy `fb91e1cc677582eaaf8203a90fdfb424e4ba1d54` |

The final frozen Rust source passed formatting, locked checks across all
features and targets, 38 library tests, ten native mission-fixture tests and
Clippy with warnings denied in 13 seconds. The fixtures cover process,
retention and semantic behavior using synthetic observations. The private
worker passed 14 Python tests at the runtime release. Factory Console reported
the new native source as both applied and serving at 01:18:30 UTC.

## Deployed Task outcomes

| Scenario | Observed outcome | Native report, bytes and SHA-256 |
|---|---|---|
| Owner, main | A, B and dock arrived in 1,296, 1,508 and 1,976 steps. | [01a200d8-9fe5-78c0-a73b-26795b82e05a](https://veoveo.bioma.ai/view/artifact/01a200d8-9fe5-78c0-a73b-26795b82e05a/simulation-01a200d7-4d46-7d92-8226-f3268683649b-report.json), 22,054 bytes, `275a3a9704a4fe208ee233e30003c4298ed988391407843ade902fa474424e69` |
| Replay after the head moved | Same three independently observed arrivals. | [01a200db-1afb-7f93-83a0-b05b83558f06](https://veoveo.bioma.ai/view/artifact/01a200db-1afb-7f93-83a0-b05b83558f06/simulation-01a200d9-7c02-7011-8d6c-f83f3400715f-report.json), 22,054 bytes, `1079034659f07e5a6e3b96ca53e9229cfe722ce1c7353a23867c884862a03f8f` |
| Active owner cancellation | A arrived. B cancelled after 1,249 steps, at 0.288522 m from target. Dock never dispatched. | [01a200d7-178c-7bd3-ba59-843c976adc0f](https://veoveo.bioma.ai/view/artifact/01a200d7-178c-7bd3-ba59-843c976adc0f/simulation-01a200d5-ccc2-7931-97ed-959b11e638dd-report.json), 21,358 bytes, `e8322121b0d4e3eade3a1b1072a5434758508a5948310990de8fd853d0ef987f` |
| A-leg budget of 200 | A timed out at 1.678379 m. No B or dock dispatch. | [01a200d9-d63b-72f2-b488-12874042be80](https://veoveo.bioma.ai/view/artifact/01a200d9-d63b-72f2-b488-12874042be80/simulation-01a200d8-40c5-7b33-99e1-90596f9ea410-report.json), 20,665 bytes, `748a78b8904862c92db4ca664cf0b2811674d0446dca179dd1410c033cdcb1c0` |

The owner’s Computer first established its identity, called `sim__run` and
downloaded the report, semantic snapshot and worker log under the owner’s
grant. The first Task call took 97.450 s and the replay took 116.414 s. These
times include caller admission and Task completion. Each represents 23.9 s
of simulation at a 5 ms physics step. The three measured target distances
were 0.239, 0.241 and 0.238 m. Speeds were 0.063, 0.070 and 0.035 m/s, with
201 stable samples at every stop.

Between the two submissions the Bioma team added the runnable mission example
to the project's README and pushed main to
`4a622e264ac1d98120d7f3af6ea7548c65a6ce3a55ad4722e6693d28dde09d74`.
The owner submitted the first report's entire `replay.arguments` unchanged.
Both Tasks identified the same 24 files (25,985,612 bytes), original project,
linked library, controller, native server and runtime. Both private snapshots
reopened in Axionomy at the reported point with six transitions, 4,780 steps
and A/B/dock balances of 1/1/1. The independently created store files have
different byte identities. This qualifies the physical tolerances and exact
input identity on this GPU.

## Failure, cancellation and authority

The bounded scenario pinned project revision
`81f3f7175e255f296de979dcb6cee58f23075bf072616b246ec147e37a8ebbd9`.
Its native Task ended `failed` with `mission_failed` after 104.905 s from
creation. Its semantic Artifact measured 143,360 bytes. The independent native
read found two transitions, 200 observed steps and zero visits. The worker
exited successfully.

The owner’s active cancellation used native `tasks/cancel` during the movement
to B. The server dispatched B at 01:20:18.844 UTC, observed cancellation at
01:20:19.884, accepted the partial B observation at 01:20:19.895 and reaped
the owned worker at 01:20:23.481. The Task was terminal at 01:20:23.529.
The original Task lost its delegated authority when stopped. The inbound
owner request retained the evidence. Repeating cancellation left exactly one
native report, one semantic snapshot and one worker log by exact name.
The snapshot (143,360 bytes, SHA-256
`c59f1b7f6bc8814809994b0e9d48194f36d354b87d51cf440859fac15c8249f2`)
reopened with four transitions, 2,545 steps and A/B/dock balances of 1/0/0.
The 14,658-byte diagnostic log, report and snapshot were private Artifacts.
Chrome displayed the actual cancelled observation and worker cleanup details.
The worker contract measures the owned child; it has no descendant census.

The second principal verified the same 4,566,197 controller bytes, then issued
the same pinned mission request. Admission refused it in 786 ms because the
principal lacked the library grant. The caller saw the generic input-unavailable
error and received no Task handle. When given the owner's actual opaque Task handle,
the second person's own Computer received JSON-RPC -32602, `unknown task id`,
from both native `tasks/get` and `tasks/cancel`. Neither response disclosed
the Task's status or an Artifact locator.

The first-second stand criterion at airborne spawn failed on this controller.
It acquired a sustained stand by step 287 (1.435 s). Measurements apply to this
flat composed scene and this trained controller. [Controller and physical gates](2026-11-22-go2-physical-mission.md)
· [Earlier cancellation and revocation evidence](2026-11-22-go2-owned-worker-and-cancel-authority.md)
