# Comparing two recorded Go2 inspections in the Simulation App

From **Recent runs**, Rozgo selected the two Go2 inspections with recordings and clicked **Compare selected runs (2/2)**. Both physical runs completed the same warehouse route. Selecting Station B sought both cameras to their own first frame after arrival and opened the fourth exchange of their respective Axionomy histories. [Compare the runs](https://sim.apps.veoveo.bioma.ai/review/01a20a80-a5a7-77f0-a487-9d82a362ffb5?compare=01a20a73-48bd-7d20-877b-60fdedbf251a)

| UTC publication time | Original Task | Go2 at B | Camera at B | Native point |
| --- | --- | --- | --- | --- |
| Nov 23, 22:22:12 | `01a20a7f-1128-7b12-bea2-d904444ee7f0` | Step 2,804, 14.02 s | Step 2,810, 14.05 s | `run-d55d89215eb6b8330000000000000003:4` |
| Nov 23, 22:07:37 | `01a20a71-b146-7cf0-95aa-24b1e1a61529` | Step 2,804, 14.02 s | Step 2,810, 14.05 s | `run-72cc667887614aa60000000000000003:4` |

GPT-6 Astra used Rozgo's Computer to call `sim__list_runs` and `sim__inspect_run` twice. The three calls took 3.990 s together. Both reports pin project revision `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19`. The two recordings have separate Artifact IDs and the same retained MP4 digest `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a`. Their invocation-specific frame maps have digests `d57469215c25d05915421e8d43cd0cfe1dafab5b6151fb69a4c9acea4510475b` and `b4bad63dd6f8728e4e9ddcd3c52441ec3299c61506ddc9685a8bcbfffeca251d`, respectively. The two executions form a repeated-input comparison. [Run and camera evidence](2026-11-23-hosted-go2-recording.md)

## Real Chrome checks

Astra used the owner's signed-in desktop Chrome and clicked through from the ordinary Hub App URL. At Station B both players reported 1,280 × 720, duration 23.95 s, readyState 4, time 14.05 s and no pending seek. After **Play available recordings**, one sample read 22.6259 s and 22.6260 s. Each player reported 181 total video frames and zero dropped frames at that sample. The screenshot with both cameras restored to B is 257,585 bytes, SHA-256 `536a155cb4905ffc7d23a0ba67609fb41a19ff9a2c785b9f8b93d0d2e6932b25`. A fresh Chrome tab opened the URL carrying both native points in 5.681 s. Both cameras restored 14.05 s with readyState 4. The shared alignment picker opened on independent clocks. [Reopen both histories at B](https://sim.apps.veoveo.bioma.ai/review/01a20a80-a5a7-77f0-a487-9d82a362ffb5?compare=01a20a73-48bd-7d20-877b-60fdedbf251a&point=run-d55d89215eb6b8330000000000000003%3A4&comparePoint=run-72cc667887614aa60000000000000003%3A4)

The two cards currently distinguish identically named missions by their order. The next reviewer change will give them each their publication time and an individual run link.

Pairing the recorded run with the owner's Nov 22 historical inspection displayed both histories and one video. The historical side explained that it had no retained recording, and the event selector marked its comparisons as semantic only. Alex's separate signed-in Chrome profile received HTTP 403 on the owner's private pair, a generic unavailability message and zero video players. Positive sharing of a new fork result still needs its own run. [Recorded and historical pair](https://sim.apps.veoveo.bioma.ai/review/01a20a73-48bd-7d20-877b-60fdedbf251a?compare=01a200a3-959d-7231-8758-aac768bb00a7)

## Source and release

GPT-6.1 Sol implemented the comparison in the existing Simulation App. GPT-6 Luna qualified the frozen source with the production UI build, typecheck, 20 JavaScript checks, 63 Rust library tests, ten mission fixtures, formatting, locked checks and Clippy. The owner's Computer published the seven changed paths from native revision `c96bf9c320818e0becf740cb21cef79c6fe4847796da1c3ad035cf5ed62ad14f`. Factory reported native revision `27cfa566d4f310ef19d3dc78691b6929f25dd92b3822ac2bfeaebaee8c4b209e` applied and serving with the sandbox ready. The worker image stayed at the previously qualified digest. These browser checks cover two retained inspection runs. Four simultaneous physics worlds, distinct participant controllers, and original-versus-fork game results require new physical runs. [Deployed source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/662e61a7c4feb2b7caab06a275c827502cd11ca0)
