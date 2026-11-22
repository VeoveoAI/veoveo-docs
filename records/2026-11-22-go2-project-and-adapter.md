# Bioma's composed project and mission adapter

On November 22, GPT-6 Astra coordinated the native project and access checks.
GPT-6.1 Sol implemented the simulation adapter and GPT-6 Luna ran Linux builds and
GPU probes on `rozgo-sim-pc`. Times in the tool logs are UTC.

## The project and its owners

Bioma's Computer pushed the project to Lore repository
`c73f861c4f9c928fb9d7a53eaa5d9f20` at revision
`4f951d7d73d05fa229d1ae6fd10b1e939aa11d9e6b372f283fcd451733ce5a05`.
The native `bioma-sim-inspection` group, ID `4761fa039c62ad12f37afb8e52c4640f`,
holds the owner grant on the project. Its initial group owner is `rozgo@bioma.ai`.
The group has no grant on the linked library. Alex's second principal holds a
reader grant on the project. Each repository keeps an independent access list.
Group creation, project grant and library access inspection took 2.823 seconds.
[Native ownership result](../../.tmp/qualification-2026-11-22-sim/team-owner.log)

A fresh native checkout exported 24 files totaling 25,985,176 bytes. The shared
Go2 and warehouse come from library `11f87ec3020fba766819ac5e44e1f8e8` at
`b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`.
OpenUSD composed `scene.usda`, `overlays/inspection.usda` and
`library/scenes/warehouse/base.usda` in descending strength. The team overlay
set the collision floor's color to approximately (0.32, 0.38, 0.42). Its
world-space waypoint transforms gave A at (2, 0, 0), B at (2, 2, 0) and dock
at (0, 0, 0) meters. The scenario binds those prims by path.
[Exact checkout and USD measurements](../../.tmp/qualification-2026-11-22-sim/frozen-export-stage-workspace.log)

An additional native qualification branch mounts just `scenes/warehouse` at
`samples/warehouse`. Lore identified source node 5 and kept the library revision
fixed. The first mission uses the original root mount. A separate budget branch
at `81f3f7175e255f296de979dcb6cee58f23075bf072616b246ec147e37a8ebbd9`
limits each navigation request to 200 physics steps for the hosted failure probe.
[Native subtree evidence](../../.tmp/qualification-2026-11-22-sim/subtree.log)

## Controller candidate and component checks

Native RSL-RL resumed from iteration 1499 for 5,000 additional iterations on
1,024 Go2 environments, seed 17, in 1,736.35 seconds. Artifact accepted the
resulting `model_6498.pt` as `01a2007c-8e98-7e70-8987-54a2e077efa4`.
A signed download returned 4,566,197 bytes with SHA-256
`82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`.
Creation, transfer, completion and verified readback took 6.077 seconds. Training
and byte identity alone do not establish locomotion performance.
[Artifact timings and identity](../../.tmp/qualification-2026-11-22-sim/controller-6498-artifact.log)

The simulation server passed 14 Rust tests and 10 Bioma mission-fixture tests.
Formatting, all-feature/all-target checks and Clippy with warnings denied passed.
The cooperative-cancellation transport test exposed a decimal decoding error
under Axionomy's arbitrary-precision JSON feature. The corrected decoder accepts
Python decimal and exponent forms for real coordinates and preserves strict
message shapes. Semantic fixtures use synthetic measurements. The Python
component suite at runtime revision `742e27dc` passed 13 tests in 0.141 seconds
with native OpenUSD available.
[Rust results](../../.tmp/qualification-2026-11-22-sim/adapter.log) · [Python results](../../.tmp/qualification-2026-11-22-sim/python.log)
