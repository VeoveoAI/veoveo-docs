# Hosted worker cancellation and Artifact authority

The Bioma owner ran the inspection mission on the factory's RTX 4090 using
server source `063829bba7aab537115b4032f6b2293d63e919ae`, native deployment
`657db7c47b5e293d49d05320e1dd6ddeab79829ab54dd0357859750ce313de1b`
and runtime manifest `sha256:853cadb623021188bb6a65f44001c7f600c3b80d5ecb8cc8ec1de42ceda701f3`.
GPT-6.1 Sol implemented owned-child supervision and evidence filename extensions.
GPT-6 Luna ran the builds and native probes. GPT-6 Astra coordinated the
release, timed the active cancellation, inspected the Hub refusal and read the
successful report in the owner's signed-in Chrome.

## Owner runs and readback

| Case | Observed result | Retained report |
|---|---|---|
| Main at `554a49b5…` | A 1,296 steps, B 1,508, dock 1,976. Axionomy recorded six transitions and a visited balance of one at each station. | [22,054 bytes, SHA-256 `5704291b…`](https://veoveo.bioma.ai/view/artifact/01a200ba-1f9c-75e1-a4b9-4b1dd66e3083/simulation-01a200b8-d618-7743-9bfb-dbe32343c8a7-report.json) |
| Exact replay after main moved to `37d9b031…` | The report's replay arguments selected all 24 original input files (25,985,404 bytes), controller and executables. Independent Task, same observed steps and semantic balances. | [22,054 bytes, SHA-256 `260f5bc2…`](https://veoveo.bioma.ai/view/artifact/01a200be-2f88-7e82-9976-e0f753197d69/simulation-01a200bc-e295-7c23-90c0-aadefe6a9397-report.json) |
| A limited to 200 steps at `81f3f717…` | The Task failed with `mission_failed` after 115.635 s. A timed out 1.67838 m from its target. The retained Axionomy snapshot contained 200 steps and zero visits at all three stations. The owned worker exited successfully. | [20,665 bytes, SHA-256 `75087552…`](https://veoveo.bioma.ai/view/artifact/01a200bf-6287-7ce3-b9d1-8191f7388c2c/simulation-01a200bd-8e9f-74d3-8e15-7bec4e9039fb-report.json) |

The timeout report identifies private semantic Artifact
`01a200bf-5aa2-7163-99e9-611b839512d4` (143,360 bytes, SHA-256
`7c109d8d6f75c1ffa826e9ff56afe8aca3f3be480c39478db01dffd879e6d98b`).
The native store inspector reopened that downloaded Artifact and checked its
point. The report opened as JSON through the owner's Hub viewer. The second
principal could read the controller and parent project but lacked the linked
library permission. The same exact project input was refused before admission.

## Active cancellation

Task `gtr_pitI9Znwd2VdFURb5kGjwV6E8_YxjBx_qxENFa9zKcA`, invocation
`01a200ba-dd21-78b0-b29d-45d777e61291`. Times below are UTC on November 22.

| Time | Observation |
|---|---|
| 00:50:51.071728 | The worker had completed A in 1,296 steps and the server dispatched B. |
| 00:50:51.807431 | The native owner request changed the Task to cancelling. |
| 00:50:52.018602 | The worker observed the cancellation. |
| 00:50:52.020932 | The server accepted B's cancelled observation after 1,145 physics steps. No dock command followed. |
| 00:50:55.578268 | The owned Python child exited successfully after its input closed; the server reaped it. The sandbox process check found no remaining mission CUDA worker. |
| 00:50:55.710658 | Hub refused the Task's outbound token exchange because the originating Task had ended. |
| 00:51:02.213513 | The owner's native Task reached terminal `cancelled`. |

The owner read the three native Artifact collections by exact name. Each
contained zero records even after the timeout probe finished. The Task status
carried a collection URI, and the sandbox retained local semantic files. Neither
constituted a durable Artifact receipt. This run establishes the physical stop
and identifies the missing publication authority. Hub correctly revokes a
cancel-requested Task's ability to act for its caller.
