# Alex played four shared recordings after an initial media refusal

GPT-6 Astra opened the original Lite3–Go2 batch in a dedicated window in Alex’s signed-in desktop Chrome. The standalone page showed four independently seeded trials with their robot names, scores, walking reports, native histories and camera controls. After a reload, **Play available recordings** played all four from 0:00 to 0:24. [Open the four recorded trials](https://sim.apps.veoveo.bioma.ai/review/01a20e45-3d1c-7683-aa77-d5ec7ae85e8e?view=trials&trial=trial-0000) · [Original GPU decode and byte evidence](2026-11-24-lite3-camera-decode-and-shared-run-browser.md)

## Observed in the browser

On the first visit the report rendered and offered all four cameras. Three tiles explicitly displayed **Recording unavailable**. Pressing the group play control left all four media clocks at zero. Chrome’s built-in DevTools console showed three failed resource requests with HTTP 403. Chrome also exposed the accessibility label “Unable to play media” for video elements on the successful visit. That label alone cannot establish playback failure.

Astra opened the Network panel, reloaded this same report in the same window and pressed the group play control again. Chrome displayed 24-second videos and actual court images. The four native video clocks then advanced to 0:24. The Network panel reported DOMContentLoaded at 6.42 s, load at 8.58 s and finish at 9.28 s on that reload. These timings are document/network milestones. A separate measurement would be needed for time to first frame or maximum inter-player drift.

Selecting the second occurrence of `observe/red/advance/moved` produced four boundary labels at physics step 1,600, with captured time and media time both 8.000 s. At the same observation the native accessibility sliders still reported 0:24. The event-to-frame mappings were visible. This check does not establish where the browser’s picture settled after the seek.

## Correlation at the reference installation

The owner’s `console__logs` read returned 134 Simulation lines from 16:57:00 through 17:03:25 UTC. Three reported `recording-range` refusal, at 16:58:54.806, 16:59:24.532 and 16:59:24.539 UTC. The shipped handler uses one public 403 for failure before the media stream opens. Its original log line does not distinguish a report read, member read, grant or range-transfer problem. Playback recovered without changing either the project revision or the ten review grants.

Astra compared a seven-second window on either side of the refusals with the Hub, Artifact and object-store pod logs. The Hub returned no entries in those windows. Artifact returned 144 lines without an explicit error or refusal. One object-store replica logged resets while writing responses to GETs for the exact trial-0002 and trial-0001 movies at 16:58:51.319 and 16:58:51.386 UTC. The second replica had no matching entries. Those writes precede the first refusal. The logs do not connect the resets to a particular rejected application request.

This distinguishes three results for qualification. Both accounts could download and hash the original films. The GPU decoded them completely. Alex could play the four recordings together on a subsequent browser load. Reliable first-load playback and recovery from a single tile’s failure still require an independent check.
