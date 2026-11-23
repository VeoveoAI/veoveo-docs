# Inspecting the hosted Go2 mission in Axionomy

[Inspect the original mission history](https://veoveo.bioma.ai/view/artifact/01a209d6-3d04-7401-b00a-c9f78d8f7690/go2-native-history.html) · [Open the updated mission guide](https://veoveo.bioma.ai/view/artifact/01a209d6-4d59-7903-a03c-0f8077ba6e88/go2-inspection.html)

The successful hosted Task `01a200df-43cb-7101-a4e7-3f95ff7d866f` saved its
native Axionomy database. The guide now opens an interactive read-only view of
that database. The film available in the guide came from the separately recorded
physics worker execution.

## What the recorded decisions show

| Step | Native exchange | Ledger effect |
|---:|---|---|
| 0 | Initial state | The mission holds one `active` and one `ready/a`. |
| 1 | `request/a` | Consumes `ready/a` and produces `pending/a`. |
| 2 | `observe/a/arrived` | Records the visit and 1,296 steps. Produces `ready/b`. |
| 3 | `request/b` | Consumes `ready/b` and produces `pending/b`. |
| 4 | `observe/b/arrived` | Records the visit and 1,508 more steps. Produces `ready/dock`. |
| 5 | `request/dock` | Consumes `ready/dock` and produces `pending/dock`. |
| 6 | `observe/dock/arrived` | Records the dock visit and 1,976 more steps. Consumes `active` and produces `completed`. |

The native histories response contains the start point and six successive child
segments. These form one path. The live ref ends at
`run-2c82540172d43f970000000000000005:6`. The terminal mission account holds
one visit for each destination, one completion and 4,780 physics steps. Each
request records the law Rhai selected. Each arrival records the exchange that
accepted the worker's observation. Physical poses and speeds are in the Task report.

## Sources and checks

The Bioma owner's grant fetched the original 143,360-byte semantic export in
1.99 seconds and the 22,054-byte report in 0.94 seconds. Both matched the
retained files byte for byte. The export SHA-256 is
`e71dbee5fd077bafdd464a88a3114d6da50252a56773e96953844585f1ad2d12`. The
report SHA-256 is
`3ff58ddae4e10226dc7bd94fd5e3281669eb3509c0ed5cdf507d9cf6e8a80dc2`.
Axionomy opened a working copy because its native storage engine writes to an
opened store. The original export retains its hash.
[Native database](https://veoveo.bioma.ai/view/artifact/01a200e0-8c2f-7320-a30e-9e54195c2e48/simulation-01a200df-43cb-7101-a4e7-3f95ff7d866f-semantic.redb)
· [Hosted Task report](https://veoveo.bioma.ai/view/artifact/01a200e0-9427-7f13-b430-2d9d7cbd2b38/simulation-01a200df-43cb-7101-a4e7-3f95ff7d866f-report.json).

GPT-6 Luna used Axionomy's native Studio API to read the package, history
segments, point document and balances. GPT-6.1 Sol assembled the private
portable view from native Studio components and those responses. Each step
and exchange receipt comes from the stored run.

| Private Veoveo Artifact | Bytes | SHA-256 |
|---|---:|---|
| History viewer | 335,004 | `afedd3914fda9e2f164e75bc796815456fefd67f69aa9972a949a013a1d00635` |
| Updated guide | 58,866 | `473f4ed0bf75fc9e01f214d6e51515ed49349588052b07111c0859c88dfe7cf1` |

GPT-6 Astra checked both interfaces in the owner’s Chrome. Full Axionomy Studio
reported a native engine and showed step 2 of the live ref with its exchange
and before/after account balances. The hosted guide opened the private viewer
at the same arrival. Clicking the dock point showed completion and 4,780 steps.
Clicking the dock visit opened its native asset inspector. The portable viewer
uses the same empty format map as Studio for packages that omit quantity
formatting. The first browser check exposed that missing default.

Studio components came from Axionomy revision
`3c63b67fd97f8e2a6464cec37121be2cde3d11e6`. The hosted mission used
`fb91e1cc677582eaaf8203a90fdfb424e4ba1d54`. The portable artifact embeds
the native responses for this one run. Starting a new hosted mission still
requires the existing `sim__run` MCP tool.
