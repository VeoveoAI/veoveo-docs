# Earth: gaps on screen load first, and the one-frame camera jump

2026-11-28 (UTC), 14:00 to 15:10. Coordinator: Claude Code (Opus 5.5), no other agents; every run below was a script.

## The reports

1. While moving to a new place, parts of the view stayed empty while finer tiles arrived elsewhere. The owner asked
   whether missing tiles load before tiles that only add detail.
2. While zooming with the wheel, the map jumped for a split second, looking closer or further, then back. The owner
   recorded it (`Screen Recording 2026-11-28 at 15.36.14.mov`, 11.2 s, 597 frames, the deployed globe at `7aed4b2`
   over Miami, 2,995 m, heading 282°, pitch −20°).

## Diagnosis

**Gaps.** The crate (`traversal.rs`) ranks loads Urgent, Descend (refinement frontier), Normal (the cut), Preload, each
tier nearest first with a malus toward the screen edge. A footprint no tile paints because nothing coarser is loaded is
Urgent. But when finer tiles of the same parent are already on screen, kicking rule 1 keeps them and leaves the new
siblings' footprint empty, and those siblings queued at Normal: behind the frontier anywhere in view and behind tiles
nearer the centre. Panning brings new area in at the edges, beside detailed tiles. The scheduler also never cancels
a wanted request in flight (16 slots), and re-sorts everything else every frame. A scratch test of one view after a pan
ranked the two gap tiles last of eight, behind detail for an area already painted coarse.

**Jump.** Frame-by-frame, the recording has six frames that differ from both neighbours about twice as much as the
neighbours differ from each other (frames 221, 241, 250, 288, 315, 325); in each the whole map is drawn several
kilometres closer and the frames around it nearly match. Earth placed the camera in `Update` with no order against the
crate, and moved the floating origin there (when the ground under the camera strays 2 km, or a twentieth of the
height). The crate re-places every tile when it sees a new origin, and selects from the camera's `GlobalTransform` and
`Frustum`, which Bevy brings up to date only after `Update`. In a frame where the crate ran first, the tiles were placed
against the old origin under a camera placed against the new one: the map offset by the origin's move for one frame.

The crate also draws an incoming coarser tile over its outgoing finer tiles for one frame when zooming out, a
deviation its own tests accept (`coarsening_swap_never_shows_a_hole`). That is a z-shimmer, not a jump, and is not
changed here.

## Changes

| Repository | Revision | What |
|---|---|---|
| VeoveoAI/bevy_3d_tiles | `e2c5b84` | A load whose tile fills a gap beside finer tiles on screen is Urgent, nearest first, no edge malus; where a coarser loadable tile can fill a footprint nothing paints, that tile alone is raised; `Selection::gaps` and `Tiles3dLoadStats::gaps` count them. Tests `gaps_on_screen_load_before_detail`, `coarse_painted_area_has_no_gap`, and gap assertions in two kicking tests; 166 library tests and the fork's other checks pass; `VEOVEO_FORK.md` records it |
| VeoveoAI/veoveo-mcp-earth | `1b636c9` | `control` and `place_camera` run before `Tiles3dSet::Receive`, and `place_camera` writes the camera's `GlobalTransform` and `Frustum` with its `Transform`; the progress message carries `gaps`; the pin moved to `e2c5b84`; `DESIGN.md` states all three. Gate: rustfmt, clippy native and wasm32, cargo-deny, cargo-hack, tests, the release WASM |

## Measurement

### The jump, natively

A native harness (`tiles_harness/src/bin/jump.rs`, scratch) includes Earth's `camera.rs`, `geo.rs` and `sky.rs`, copies
its origin rule and wheel step (15 % of the distance to the ground under the centre), and opens the recording's view
straight to Google in an 864 × 470 window. After 25 s it zooms out 12 notches and in 12, one notch every third frame,
twice, frame-locked, saving every frame: 272 frames, 33 origin moves. Since the camera moves only on notch frames, the
frame after an origin move shows the same camera:

| Camera placed | Origin moves | Moves whose frame differs from the next by > 5 grey levels | Median difference |
|---|---|---|---|
| after the crate's Drive (forced) | 33 | 33 | 23.1 |
| in `Update`, unordered (Earth before) | 33 | 2 | 1.3 |
| before the crate, with transform and frustum (Earth now) | 33 | 0 | 1.0 |

The forced order reproduces the recording's frames (the map drawn closer for one frame). Natively the unordered build
mostly ran in the good order; in the browser it did not, as the recording shows.

### The jump, deployed

Lore revision `e9c1e383…` (GitHub `1b636c9`), 59 files and 1,614,373 bytes verified by size and SHA-256 before the push
and in a fresh clone of it, served 102 s after the push. In a new window of the owner's Chrome through the DevTools
relay: the recording's view, ready, 15 s to settle, then 48 real wheel events at the centre (12 out, 12 in, twice, 60 ms
apart) while Chrome's screencast sent 776 frames in 7.85 s (99 a second, the display at 120 Hz). The same test as above
found no one-frame transient among the 122 frames with motion (the highest ratio 0.51; a jump scores over 1.3); the
recording had six among 328. No console error.

### Gaps, natively

`tiles_harness/src/bin/pan.rs` (scratch): Earth's opening view (Stockholm, 800 m, pitch −35°) in a 1728 × 941 window at
scale 2, the detail threshold 16 CSS px, camera placed as Earth now does. After 25 s it pans in one second 2.5 km east
while turning 40°, holds, and does it again at 60 s. A is `e2c5b84` with the raise removed (gaps still counted), B is
`e2c5b84`; runs A, B, A, B, each settled before the first pan:

| | Pan 1: gap-seconds | Pan 1: last gap filled after the pan | Pan 2: gap-seconds | Pan 2: last gap filled |
|---|---|---|---|---|
| A, round 1 | 40.4 | 9.2 s | 65.6 | 12.1 s |
| A, round 2 | 43.3 | 10.3 s | 77.6 | 12.6 s |
| B, round 1 | 6.3 | 1.5 s | 31.8 | 8.8 s |
| B, round 2 | 10.0 | 2.9 s | 32.0 | 14.2 s |

Gap-seconds is the gap count integrated over time. In A the count stays at 5 to 7 until the queue drains, 11 to 12 s
after the pan; in B it falls to 4 or fewer within 2 s. In B's second pan one gap stays for 8 to 13 s while loads are in
flight. All 16 slots were busy for the first 9 to 10 s of each second pan in both variants.

## Not proved

- What holds the last gap in B's second pan: a slow request, a nested tileset whose subtree has to load level by level,
  or waiting for a slot that requests already in flight hold. The crate cancels none of them for a gap.
- The jump in the deployed build by the origin's moves themselves: the page does not log them; the native run with the
  same wheel pattern moved the origin 33 times, so missing all of them at 99 of about 120 frames a second is unlikely.
  That is an inference.
- Gaps in the deployed build: the progress message now reports them, and no deployed pan was measured.
