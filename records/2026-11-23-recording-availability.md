# Finding a recorded simulation from Recent runs

Rozgo opened the live [Simulation run browser](https://veoveo.bioma.ai/apps/sim/runs) in the signed-in desktop Chrome profile. Recent runs contained 14 reports. Two rows showed **Recording available**. Selecting the older of those two rows and clicking **Review recording** opened the original 1,280 × 720 camera recording. Clicking the dock observation in Axionomy selected native point `run-72cc667887614aa60000000000000005:6`. Chrome displayed the dock frame at 23.90 s with readyState 4 and no media error. [Open this run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20a73-48bd-7d20-877b-60fdedbf251a) · [Camera and frame map](2026-11-23-hosted-go2-recording.md)

The three cases below were inspected independently. A completed route and the availability of its recording have separate evidence. The row badge requires a readable video and its corresponding frame map.

| Report | What the owner saw |
| --- | --- |
| `01a20a73-48bd-7d20-877b-60fdedbf251a` | **Recording available** in Recent runs and **Review recording** on the selected run. |
| `01a20a88-969e-7872-90e0-c7462d39ba71` | “The robot completed the route. The recording could not be saved.” The publication failure appears beside the mission outcome on entry. [Publication evidence](2026-11-23-go2-cancel-after-arrival.md) |
| `01a200a3-959d-7231-8758-aac768bb00a7` | “Unitree Go2 visited A, visited B, and returned to dock in 23.9 simulated seconds.” Next line reads “No recording was retained for this historical run.” |

Alex’s separate Chrome profile reloaded the private recording endpoint after release and received HTTP 403 with a generic unavailability message. The owner’s earlier successful Station B seek, restored event link, playback and video byte identity are recorded in the [synchronized review check](2026-11-23-synchronized-recording-review.md). The updated run-browser screenshot is 264,704 bytes, SHA-256 `29500ca264cf4a469ecd3a691e5f9e0cf2e007ccfc69b02c041c6b0a9fd128b5`.

## Release and checks

GPT-6.1 Sol implemented the change at Git `8a7212f26d7abd893b2fb172b8d2bfbba79a9ac3`. The owner’s Computer published native Sim revision `c96bf9c320818e0becf740cb21cef79c6fe4847796da1c3ad035cf5ed62ad14f`. Factory reported that exact revision applied and serving for deployment `01a2008c-04a9-7c70-831f-e06e1eef9b35`, with the sandbox ready.

GPT-6 Luna ran 15 JavaScript checks, including the retained cancellation report, 62 Rust library tests and 10 mission fixtures. Formatting, the build check and Clippy passed. A process-cleanup test exceeded its graceful EOF window under concurrent load. The same test passed 20 consecutive focused executions and all 62 library tests passed serially. The isolated result leaves the behavior under competing load open.

GPT-6 Astra exercised the deployed page with real Chrome clicks. One same-session Hub bridge measurement for the 14-row list took 1,343 ms before this release and 1,542 ms afterward. Luna independently timed the CLI at 1.596 s before and 1.708 s afterward. Each pair consists of single observations and cannot establish a latency distribution. These checks cover finding and playing a retained single-world recording. Physically interrupted hosted video and a playable four-trial recording require their own executions.
