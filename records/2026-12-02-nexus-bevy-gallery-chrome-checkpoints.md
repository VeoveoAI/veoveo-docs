# Exact physics checkpoints in the owner's Chrome

On December 2 local time GPT-6 Luna ran the six Bevy WebGPU examples with
four fixed iterations per render opportunity. One existing browser-level
DevTools connection carried the entire run. The task had released its
previous tab after the interactive checks, so the builder created one
task-owned target through the approved relay and reused it for every
navigation, including subsequent qualification. The original 8790 and
8791 server processes remained available.

The runner navigated each example with its fixed tick query, polled its
actual WebAssembly status, checked the requested receipts, then required
the completed report to remain stable and captured the whole Chrome page.
Each application reported a shared WebGPU device and a nonempty captured
Bevy framebuffer. All six cases completed without an application error,
missing checkpoint or failed assertion. The sequence took 60.534 seconds.
[Runner and outcomes](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/runner-meta.json)
· [exact driver](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/run-exact.mjs)

| Scene | Observed ticks | Final result | Total physical bytes mapped | Page run | Status and capture |
|---|---|---|---:|---:|---|
| Dynamic insertion | 1, 2, 3, 999, 1000 | 50,005 bodies on both final ticks | 3,432 | 12.075 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/dynamic-insertion/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/dynamic-insertion/capture.png) |
| Box pile | 1, 60, 240, 600 | 4,000 boxes plus ground throughout | 2,256 | 8.024 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/box-pile/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/box-pile/capture.png) |
| Joints | 1, 60, 120, 300 | 221 bodies, 193 multibody edges, 162 authored impulse joints | 1,092 | 6.610 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/joints/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/joints/capture.png) |
| Sand emitter | 1, 11, 21, 1381, 1391 | 250,200 particles at the last full emission and first skipped emission | 1,680 | 24.650 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/sand-emitter/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/sand-emitter/capture.png) |
| Dam break | 1, 60, 120, 240, 300, 600 | 80,000 particles with 25 solver substeps | 70,928 | 7.591 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/dam-break/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/dam-break/capture.png) |
| Joint lattice | 1, 60, 120 | 4,096 bodies, 8,064 GPU welds and both pins fixed | 240 | 1.530 s | [Receipt](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/joint-lattice/summary.json) · [frame](2026-12-02-nexus-bevy-gallery-evidence/full-chrome/joint-lattice/capture.png) |

Page times include initialization, asynchronous observations and screen
capture. Each receipt also records the first submission, completion and
stable-frame times. The measured GPU physics pass sum was 4.129 ms for
the pile at tick 600, 12.648 ms for joints at tick 300 and 34.013 ms for
sand at tick 1380. The latest insertion timing was 6.095 ms at tick 960.
The 2D adapter has no GPU timestamp pass instrumentation. The total transfer
column is for physical observations and health records. Bevy's framebuffer
capture and the separate Chrome screenshot have their own byte counts.
[Native execution](2026-12-02-nexus-bevy-gallery-native.md) and [ordinary interactive pages](2026-12-02-nexus-bevy-gallery-in-chrome.md)
