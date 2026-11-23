# Choosing a simulation event in Chrome seeks the recorded video

In the live Simulation App, Rozgo opened **Review recording** on the Go2 inspection. The review opened with the actual camera at the start. Selecting Station B in the native Axionomy history sought the video to 14.05 seconds. Selecting the dock sought it to 23.90 seconds. A link to Station B restored the same frame after a fresh navigation. [Open the run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20a73-48bd-7d20-877b-60fdedbf251a) · [Open the recording at B](https://sim.apps.veoveo.bioma.ai/review/01a20a73-48bd-7d20-877b-60fdedbf251a?point=run-72cc667887614aa60000000000000003%3A4)

## Release

GPT-6.1 Sol implemented the view using the existing Sim App, native Axionomy Studio components and caller-authorized Artifact reads on the Sim app origin. GPT-6 Luna validated the frozen implementation. The first run exposed a typed source error falling through to a generic message. After correction all 61 Rust library tests and 10 mission fixtures passed, as did formatting, the locked all-target build and Clippy. GPT-6 Astra found a separate bootstrap defect during code review. The page expected the MCP structured result envelope and its local read path returned the inner value. The corrected release passed six focused transport cases including opening a completed Task's report, restoring an explicit point and starting an unselected recording at time zero. The app-origin fixtures exercise the JavaScript with supplied data. They establish no browser authorization or GPU result.

The owner’s Computer published Git `373bd1f188b04e59c91077f4b8bf2a67873cd335` as native Sim revision `6c05c155e9123bc804f93aa93517d059e074a3dd8fab5af9b8ce75efea517e78`. A fresh native clone matched all 17 changed source paths. Factory reported applied and serving at that revision, sandbox phase `ready`, zero restarts, and no deployment failure. Its status payload's top-level `ready` field was false. Browser tests below exercised the serving instance directly.

## Measured UI behavior

GPT-6 Astra used Rozgo’s signed-in Google Chrome profile and clicked the button on the canonical Hub run. This opened Sim’s own review for report `01a20a73-48bd-7d20-877b-60fdedbf251a`. The media element initially reported time 0, dimensions 1,280 × 720, duration 23.95 s and no playback error. The encoded recording belongs to Task `01a20a71-b146-7cf0-95aa-24b1e1a61529`. It contains 479 NVIDIA-encoded frames and 6,674,905 bytes. [Original execution, media and frame-map digests](2026-11-23-hosted-go2-recording.md)

| Native history selection | Observation | Displayed frame | Verified player time |
| --- | --- | --- | ---: |
| B, step 4 | 2,804 physics steps, 14.020 s | Step 2,810, the first captured frame at or after arrival | 14.05 s |
| Dock, step 6 | 4,780 physics steps, 23.900 s | Step 4,780 | 23.90 s |

Both seeks settled with a decoded frame ready. Chrome recorded an HTTP 206 media request. Reloading B from its point URL returned HTTP 200, initialized native step 4 and restored the 14.05 s frame. A real click on the media play control advanced the video clock from 14.2818 to 15.8330 s in the 1.55 s sample. Chrome reported 41 presented frames and zero drops at the end of the sample. The screenshot of B has SHA-256 `224623acbc0fe067814f48a353c4a0ce88d6dfe30375ad3f5fea1393be65552c`.

Alex’s separate signed-in Chrome profile received HTTP 403 for the same private review URL and for its video endpoint. Both responses contained the generic unavailability message. The checks used the two existing sessions without transferring browser credentials.

This is a single robot on the inspection floor. A four-trial recording grid, cross-user sharing of a match result and comparing physical match histories require their own runs. A [different run](2026-11-23-go2-cancel-after-arrival.md) that finished the route but lost its movie during publication exposed a separate first-screen communication problem.
