# Bevy examples navigator and simulation previews

The published gallery previously served a two-column list of 29 text links.
Scene pages opened directly into a simulation, offered controls and diagnostics,
and had no link back to the catalog. The physics qualification already retained
an exact-tick PNG for each scene. The gallery now publishes a WebP preview for
each one.

All 29 source images are 2,400 × 1,560 native Bevy framebuffer captures
from the Linux GeForce RTX 4090 running Vulkan. The scheduled captures hid
the diagnostics HUD. The 17 material-point images come from the MPM
comparison matrix. Twelve rigid-body images come from the historical-scene
regression. Source images total 18,847,218 bytes. The previews retain the
whole frame and total 1,094,312 bytes. Planar Sand uses a 1,280-pixel-wide
image and the other scenes use 800 pixels. Each provenance entry identifies
the original PNG, tick, device, source and output hashes.
[Simulation qualification](2026-12-04-nexus-bevy-mpm.md) · [Preview provenance](2026-12-04-nexus-bevy-navigator-evidence/preview-provenance.json)

## Release design

The catalog contains direct HTML links to 29 distinct simulations, grouped into
seven rigid-body examples, seventeen material-point examples and five stress
tests. Two-dimensional and three-dimensional scenes share the same index.
Search and category/dimension selections update the URL. Returning from a
player restores the search, filters, document position and selected card.
The player reads the same catalog for its searchable switcher and neighboring
scene links. A static link at the top of every packaged scene returns to the
catalog, including when WebGPU initialization fails.

The poster in each player depicts a later, recorded physics tick. The interface
labels startup and removes the poster when the running application reports a
positive submitted tick. A scene change starts a fresh Bevy application at its
own URL. The web pages use the browser’s same-origin cache for shared assets.
[Source](https://github.com/VeoveoAI/nexus/tree/620aa5ff03163db926e442607fff2ba1a1e28144/crates/bevy_nexus3d/web)

GPT-6.2 Astra traced the capture provenance and reviewed the implementation
and rendered pages. GPT-6.2 Sol implemented the navigator. GPT-6 Luna packaged
the site and exercised it in the owner’s Chrome, reusing the approved relay.
Review of the first desktop and mobile screenshots caught HTML image dimensions
stretching the feature to 832 CSS pixels tall. Responsive card sizing and a
compact featured image brought the catalog into the opening viewport.

## Package and browser results

Both profiles ran through the repository packager using the warm Rust target and
real wasm-bindgen exports. SHA-256 comparisons matched the two shared solver
modules and all 29 independent solver modules to the previously qualified build.
The final CSS adjustment changed only the stylesheet in both packages. The
planar shared module is 89,554,241 bytes and the spatial module is 108,440,653
bytes. The 29 standalone modules total 2,881,465,260 bytes.
[Release staging hashes](2026-12-04-nexus-bevy-navigator-evidence/release-staging.json) · [Standalone comparison](2026-12-04-nexus-bevy-navigator-evidence/standalone-runtime-comparison.json)

Chrome decoded all 29 preview files. At 1,280 × 800 and in a 390 × 844 Chrome
mobile viewport, the first screen shows the featured Sand simulation, the search
box, both filter groups and scene cards. Neither viewport overflowed horizontally.
The catalog fetched zero WASM modules. Starting at `?q=all`, real clicks on 2D
and Material points narrowed seven matches to four and then three. Typing an
unmatched search showed the empty state, and the reset restored all 29 scenes.
[Desktop](2026-12-04-nexus-bevy-navigator-evidence/gallery-desktop.png) · [Phone viewport](2026-12-04-nexus-bevy-navigator-evidence/gallery-mobile.png) · [Cards](2026-12-04-nexus-bevy-navigator-evidence/gallery-cards.png) · [Image decoding](2026-12-04-nexus-bevy-navigator-evidence/preview-decode.json)

Direct entry to `dynamic-insertion-2d/?probe-ticks=1` fetched the selected poster
and the planar shared module. Chrome reported tick 1 with 53 bodies and 53
colliders after 1,647 ms in this cache-disabled localhost run. The poster had
been hidden and the Bevy canvas was active. The resource trace contains only
that scene’s WebP. [Direct navigation and resources](2026-12-04-nexus-bevy-navigator-evidence/direct-probe.json)

With 3D Material points selected, opening Jelly drop at scroll offset 330 and
using **All examples** returned all eight matches, the same offset of 330 CSS
pixels and keyboard focus on Jelly drop. A separate unmodified player link
opened 2D Sand emitter. Keyboard selection in the switcher opened 3D Jelly drop.
Chrome reported a live simulation for both and for the subsequent Back and
Forward visits. The standalone planar Dynamic insertion page also reached tick 1
with 53 bodies using its own bundle. The same controls appear in both packages.
[Scroll restoration](2026-12-04-nexus-bevy-navigator-evidence/nonzero-scroll-return.json) · [Keyboard and browser history](2026-12-04-nexus-bevy-navigator-evidence/picker-keyboard-history.json) · [Standalone trace](2026-12-04-nexus-bevy-navigator-evidence/standalone-scene.json)

The cache-disabled direct-entry probe also cleared Chrome’s HTTP cache once.
That operation applied to the owner's browser profile. Later measurements used
target-scoped settings and natural navigation.

Previous and Next traversed working scene URLs. The player retained its camera,
HUD, details, pause and single-step controls. The browser smoke tests exercised
the navigator and representative scene starts. The earlier platform matrix
remains the evidence for full-duration physics behavior across all 29 scenes.
[Live player](2026-12-04-nexus-bevy-navigator-evidence/jelly-drop-player.png) · [Previous and Next](2026-12-04-nexus-bevy-navigator-evidence/previous-next.json) · [Canvas controls](2026-12-04-nexus-bevy-navigator-evidence/live-controls.json)

## Cost of switching examples

One clean task tab on the same approved relay opened a new package alias and
followed the ordinary scene links. The network table uses Chrome DevTools
`loadingFinished.encodedDataLength`, including headers. Resource duration
measures loading the WASM resource, independently of scene startup and GPU work.

| Scene in click order | Origin of WASM bytes | HTTP bytes | WASM resource duration | First observed submitted tick |
|---|---|---:|---:|---:|
| Sand emitter, 2D | Localhost | 89,554,435 | 360.6 ms | 13 |
| Elasticity, 2D | Chrome disk cache | 0 | 163.2 ms | 7 |
| Jelly drop, 3D | Localhost | 108,440,848 | 480.6 ms | 14 |

All three simulations reported a shared Bevy/Nexus WebGPU device. Browser
Resource Timing independently reported zero transfer bytes for the second
2D scene. The earlier repeated-transfer observation came from a target with
cache-disabled debugger sessions attached and is excluded from this table.
These are single observations on the owner’s Mac. Mobile screenshots used
Chrome viewport emulation. The package regression fixture exercised publishing,
profile switching, aliases and failure preservation with synthetic build
commands. Runtime evidence above comes from the real packages.
[Network and simulation trace](2026-12-04-nexus-bevy-navigator-evidence/ordinary-scene-switch.json) · [Packaging regression](2026-12-04-nexus-bevy-navigator-evidence/package-fixture.log)

A separate capture shows the switcher searching for “sand” over the running
Jelly drop simulation with the original camera and live HUD. The picker
includes matches from scene names and descriptions.
[Open scene switcher](2026-12-04-nexus-bevy-navigator-evidence/scene-switcher.png)

The published fork branch `bevy-0.20.1` advanced from `2c8a43f` to
`620aa5ff03163db926e442607fff2ba1a1e28144`. A remote ref readback returned
the full release SHA. [Release commit](https://github.com/VeoveoAI/nexus/commit/620aa5ff03163db926e442607fff2ba1a1e28144)

At 20:49 UTC the existing local server atomically switched its gallery alias
from `gallery-c46fd55-mpm` to `gallery-620aa5-shared`. HTTP readback through
the stable address verified all 65 files (199,561,735 bytes) against SHA-256
in 0.271 seconds. The release contains 29 player pages, 29 previews, the
catalog, the stylesheet, the navigation module and the two JS/WASM pairs.
[Local gallery](http://127.0.0.1:8791/gallery/) · [Stable release receipt](2026-12-04-nexus-bevy-navigator-evidence/stable-promotion.json)

Chrome then opened the stable address, filtered to the nine planar material-point
examples and entered **Sand emitter** from its visible card. The player reported
five active bodies and submitted tick 12. **All examples** restored all nine
matches and the catalog again issued zero WASM requests. An earlier harness
attempt had selected a rigid-body card hidden by the material-point filter.
The corrected run checked the visible scene and the returned catalog state.
[Stable Chrome run](2026-12-04-nexus-bevy-navigator-evidence/stable-chrome.json)

A stable deep link with `?probe-ticks=1` reported both authored and submitted
tick 1 and five active bodies. [Exact-tick direct link](2026-12-04-nexus-bevy-navigator-evidence/stable-exact-probe.json)

## Independent evidence review

After the deployed probes, OpenCode ran `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`
in the existing review session for 261.7 seconds. The export identified the
requested model on all eight assistant messages. One file read and six shell
calls completed, with six shell exit codes of zero. The reviewer traced the
featured Sand preview to the original RTX capture and released file, checked
the 29 page/preview pairs, reconciled the return and transfer figures with the
browser traces and reviewed the scope of the screenshots. It reported no
material discrepancy. This was a read-only review of the engineering evidence.
[Tool audit](2026-12-04-nexus-bevy-navigator-evidence/review-tool-audit.json) · [Review](2026-12-04-nexus-bevy-navigator-evidence/review.txt)
