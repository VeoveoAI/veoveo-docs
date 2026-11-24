# Four sideline recordings reach their own physical endings

In Rozgo's signed-in desktop Chrome, the original sideline batch showed four pairs in Open Court. Three trials ended early when Blue fell. The fourth completed twelve rounds. After reloading the batch, the viewer played the four original recordings through their different endings. [Open the batch](https://sim.apps.veoveo.bioma.ai/review/01a20df4-67e4-79d3-8d8b-8c838e51e7f4?view=trials&trial=trial-0002) · [Native histories, GPU frames and original artifact checks](2026-11-24-hosted-sideline-trial-endings.md)

| Trial / seed | Physical endpoint | Native player at the end |
| --- | ---: | ---: |
| 0000 / 17 | 20.685 s | 20.700 s |
| 0001 / 27183 | 14.360 s | 14.400 s |
| 0002 / 31415 | 11.700 s | 11.700 s |
| 0003 / 16180 | 24.000 s | 24.000 s |

GPT-6 Astra used the owner's previously [verified Chrome profile](2026-11-24-verified-browser-identities-private-court-and-film.md). On the first visit all four players opened. After choosing **Play available recordings**, they stopped at about 1.05 s. The first tile reported unavailable media while its inventory text still said the recording was available. Between 18:09:00 and 18:11:59.946 UTC the owner's native service returned 223 log lines, including one recording-range refusal at 18:11:27.505. The logged event did not identify the trial or HTTP cause.

An ordinary page reload exposed three available players. The shared step slider stopped at step 4,137, the longest available recording. **Reload trials** then restored all four without a grant change. Seeking to step 4,800 showed three terminal holds and the 24-second boundary on trial 0003. Seeking back to zero cleared the hold captions. On **Play available recordings** all four numeric clocks started within 0.0001 s of each other. At 16.983 wall seconds the two shortest trials already showed their own terminal captions. At 24.801 wall seconds all four player controls and terminal captions agreed with the times above. Measurements used the browser's native media sliders and the app's mapped event captions. This check did not collect per-frame compositor callbacks or identify the cause of the earlier range refusal.
