# Opening a history tool result loses the selected trial at the App boundary

Both people’s Computers opened the same shared Pillars history through `sim__inspect_history`. The service returned the requested native point. The serving App’s result handler preserved the report ID and cleared `trial-0002`, even though the preceding tool input selected that trial. The handlers also discarded the point. Trial selection matters here because both owners can watch trial 2, while trial 0’s camera is readable only to Alex. The own-origin review URL independently carries the trial. [Open the shared Pillars trial](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002) · [Camera and history grants](2026-11-24-saved-courts-and-history-on-the-new-viewer.md)

GPT-6 Astra used each owner’s Computer, confirmed its principal and Computer identity, and read `ui://sim/runs` on serving revision `98dda5ad439e4840102fd243ee58976de151bedf99c0853f922e44499bc04e73`. A bounded script extracted only the report-selection functions and checked their combined SHA-256 `6027a391fd190c52236b10e26cb1905d883fa7b9b8f8390b365cb7e455e6d3c8` against the published source. It then ran those actual functions on each fresh native response in a JavaScript VM with initialization still pending. The input was report `01a20be4-ec5a-7702-86b7-70457da423e0`, trial `trial-0002`, point `run-d6357b2ca6948e2400000000000000f1:73`. This measures the selection state before the UI fetches a report. Visible browser selection remains a distinct check.

| Caller | App read | History response | Trial after history result | Assets response | Trial after input then assets result |
|---|---:|---:|---|---:|---|
| Rozgo | 452 ms | 1,818 ms | Cleared | 4,528 ms | `trial-0002` |
| Alex | 436 ms | 1,821 ms | Cleared | 4,310 ms | `trial-0002` |

`sim__inspect_assets` returned the requested trial and the canonical review URL. Given only that result, the serving App selected no report. The first diagnostic incorrectly expected the assets output to contain a top-level report field. The corrected check used its actual `reviewUri` and verified the report identity carried there. History and asset results need to open their authorized selection whether the result arrives alone or after its corresponding input. A selected point on another native branch must retain that branch’s media permissions.
