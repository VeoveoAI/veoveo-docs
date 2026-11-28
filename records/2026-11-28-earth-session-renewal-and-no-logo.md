# Earth: holes after an overnight session, renewal, and no logo of the crate's own

2026-11-28 (UTC), 11:25 to 12:30. Coordinator: Claude Code (Opus 5.5), no other agents. Every browser
step was a script over Chrome DevTools in the owner's Chrome; no model drove the globe.

## The report

The owner left the deployed globe (`2d7fc82a…`, GitHub `8896b43`) open over Stockholm, moved the camera, and the
tiles disappeared one after another into black holes. The owner also asked why a Google logo sat in the corner.

## Diagnosis

Read-only, from the owner's tab: V8 replays a page's console on `Runtime.enable`, and the page's resource timings
hold its first requests.

| Measure | Value |
|---|---|
| Console messages replayed | 808 |
| `P3DT session established` | 00:48:06 UTC, once |
| `failed terminally: http error: status 400` | 751 (387 `.json`, 364 `.glb`), 11:23:24 to 11:24:10 UTC, 10.59 h after the session opened |
| Sessions in the 751 failed URLs | one, `S1` (22 characters) |
| Resource timings (the buffer's first 245 entries, the page's first 24 s) | 243 × 200: the root, and 242 files under `S1` |

Replayed from a tab of our own on the same origin, three of the failed URLs answered
`400 {"error":{"code":400,"message":"Request contains an invalid argument.","status":"INVALID_ARGUMENT"}}`,
Google's answer passed through by the forwarder, in 337 to 899 ms. One new root request (a billed session) showed:

| Probe | Result |
|---|---|
| Root's child URIs | 120, every one embedding its `session` (88 `.json`, the rest `.glb`) |
| A nested tileset's child URIs | 341, none embedding a session |
| A failed file under `S1` | 400 |
| The same file under the new session | 200 |
| The same file with no session | 400 |

So Google had ended `S1` some time in the 10.6 hours the page sat open; this proves neither Google's session
lifetime nor when it ended. The holes follow from three behaviors of upstream `bevy_3d_tiles`: a live (Google)
source never retries a failed request; a failed tile is terminal; and the traversal counts a failed tile as
settled (`traversal.rs`, `TileContent::settled`), so its parent does not paint over it. Renewing alone would not
have been enough, since the root's child URIs embed `S1` and upstream keeps a session the URI carries.

The logo was the crate's: on wasm, `update_google_logo` added a `#tt-google-logo` element loading Google's wordmark
from `www.gstatic.com` while Google content rendered.

## Changes

| Repository | Revision | What |
|---|---|---|
| VeoveoAI/bevy_3d_tiles | `a9f7f64` | The logo element and its system removed; `TilesetCredits` keeps the lines and `google_visible` for the host |
| VeoveoAI/bevy_3d_tiles | `5e615a4` | `LiveSession::read`: a sessioned request answered 400 renews the session once, shared by every request that failed under it (`renew`, one root request at a time, generation-counted), and retries; the current session replaces one a URI embeds |
| VeoveoAI/bevy_3d_tiles | `6321c20` | A request cancelled while it waits for another request's renewal reports the cancellation, not its earlier 400 (found in the deployed run below) |
| VeoveoAI/veoveo-mcp-earth | `ef2d6e7`, `f42c6ba` | The pin moved to each; `DESIGN.md` states the renewal and that the crate draws no logo |

`VEOVEO_FORK.md` records both as carried changes.

## Component evidence

- The fork, as its CI runs: rustfmt, clippy with all features and warnings denied, 163 library tests, both wasm32
  checks. New tests, against a local stand-in for Google that opens a session per root request and ends one on
  demand: an expired session renews once and the request retries, including a URI embedding the old session (the
  renewal is a budget-charged root request); 12 concurrent failures share one renewal; a failed renewal returns the
  request's own 400 and a 404 or sessionless request never renews; a request cancelled mid-wait, after its 400,
  reports the cancellation.
- Earth's gate on the Mac: rustfmt, clippy (workspace, and `earth-viewer` on wasm32), cargo-deny, cargo-hack, 37
  tests, and the globe's `wasm-release` build. The release WASM holds `P3DT session renewed` once and neither
  `tt-google-logo` nor `googlelogo`.

## Deployed

Lore revision `6db22aaa…` (GitHub `ef2d6e7`), 57 files and 1,601,474 bytes verified by size and SHA-256 before the
push and in a fresh clone of it, served 101 s after the push.

A run in our own window of the owner's Chrome (`deployed-01`). After the page's first tiles, the script itself
answered Google's `400 INVALID_ARGUMENT` to every request under the page's session, a synthetic stand-in for
Google ending it, since Google cannot be made to end one on demand:

| Phase | Tile requests | Answers |
|---|---|---|
| Load: ready 7.09 s after navigation | 213: the root, 212 under `S1` | 209 × 200; 6 cancelled |
| After the synthetic expiry at 17.22 s, five wheel zooms | 328: 18 under `S1`, the root once, 309 under `S2` | the 18 injected 400s; 299 × 200; `P3DT session renewed` at 17.74 s, once |

No tile failed terminally. The page held no `#tt-google-logo` and no Google image; its body was `CANVAS#globe`,
`DIV#no-webgpu` and the module script. Five `renewal failed: request aborted` warnings showed requests cancelled
mid-wait returning their 400, fixed in `6321c20`.

A second run (`diag-01`) measured the page itself: 120.5 frames a second, visible and focused, 1728 × 941 at
device-pixel ratio 2; 758 tile requests, 434 × 200, 342 cancelled, no 4xx. Between 7.97 s and 21.9 s the camera
went from 800 m to 264 km and back with no input from the script, and moved again after its one drag: someone was
using the window. Left alone for 60 s (below), the camera did not move. The first run's page restart at 33.6 s,
which nothing in the page does, is likely the same; that is an inference.

Lore revision `14f870ed…` (GitHub `f42c6ba`, the fork's `6321c20`), 57 files and 1,601,474 bytes verified the
same way, served 103 s after the push. The same run (`deployed-02`), through one DevTools connection:

| Phase | Tile requests | Answers |
|---|---|---|
| Load: ready 6.46 s after navigation | 210: the root, 209 under `S1` | 205 × 200; 3 cancelled |
| After the synthetic expiry at 16.57 s, five wheel zooms | 261: 19 under `S1`, the root once, 241 under `S2` | the 19 injected 400s; 230 × 200; 18 cancelled; renewed at 17.13 s, once |
| One drag | 237, all under `S2` | 237 × 200; no root request |

No tile failed terminally, no renewal warning, one start of the page, no logo element.

### Time to detail

The screenshots of both runs showed one coarse tile, blurred across the screen. Without input, at the opening view
(800 m over Stockholm, pitch −35°), screenshots of the page:

| After ready | Tiles answered 200 | Screen |
|---|---|---|
| 5 s | 137 | one coarse tile |
| 15 s | 273 | one coarse tile |
| 30 s | 528 | one coarse tile |
| 60 s | 792 | the city in full detail |

A viewport override, a new window or a tab made no difference (12 s after ready, each coarse; 223, 243 and 225
tiles). The crate paints an ancestor until the whole cut beneath it can paint, and Google's tileset is many levels of
grafted tilesets whose interior tiles have no content, so a view reaching the horizon swaps from the coarse tile to
full detail at once, here between 30 and 60 s. This is the crate's refinement rule, not the renewal; it is not
changed here.

## Not proved

- Renewal against Google ending a real session: the expiry above was the script's. Google's session lifetime is
  not measured: more than the first minute, at most 10.6 hours.
- A usage record for each renewal in the deployed ledger; the forwarder records any request without `session`, as
  before.
- The cause of the restart in the first run.

## Browser access

Chrome asks the owner to allow every new DevTools connection, and each script made one. The workspace now has
`tools/devtools-relay/`, which holds one approved connection and relays it on `127.0.0.1:9334`; `AGENTS.md` says to
go through it.
