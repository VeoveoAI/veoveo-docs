# First two Nexus gallery scenes on native Bevy

On December 2 local time, GPT-6 Luna ran release examples built from
`75a862940ed1c850d99a4e1a27eacc21b7790d62` on the owner's Apple M3 Max.
Bevy selected Metal through wgpu. Both examples ran on the Bevy renderer's
device and queue and presented meshes using standard Bevy materials.
The underlying ECS and GPU integration was implemented by GPT-6.2 Sol and
reviewed by GPT-6.2 Astra. The binary sizes, SHA-256 values and build times
are in the [build receipts](2026-12-02-nexus-bevy-gallery-evidence/first-native/release-builds-summary.json).

| Scene | Recorded physics | Framebuffer |
|---|---|---|
| Dynamic insertion | `--probe-ticks 1,2,3 --fixed-per-frame 4` returned 105, 105, 205 active bodies. Each of the three observations returned four selected poses and the health record in 156 bytes, for 468 bytes total. | 2400 × 1560, 143,600 B PNG. Orange spheres and blue boxes appear inside the translucent arena. [Capture](2026-12-02-nexus-bevy-gallery-evidence/first-native/dynamic-short/capture.png) and [run](2026-12-02-nexus-bevy-gallery-evidence/first-native/dynamic-short/summary.json) |
| Box pile, tick 1 | 4,000 boxes and one ground entity. The GPU reduced the bounds of all 4,001 body origins and reported 428 collision pairs. The observation returned 188 bytes. | 2400 × 1560, 544,066 B PNG. [Capture](2026-12-02-nexus-bevy-gallery-evidence/first-native/box-pile-tick1/capture.png) and [run](2026-12-02-nexus-bevy-gallery-evidence/first-native/box-pile-tick1/summary.json) |
| Box pile, tick 60 | `--probe-ticks 1,60 --fixed-per-frame 4` returned 4,001 bodies at both checkpoints. The top body-origin height fell from 16.398 to 11.380 m. The first selected box fell from 1.998 to 0.932 m. The last sample reported 3,445 pairs. | 2400 × 1560, 469,048 B PNG. The lower pile occupies a wider area under the same camera. [Capture](2026-12-02-nexus-bevy-gallery-evidence/first-native/box-pile-tick60/capture.png) and [run](2026-12-02-nexus-bevy-gallery-evidence/first-native/box-pile-tick60/summary.json) |

The raw run durations were 90.147 s, 6.228 s and 2.066 s respectively,
including initialization and screenshot capture. An earlier upstream viewer
process remained active during these runs. A process sample during the first
run also found the main thread creating Bevy compute pipelines. Neither
contribution to wall time was isolated. Performance comparison requires a
clean run. The earlier harness's `frame_delta_ms` reports the manually injected
Bevy clock interval. Later source records measured wall intervals separately.

These runs establish native drawing and bounded observations at the listed
checkpoints. The full insertion limit, parity with upstream, and Chrome
exercise separate qualification cases.
