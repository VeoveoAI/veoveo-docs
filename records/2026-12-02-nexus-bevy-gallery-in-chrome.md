# Six interactive Nexus examples in the owner's Chrome

The browser gallery contains two rigid-body scenes, two particle scenes and
two stress scenes. The index and shared page are committed to
`3cb42ef7868bcf91dc63c63671aa35dce451ec27`. The six tested WebAssembly
modules use `9473b4fb2ef1754e596801ea28612d21ca6e90f7` with
wasm-bindgen 0.2.129. The package receipt gives the byte size and SHA-256
of each module, JavaScript wrapper and HTML page. [Local gallery](http://127.0.0.1:8791/gallery/)
· [package](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/package-summary.json)
· [index capture](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/index.png)

GPT-6 Luna navigated a single task window in the owner's running Chrome
through the existing approved relay, using ordinary page URLs without test
parameters. The harness read the application's WebGPU status, DOM and
console and captured the Chrome surface at 3,456 × 1,882. Each scene
reported a shared device, advanced its physical tick and displayed the
expected geometry. Each image and receipt refers to the same page, although
the simulation kept running between readback, DOM inspection and screenshot.

| Page | Physical tick sampled | Live content | Output |
|---|---:|---|---|
| Dynamic insertion | 148 | 7,405 bodies in the arena | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/dynamic-insertion.json) · [397,643-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/dynamic-insertion.png) |
| Joints | 148 | 221 bodies, including articulated grids and the motorized slider | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/joints.json) · [185,910-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/joints.png) |
| Dam break | 6,951 | 80,000 water particles, four tank edges and the block obstacle | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/dam-break.json) · [519,130-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/dam-break.png) |
| Sand emitter | 124 | 23,400 particles, five rigid boundaries | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/sand-emitter.json) · [289,556-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/sand-emitter.png) |
| Box pile | 148 | 4,000 moving boxes resting against one ground body | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/box-pile.json) · [319,980-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/box-pile.png) |
| Joint lattice | 7,192 | 4,096 rectangles and 8,064 GPU welds, with the top two corners pinned | [Status](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/joint-lattice.json) · [80,789-byte PNG](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/joint-lattice.png) |

The polling script initially expected the 3D report's `ready` field in
both dimensions. The 2D report exposes `submitted_tick`, `shared_device`
and `error`. Both 2D cases consequently polled for 121 seconds, then
preserved the live status and framebuffer. The corrected analysis checks
those actual fields. The six cases reported no shader or pipeline errors.
[Original outcomes and corrected checks](2026-12-02-nexus-bevy-gallery-evidence/chrome-interactive/chrome-gallery-analysis.json)

Interactive screenshots establish browser presentation, elapsed simulation
and the displayed populations. Numerical parity uses separate timed
checkpoint requests and upstream measurements.
