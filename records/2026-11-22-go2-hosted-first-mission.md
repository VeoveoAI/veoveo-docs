# The first hosted Bioma inspection mission

At 00:22 UTC the owner’s Computer called `sim__run` with the Bioma project
on `main` and controller Artifact `01a2007c-8e98-7e70-8987-54a2e077efa4`.
GPT-6 Astra coordinated the probe through the native Hub SDK CLI. The call
took 96.133 s. Reading the result and both evidence members brought the total
to 98.715 s. The factory served native revision
`11b2a50bbfb544fded85bee959d6d99ec838c64e5dcfa2e9ec8b3dc6a0b610fd`.
The Task's internal invocation ID was `01a200a2-4a65-7443-b5d7-f8a42ba2362e`.

## Admission

The exact project and library revisions were
`4f951d7d73d05fa229d1ae6fd10b1e939aa11d9e6b372f283fcd451733ce5a05` and
`b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`.
The authorized closure contained 24 files and 25,985,176 bytes. The controller
added 4,566,197 bytes. Its SHA-256 was
`82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`.

Hub returned HTTP 200 for the owner's native link read in 158.7 ms, then
rechecked it during execution in 157.0 ms. The second Computer could open the
parent and independently read all the same controller bytes. On the same
project revision and mount, Hub returned HTTP 403 in 21.6 ms. Sim returned
the generic inaccessible-input response `-32602` after 1.332 s. The second
request ended before Task creation.

## What the robot and semantic engine recorded

Rhai selected the next station. The private worker stepped the simulated robot
and supplied each observation. Axionomy recorded three requests and three
outcomes. Reopening the retained native store with
`Store::from_bytes → Engine::reach` reached point
`run-9614e87e514dd1950000000000000005`, step 6. Its balances recorded
one visit to each station and 4,780 physics steps, or 23.900 simulated seconds.

| Waypoint | Steps | Distance from target | Speed at arrival | Body-up Z | Consecutive accepted ticks |
|---|---:|---:|---:|---:|---:|
| A | 1,296 | 0.23879 m | 0.06340 m/s | 0.99944 | 201 |
| B | 1,508 | 0.24097 m | 0.06987 m/s | 0.99972 | 201 |
| Dock | 1,976 | 0.23804 m | 0.03458 m/s | 0.99988 | 201 |

An independent read verified the position, speed, orientation and station
limits from the reported observations. The worker exited successfully.
The report recorded `shutdown_then_descendant_cleanup`, zero incomplete
outputs and no infrastructure error.

| Owner-readable Artifact | Bytes | SHA-256 |
|---|---:|---|
| Report `01a200a3-959d-7231-8758-aac768bb00a7` | 21,996 | `85203e57f721056375192fda9aa2b37ad3b910547561a4d3f5cff6756882cd21` |
| Semantic snapshot `01a200a3-8ce6-7d62-b4ee-76f21994d068` | 143,360 | `3caee18f955b1c62a745afe1483bb3e78e49f2f4bb27c393710cee52e7542fc2` |
| Worker log `01a200a3-91f6-7c03-aad9-75fa5b88b672` | 14,658 | `0f3eb08536517b87a33e4b47ba6b609119c7e1fa39de5143a3d5ba69fafffee0` |

The owner added the result reference to the project README, which advanced
`main` to `554a49b513ee387bfd2c1a6545b5552c0be6290667b2448e52ef8234937bc311`.
The report's replay arguments continued to select the original project revision.
The JSON bytes were inspectable through Artifact. Chrome opened the authorized
report page, where Veoveo's filename-based viewer reported that it could not
preview the extensionless file. On the same origin, Chrome rendered the native
project's `go2-inspection.json` and showed its physics configuration.
