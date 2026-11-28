# Earth: time to detail at the opening view

2026-11-28 (UTC), 12:00 to 13:00. Coordinator: Claude Code (Opus 5.5), no other agents; every run below was a script.

## The question

At the opening view, 800 m over Stockholm at pitch −35°, the deployed globe showed one blurred tile for 30 to 60 s
and then the whole city at once (`2026-11-28-earth-session-renewal-and-no-logo.md`, "Time to detail"). The owner
agreed to two first steps: ask for the detail CesiumJS asks for, and measure where the time goes.

## Changes

| Repository | Revision | What |
|---|---|---|
| VeoveoAI/bevy_3d_tiles | `9802879` | `Tiles3dSets::load_stats`: tiles rendered by tree depth, loads in flight, wanted loads not started by priority (urgent, frontier, normal, preload), coverage; test `load_stats_report_rendered_depths_and_waiting_loads`; 164 library tests and the fork's other checks pass |
| VeoveoAI/veoveo-mcp-earth | `fcf0369` | The tileset's screen-space error threshold is 16 CSS pixels × the device-pixel ratio (the crate's default is 10 physical pixels); the console gets `earthViewerProgress` once a second while tiles stream; `DESIGN.md` states both. Gate: rustfmt, clippy native and wasm32, cargo-deny, cargo-hack, 37 tests, the release WASM |

## Measurement

A native harness (`tiles_harness/src/bin/ttd.rs` in the session's scratch space) includes `earth-viewer`'s own
`camera.rs` and `geo.rs` and reproduces the opening view: the same pose, 60° field of view, near plane, floating
origin and the crate's default configuration (16 concurrent loads), in a 1728 × 941 window at scale factor 2
(3456 × 1882 physical pixels, as the owner's browser window). It talks to Google directly with a developer key and
prints `load_stats` once a second. A is the crate's threshold, B is 16 CSS pixels (32 physical). Two rounds each:

| | Detail (depth > 15) first on screen | Settled (nothing in flight or waiting) | Tiles decoded | Tiles on screen, deepest level |
|---|---|---|---|---|
| A, round 1 | 47.0 s | 49 s | 681 | 495, depth 25 |
| A, round 2 | 47.0 s | 50 s | 682 | 496, depth 25 |
| B, round 1 | 4.0 s | 15 s | 168 | 117, depth 22 |
| B, round 2 | 4.0 s | 12 s | 168 | 117, depth 22 |

What A does for 44 seconds: from 3 s to 45 s the same 23 tiles, all at depth 8 or shallower, stay on screen while
16 loads are in flight and up to 453 wait (almost all `normal`, the final cut). The crate's replace rule holds the
coarse ancestors until the cut beneath them can paint, and that cut is 681 tiles away. B starts the same way but its
cut is a quarter of the size; at 5 s detail already covers the edges of the screen while the centre is still coarse.
The settled frames of A at 60 s and B at 20 s show the same city; A is sharper only in the nearest buildings.

Both variants move about 13 to 15 tiles a second with 16 loads in flight, natively and straight to Google, as the
deployed globe did in the browser. The 47 s is the crate's rule and the tile count, not Hub's path.

## Deployed

Lore revision `d881f76a…` (GitHub `fcf0369`), 57 files and 1,603,938 bytes verified by size and SHA-256 before the
push and in a fresh clone of it, served 101 s after the push. One run in a new window of the owner's Chrome, through
one DevTools connection, browser cache off, no input, 1728 × 941 CSS pixels at ratio 2:

| After navigation | Globe's progress |
|---|---|
| 5.6 s | `started` (the 29 MB WASM fetched and running) |
| 7.0 s | `ready`: 14 tiles on screen, depth ≤ 5 |
| 9.6 s | 40 tiles, depth 16, at the bottom right; the centre still a coarse tile (screenshot at 10 s) |
| 10.6 s to 17.7 s | 41 to 42 tiles on screen; 16 in flight, 6 to 72 waiting |
| 18.7 s | 112 tiles: the centre swaps in one step |
| 19.2 s | settled: 117 tiles, depth 22, nothing in flight; the whole city (screenshot at 20 s) |

From `ready` to settled is 12.2 s, as natively. Before this change the same view, opened the same way, was still the
coarse tile 30 s after `ready` and in full detail at 60 s (`2026-11-28-earth-session-renewal-and-no-logo.md`). After
19.2 s the camera moved to 2.25 km with no input from the script, someone using the window; the run's later numbers
are not used.

## Not proved

- Where the time of one tile goes on the deployed path (Cloudflare, Hub's admission, the forwarder, OpenShell's
  proxy); natively, straight to Google, the rate per load slot is about the same.
- Centre first: at 5 s natively and 10 s deployed, B has detail at the edges of the screen and not yet at its centre,
  which swaps in one step at the end. The crate orders loads by
  distance with an angular factor, and completes whole subtrees before swapping; nothing here changes that.
