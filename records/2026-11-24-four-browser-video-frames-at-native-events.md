# Four camera seeks matched the native decisions in Chrome

GPT-6 Astra opened the shared Lite3–Go2 report in a separate window of Alex’s signed-in desktop Chrome. The four trial cards appeared on this load. Selecting the second Red advance observation moved all four original recordings to 8.000 seconds. Selecting the third displayed a 1,280 × 720 frame at 14.000 seconds in each player. [Open these four trials](https://sim.apps.veoveo.bioma.ai/review/01a20e45-3d1c-7683-aa77-d5ec7ae85e8e?view=trials&trial=trial-0000) · [Original media sizes and GPU decode](2026-11-24-lite3-camera-decode-and-shared-run-browser.md)

| Shared native event | Recorded boundary on all four cards | Chrome measurement |
| --- | --- | --- |
| `observe/red/advance/moved`, occurrence 2 | Physics step 1,600, captured time 8.000 s, media time 8.000 s | Each HTML video element reported `currentTime = 8`, duration 24.05 s, ready state 4, seeking false and error code zero. |
| `observe/red/advance/moved`, occurrence 3 | Physics step 2,800, captured time 14.000 s, media time 14.000 s | One `requestVideoFrameCallback` per video reported a presented frame with media time 14 s, width 1,280 and height 720. All four callbacks returned. |

The input was report `01a20e45-3d1c-7683-aa77-d5ec7ae85e8e` from invocation `01a20e41-d6d2-7872-adbc-dd395b6522c9`, opened with the four-trial view and trial 0000 selected. Astra chose both events through Chrome’s native selector. Built-in DevTools read the media elements after the first selection and registered one passive presentation callback per element before the second. Chrome returned the callbacks for elements 3, 2, 1 and 0. The experiment ended with the dedicated window closed.

Chrome’s accessibility scrubbers still displayed 0:00 after the first selection, despite all four media elements reporting 8.000 s. The media element and presentation callback give direct evidence for these two seeks. Continuous playback drift, first-load reliability across repeated visits, and recovery from an individual failed request need separate measurements. The [earlier three HTTP 403 responses](2026-11-24-alex-browser-four-camera-playback.md) remain relevant.
