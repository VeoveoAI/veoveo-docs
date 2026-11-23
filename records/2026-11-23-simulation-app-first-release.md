# Simulation opens from Hub home and reads previous Go2 runs

The Simulation card on Hub home opens the installed Sim server's MCP App.
An ordinary signed-in Chrome session opened three previously retained reports
and displayed their measured mission outcomes. [Simulation](https://veoveo.bioma.ai/apps/sim/runs)

## Source and deployment

GPT-6.1 Sol implemented the native `ui://sim/runs` App plus caller-bound
`list_runs` and `inspect_run`. Sim requests the report from Artifact as the
current caller, checks its producer and report binding, and uses its frozen
source/controller/runtime identities for Run again. [Source commit](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/fd8c6e022205902a3f3bb7867dab52383a8b837a)

GPT-6 Luna validated the amended source snapshot with formatting, an all-feature
all-target Cargo check, 46 library tests, 10 native mission fixture tests and
Clippy with warnings denied. The Cargo lock SHA-256 was
`b228b7b43c01b338af111852de3104b7786f891aeefdbc677c1800104295039b`.
The release compared the native checkout with the source commit before pushing
the eight changed files. The other 28 files matched. The owner's normal Lore
push and Console watch served native repository `c5115e2706a42636c7bf5461be4d9b20`
at revision `f608354be67c7308102fa8347a8a313992fc96037819ed20819556367a4240bf`.
Factory status reported applied and serving at that revision and zero restarts.
The MCP listener started at 20:17:05 UTC.

## Browser observations

GPT-6 Astra opened a new tab in the owner's Chrome browser, opened the
Simulation card, and clicked each report. The home page showed nine cards.
On initial navigation the sandbox iframe request remained pending; a fresh
reload completed and displayed ten report candidates on the first page.
The browser title was Simulation and the App's heading was Simulation runs.
The list exposed UTC dates and Task UUIDs. The reviewer needed to open rows
to see their outcomes.

| Retained report | What the deployed App showed |
| --- | --- |
| [Inspection success](https://veoveo.bioma.ai/view/artifact/01a200d8-9fe5-78c0-a73b-26795b82e05a/simulation-01a200d7-4d46-7d92-8226-f3268683649b-report.json) | 4,780 physics steps, three arrivals. The observations used 1,296, 1,508 and 1,976 steps. Report SHA-256 `275a3a9704a4fe208ee233e30003c4298ed988391407843ade902fa474424e69`. |
| [Inspection timeout](https://veoveo.bioma.ai/view/artifact/01a200d9-d63b-72f2-b488-12874042be80/simulation-01a200d8-40c5-7b33-99e1-90596f9ea410-report.json) | Failed at A after 200 steps, 1.6784 m from its target. No stations visited. |
| [Owner cancellation](https://veoveo.bioma.ai/view/artifact/01a200d7-178c-7bd3-ba59-843c976adc0f/simulation-01a200d5-ccc2-7931-97ed-959b11e638dd-report.json) | 2,545 total steps. A arrived, B cancelled after 1,249 steps at 0.2885 m. Report SHA-256 `e8322121b0d4e3eade3a1b1072a5434758508a5948310990de8fd853d0ef987f`. |

The deployed Chrome probe covered read-only inspection. It did not submit
another Task. The current App release offers the replay action. A new release
and its corresponding newly created report are needed to qualify replay
against the exact serving executable. History, same-invocation video, related
simulation browsing and Robot Wars execution remain separate checks.

## Related USD viewer observation

The same owner's hosted `usd__list_scenes` returned both shared courts and
both project roots. `usd__inspect_stage` counted 14 prims in the shared
Open Court and 18 in shared Pillars, with no missing layers (986 ms and 807 ms).
The project root inspections took 1,023 ms for Open Court and approximately one
second for Pillars. They reported zero defined prims and omitted the linked
library layer while retaining the project's overlay. Both native Lore checkouts
and a flattened local USD composition had resolved these layers. The deployed
USD service needs an authorized read across the native Lore link before the
team composition can be accepted in its own viewer. [Source and composition evidence](2026-11-23-robot-wars-source.md)
