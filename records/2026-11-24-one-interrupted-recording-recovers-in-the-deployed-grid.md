# One unavailable tile can recover while its three siblings finish

On serving Simulation revision `92492c6bb348d254b3251da483fdfddf8d91bbe5141e01f934c5b88da3b5d500`, Alex played the [shared Lite3 and Go2 batch](https://sim.apps.veoveo.bioma.ai/review/01a20e45-3d1c-7683-aa77-d5ec7ae85e8e?view=trials&trial=trial-0000) on a fresh load. All four native clocks reached 24.00 s and displayed their terminal frame captions.

GPT-6 Astra then opened the same batch in a dedicated owner Chrome window. All four video elements reported their real review routes and 1,280-pixel intrinsic width. Using DevTools Request conditions, Astra temporarily blocked only the original movie request for trial 0002 and reloaded the page. Chrome reported one affected request. The app retained that trial's place and offered **Retry trial-0002 recording**. Its report, frame map and the other three movies remained accessible.

After **Play available recordings**, the real media elements measured:

| Trial | Media seconds | Playing | Browser frame count | Dropped | Browser media error |
| --- | ---: | --- | ---: | ---: | --- |
| 0000 | 7.496 | yes | 155 | 0 | none |
| 0001 | 7.496 | yes | 155 | 0 | none |
| 0002 | 0.000 | no | 0 | 0 | 4 |
| 0003 | 7.489 | yes | 149 | 0 | none |

Astra removed the only test pattern and disabled request blocking again. Choosing **Retry trial-0002 recording** in the same tab loaded the same authorized media route and left that tile paused. All three healthy recordings had finished at 24 s by then. After the reviewer chose Play, trial 0002 reached 5.601 s with 116 frames, zero dropped and no media error. The other tiles stayed paused at 24 s, each with 482 browser-counted frames. These are Chromium playback counters, distinct from the retained per-trial frame maps. The test used actual deployed media and a deliberately induced client-side interruption. It verifies per-tile recovery while preserving healthy siblings and grants. It does not diagnose the [earlier natural first-load range refusal](2026-11-24-four-unequal-endings-in-signed-in-chrome.md).
