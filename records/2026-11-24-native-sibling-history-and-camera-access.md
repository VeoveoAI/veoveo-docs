# Alex’s and Rozgo’s views of a sibling trial history

The Pillars snapshot has four trial refs and a start ref, 248 native history segments, one goal (`tag/finished`), and three objectives (Blue score, Red score and rounds). Both users could select the actual native tip for trial 1 while inspecting trial 3. That selection returned the same 73-frame Axionomy document as directly opening trial 1. Alex could retrieve both recordings. Rozgo could retrieve only trial 3’s recording. [Trial 3 in the App](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002) · [Selective sharing](2026-11-24-pillars-one-shared-camera.md)

GPT-6 Astra called `sim__inspect_history` from each person’s Computer for trial 3, the sibling point with trial 3 selected, and trial 1 directly. It then called `sim__inspect_assets` for each trial. Both accounts returned the same snapshot digest `6a2fd93efc38882f93e7ba808a28af57475eea0f99ecf88c6521846a425a3d2f`. When asked to inspect the sibling point the MCP preserved the selected trial’s `recordedPoint` and supplied the requested native `point`. The two recorded trajectories had distinct native starting points. The calls measured 2.075–2.243 seconds per history and 4.494–5.699 seconds per asset inspection.

| Selection | Native point at step 73 | Alex can retrieve film | Rozgo can retrieve film |
|---|---|---|---|
| Trial 3, `trial-0002` | `run-d6357b2ca6948e2400000000000000f1:73` | Yes | Yes |
| Trial 1, `trial-0000` | `run-d6357b2ca6948e2400000000000000ed:73` | Yes | No |

The deployed source reveals a navigation gap. The full-page history tree builds its sibling-point URL with the previously selected trial. The playback handler requires that point to belong to that trial’s recorded ancestry. The two measured tips have different ancestry, so that URL cannot open the requested sibling view. The existing native MCP can resolve the semantic result and the available media separately. Following a tree selection in Chrome still needs a working route, current media grants and a signed-in check. [Serving source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/644eecf9d1d0b856ef491e0a2709390b682b3891)
