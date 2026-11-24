# Find the runs that used a selected robot model

From a recorded run or a pinned project, open a robot and choose **Runs using this model**. On the A1 used in the mixed match, Rozgo’s Computer found the walking simulation and the four-court match. Alex’s Computer found the shared match. A direct attempt to open the private walking result under Alex’s grant received the native unreadable-report response. [Open the A1 and Go2 project](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e&scenario=scenarios%2Ftag-a1-go2.json) · [Open the recorded match](https://sim.apps.veoveo.bioma.ai/review/01a20dd4-5500-7203-aac8-5913dd8c418e?view=trials&trial=trial-0000)

## Release and recorded behavior

GPT-6.1 Sol implemented model-history navigation and the preceding per-court playback changes. GPT-6 Luna qualified Git `45bbd62411caed0ba0d0a901ff3ec0ec4f5e61ae`. The production frontend built, 133 UI tests, 146 Rust library tests and 31 game, mission, motion and training integration tests passed. The UI suite exercised the retained unequal-duration sideline report and completed/cancelled frame maps. Formatting, locked all-features checks and Clippy passed. All 87 frozen source files matched manifest SHA-256 `ed731b1bcafd2e308a9e7403545fab611077f2f015851a538104eeba9903dbc5` after the build. These checks exercised the viewer controller with recorded data. A signed-in browser test of independent tile clocks remains open. [Retained sideline endings](2026-11-24-hosted-sideline-trial-endings.md)

Luna published the 128,901-byte source archive, SHA-256 `1b2169b023d2b8511f6530e15fb3ad122859444648434522284c9082949242d3`, from native parent `82f6e6a8b13ed75d2df0dfc70a1db1d46fb03016b5629ff7a60e85c18142a0a2`. Push and fresh Lore readback agreed on nine changed paths. Factory reported applied and serving revision `e61d5db59cd2f7788fd39e3f2dde5767ea1ffcca9ffaf23bc81b09c991b4f4e3` and sandbox phase ready. Both Computers read the 425,930-byte `ui://sim/runs` resource. Its SHA-256 `f40ad9d34ccfdd1b444c69cdcd877de4ad151b1f12b5a088cd2c655e5d6629e6` matched the HTML with its qualified history, CSS and comparison sources inlined.

| Selected source | Caller | Accessible runs after exhausting the native cursor | Time |
|---|---|---|---:|
| Unitree A1 at library `9c149aa1…` | Rozgo | Walking evaluation and match, two pages including one empty page | 8.401 s |
| Same A1 | Alex | Shared match, one page | 3.442 s |
| Deep Robotics Lite3 at library `7a6ad4b1…` | Rozgo | Earlier failed walking evaluation, two pages including one empty page | 6.712 s |
| Unitree G1 at library `9c149aa1…` | Rozgo | Zero selected runs visible, two pages | 5.888 s |
| Same G1 | Alex | Zero selected runs visible, one page | 2.079 s |

GPT-6 Astra compared each returned report’s selected single robot or participant to the exact repository, revision, URDF path and digest supplied to `sim__list_runs`. Native source reauthorization rejected a changed G1 digest under both grants in 0.624 s and 0.590 s respectively. G1 has a readable source model and portrait. Its controller viability is unmeasured. Counts in this record describe the reports available to those two callers at the selected revision. [G1 source and provenance](2026-11-24-g1-library-asset-and-portrait.md) · [Earlier failed Lite3 walking run](https://sim.apps.veoveo.bioma.ai/review/01a20b6e-b7dc-7342-be31-932449d4bfa1)
