# An owner's agent ran and inspected the Bioma mission

OpenCode in the Bioma owner's Computer ran one new mission on the qualified
factory release. The session and every recorded assistant message used
`deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`. The request supplied the exact project
revision and controller hash and asked the agent to wait for completion, inspect
the report, give the station outcomes and step count, and return the signed-in
viewer and frozen source identities. This was the final acceptance check after
the component and deployed probes. [Release, inputs and pinned replay](2026-11-22-go2-inspection-release.md)

## What the owner can inspect

The model's Task produced a private 22,054-byte report. Its SHA-256 is
`3ff58ddae4e10226dc7bd94fd5e3281669eb3509c0ed5cdf507d9cf6e8a80dc2`.
The returned viewer opened in the owner's real Chrome profile and displayed
the source pins and measured observations. [Signed-in mission report](https://veoveo.bioma.ai/view/artifact/01a200e0-9427-7f13-b430-2d9d7cbd2b38/simulation-01a200df-43cb-7101-a4e7-3f95ff7d866f-report.json)

| Station | Steps in this leg | Steps since start | Distance from target | Stable samples |
|---|---:|---:|---:|---:|
| A | 1,296 | 1,296 | 0.239 m | 201 |
| B | 1,508 | 2,804 | 0.241 m | 201 |
| Dock | 1,976 | 4,780 | 0.238 m | 201 |

The retained Axionomy store measured 143,360 bytes, SHA-256
`e71dbee5fd077bafdd464a88a3114d6da50252a56773e96953844585f1ad2d12`.
GPT-6 Luna independently reopened the store and reached the report's point.
It recorded six transitions, 4,780 steps and one visit to each station. The
14,658-byte worker log had SHA-256
`de4ca95941e86bcdc1dbe4c13195ffd66c58fe9417ce7c99142268dd73113f3e`.
The owner found one available Artifact of each exact name. The project at
`37d9b031…`, library at `b9f827b2…`, controller, server and runtime matched
the deployed replay pair field for field. All three invocations were distinct.

## OpenCode execution trace

Session `ses_dff2263feffexMBnDZw4826A4v` ran in Computer
`01a16a8c-8de3-7153-afd6-cb2611105c4f`. The original turn group completed
in 375.4 s with 25 tool calls and a recorded cost of USD 0.06048.
OpenCode records assistant-turn times. Sibling calls in one turn share its
duration, so these measurements do not establish individual service latencies.

| Calls | Recorded actions and results |
|---|---|
| 1–3 | Two unqualified skill names returned load errors. The agent loaded the registered `hub:sim/run-mission` skill. |
| 4–11 | The agent inspected available tools, loaded `hub:veoveo/computer` and checked the request inputs. |
| 12 | One `execute` invocation called `sim__run`. Its 104.422 s turn returned completion and the report, snapshot and log IDs. The server-local Task ID is in the retained report. The wrapper output did not record a separate opaque Hub handle. |
| 13–20 | The agent located the report and requested an authorized download. Two shell attempts failed inside their tool calls. One used an unwritable scratch path, the other read the wrong field of the CLI response. The subsequent call obtained the report in the Computer. |
| 21 | The `read` call returned the report content, including all three arrivals, 4,780 total steps and the project and library revisions. The turn took 1.809 s. |
| 22–25 | The agent checked the result and constructed the signed-in viewer link. It reported all three arrivals and the right total. Its table mislabeled each leg's step count as cumulative. |

GPT-6 Astra asked the same session to reconcile those counters against the
existing report. The follow-up used one shell readback and issued no simulation
call. It correctly identified per-leg steps and their cumulative sums, as
shown above. The follow-up took 51.9 s. Across both prompts the session
recorded 26 tool calls and USD 0.06605. The first answer's label error was in
the model's explanation; the original report and the native semantic balances
already contained the correct data.

The architecture guide was separately exercised in Chrome. Its three views
and Simulation details opened. The SVG export parsed at 148,440 bytes and
the PNG export measured 954,148 bytes at 2,960 × 3,240. The published page
returned HTTP 200 with all 541,353 bytes matching the built guide, SHA-256
`1a5fc4cd7ae115a561bb3a0230f3f461ff978e595f99c1482e17fc0d56566c1c`.
[Published architecture guide](https://veoveo.bioma.ai/docs/architecture/)
