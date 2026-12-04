# Public Bevy gallery on GitHub Pages

The public Nexus fork opens on `bevy-0.20.1`. GitHub’s repository API and Git’s
symbolic HEAD both confirmed the branch change. The fork's About website and
root README link directly to the HTTPS Pages project site. The default branch
was previously `main`, which tracks Dimforge.
[Open the gallery](https://veoveoai.github.io/nexus/) · [Fork](https://github.com/VeoveoAI/nexus) · [Fork settings](2026-12-04-nexus-bevy-pages-evidence/fork.json)

## Release

The shared gallery had already run through local browser qualification at
`620aa5ff03163db926e442607fff2ba1a1e28144`. GPT-6 Luna packaged that directory
from its verified per-file manifest. Two independently generated archives
were byte-identical. The published release contains one 30,193,338-byte archive,
with SHA-256 `fdef8eeb5ffb350a13ce99456f1362d292232e0077e67b79e70fd8b4a32d37f9`.
Extraction reproduced all 65 regular files and 199,561,735 bytes.
[Tagged gallery release](https://github.com/VeoveoAI/nexus/releases/tag/bevy-gallery-620aa5f) · [Release metadata](2026-12-04-nexus-bevy-pages-evidence/release.json) · [Archive verification](2026-12-04-nexus-bevy-pages-evidence/package-verification.json)

GPT-6.2 Sol implemented the Pages workflow. GPT-6.2 Astra configured the
repository, reviewed and pushed the workflow and dispatched it with
`release_tag=bevy-gallery-620aa5f`. The workflow checks the tag’s source
revision and the asset digest returned by GitHub, extracts the static package
and uploads it to the Pages deployment job. The `github-pages` environment
allows deployment from the Bevy branch. Maintainers can dispatch this workflow
again with a qualified release tag. New source pushes alone do not deploy.
[Workflow](https://github.com/VeoveoAI/nexus/blob/0f34c11e75ed74ad8280ed84494e61a3e71b6e3a/.github/workflows/bevy-gallery-pages.yml) · [Pages settings](2026-12-04-nexus-bevy-pages-evidence/site.json)

The final GitHub Actions run deployed from `0f34c11`. Its preparation job took 20 seconds and deployment took 12 seconds. The artifact contains the qualified build of `620aa5f`. [Deployment run](https://github.com/VeoveoAI/nexus/actions/runs/47425413289) · [Job results](2026-12-04-nexus-bevy-pages-evidence/deployment.json)

## Public verification

An HTTPS readback from the GitHub Pages domain fetched all 65 files in
22.047 seconds. Every response returned HTTP 200. Every SHA-256 matched
the local release manifest, including both shared WASM modules, the 29 scene
pages and the 29 previews. In the owner's Chrome 158, opening the public
catalog, filtering to 2D material-point examples and clicking Sand emitter
started ordinary WebGPU playback. The first recorded sample had authored and
submitted tick 13. Returning to the catalog restored the filters. The public
player run recorded no console errors or JavaScript exceptions.
[Public asset readback](2026-12-04-nexus-bevy-pages-evidence/public-asset-readback.json) · [Chrome trace](2026-12-04-nexus-bevy-pages-evidence/public-chrome.json) · [Public gallery screenshot](2026-12-04-nexus-bevy-pages-evidence/public-gallery.png)

The initial Jelly drop checkpoint submitted tick 1 but later timed out waiting
for its GPU observation. Chrome recorded a 44.41-second frame interval. In the
same task window, explicitly brought to the foreground, both public deep links
completed one exact checkpoint. The 2D Sand emitter recorded five bodies and
32 mapped bytes in 1.064 seconds. The 3D Jelly drop recorded 35,765 particles
and 92 mapped bytes in 2.894 seconds. Both reported a shared Bevy/Nexus device,
authored and submitted tick 1, and an empty error field. These are startup and
readback times on this browser. The timeout’s cause was not independently
established. The public catalog reported 29 unique scenes including a featured
link to one of the cards, with zero simulation modules requested. Full physics
comparisons remain in the earlier gallery qualification.
[Foreground checkpoints](2026-12-04-nexus-bevy-pages-evidence/public-foreground-retries.json) · [Prior timed-out observation](2026-12-04-nexus-bevy-pages-evidence/public-status-inspection.json) · [Gallery qualification](2026-12-04-nexus-bevy-navigator.md)
