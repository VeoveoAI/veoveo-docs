# Rust source links for the public Bevy gallery

The gallery exposes the Rust scene implementation from every catalog card
and every simulation page. “Rust source ↗” opens the matching file in a new
tab. The GitHub URL pins the full packaged commit, so readers see the scene
setup and systems used by that release. [Public gallery](https://veoveoai.github.io/nexus/) · [Example scene source](https://github.com/VeoveoAI/nexus/blob/d59aea20950b1c3d116620655b33d33287db6865/crates/bevy_nexus2d/examples/scenes/sand_emitter_2d.rs)

GPT-6.2 Sol implemented the static source links. GPT-6 Luna packaged the
release using the warm Rust target, verified the 29 catalog links and 29
player links against the shared runners and checked the package archive
after extraction. The two wasm-bindgen JavaScript files, two WASM modules
and all 29 capture files matched the preceding release. Shared and standalone
layout checks with synthetic build commands also exercised source exports
and Git checkouts. GPT-6.2 Astra checked the 29 remote Git blobs against
the packaged commit and dispatched GitHub Pages with the new release tag.
[Package checks](2026-12-04-nexus-gallery-source-links-evidence/package-verification.json) · [Remote source tree](2026-12-04-nexus-gallery-source-links-evidence/github-source-tree.json) · [Release](https://github.com/VeoveoAI/nexus/releases/tag/bevy-gallery-d59aea2)

The release archive is 30,196,605 bytes. GitHub returned SHA-256
`b461c597f3b6cc81a078aedd69852d9c5ec902a234bb8d0cd7febe7fd58e6461`.
[Release digest](2026-12-04-nexus-gallery-source-links-evidence/release.json) · [Deployment run](https://github.com/VeoveoAI/nexus/actions/runs/47429432335)

Public HTTPS readback of the canonical catalog and all 29 player pages
took 1.765 seconds. The catalog exposed 29 distinct scene routes and 29
source links. Each player returned HTTP 200 and linked to the same source
file as its corresponding catalog card. [Public HTML readback](2026-12-04-nexus-gallery-source-links-evidence/public-html-readback.json)

A real mouse click in the public Sand 2D player opened the pinned
`sand_2d.rs` GitHub page in a new tab. After closing that tab, Chrome
retained the original player URL, canvas and completed tick-1 simulation
state. An early check saw the new tab at its provisional `about:blank` URL.
The final check read the destination and document title after navigation.
[Public source click](2026-12-04-nexus-gallery-source-links-evidence/public-player-click.json) · [Public player screenshot](2026-12-04-nexus-gallery-source-links-evidence/public-player-sand2d-d59aea2.png)
