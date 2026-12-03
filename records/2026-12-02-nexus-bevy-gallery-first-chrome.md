# First two Nexus gallery scenes in the owner's Chrome

The real WebGPU path ran Dynamic insertion and Box pile on December 2 local
time. Both pages used release WebAssembly built from
`75a862940ed1c850d99a4e1a27eacc21b7790d62` with Bevy 0.20.1.
GPT-6 Luna drove the owner's existing Chrome through the workspace relay.
GPT-6.2 Astra reviewed the receipts and framebuffer identities. The release
packages contain 74,930,376 and 74,876,453 bytes of WebAssembly respectively.
[Package hashes](2026-12-02-nexus-bevy-gallery-evidence/first-chrome/wasm-package-summary.json)

| Scene | Exact simulation checkpoints | Rendered result |
|---|---|---|
| Dynamic insertion | Ticks 1, 2 and 3 reported 105, 105 and 205 active bodies. The four selected bodies and solver health used 156 bytes per observation, 468 in total. | Browser reported a 3,456 × 1,882 screenshot, 105,253 bytes. [Receipt](2026-12-02-nexus-bevy-gallery-evidence/first-chrome/dynamic-insertion.json) and [frame](2026-12-02-nexus-bevy-gallery-evidence/first-chrome/dynamic-insertion.png) |
| Box pile | Ticks 1 and 60 reported 4,001 bodies. The instantaneous collision pair count rose from 428 to 3,440; the top body origin fell from 16.398 to 11.380 m. The runtime mapped 564 bytes in total, including a third 188-byte observation. | Browser reported a 3,456 × 1,882 screenshot, 310,936 bytes. [Receipt](2026-12-02-nexus-bevy-gallery-evidence/first-chrome/box-pile.json) and [frame](2026-12-02-nexus-bevy-gallery-evidence/first-chrome/box-pile.png) |

The harness navigated the task page, polled the application's public status,
read its DOM diagnostics and captured the Chrome surface. The first harness
waited on an incorrect completion field. Reading `complete` recovered the
actual finished report. The Dynamic insertion poll spanned 181.831 seconds
and includes polling and initialization. For Box pile a second read attached
to the already completed page and took 0.658 seconds including its capture.
These intervals do not measure physics throughput. Both scenes had a shared
WebGPU device and reported completion without a physics error. The separate
[native runs](2026-12-02-nexus-bevy-gallery-first-native.md) used the same
source revision. The long-run limits and the four later examples require
their own measurements.
