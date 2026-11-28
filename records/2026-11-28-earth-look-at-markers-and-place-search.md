# Earth: look-at views, markers, place search, and the globe's page controls

2026-11-28 (UTC), 15:20 to 17:00. Coordinator: Claude Code (Opus 5.5), no other agents; every browser and Hub step
was a script.

## The request

The owner asked for every interface improvement proposed for agents and people, except letting an agent see the
person's view, which was proposed as later work:
- **For agents:** a view that looks at a point, markers, and finding a place by name.
- **For people:** a loading screen, compass and top-down buttons, gliding and keyboard input, a copy-link button, and a
  search box.

## Finding behind the first item

`open_view` stood the camera `height` metres over the point it was given, looking `pitch` below the horizon. With the
defaults (1,500 m, −45°) and a 60° vertical field of view the screen spans 15° to 75° below the horizon, so the point
itself, 90° below, was off screen: an agent that sent a landmark's coordinates opened a view 1.5 km in front of it. This
followed from `Pose::from_view` and the field of view; it was not observed in a browser before the change.

## Changes

| Repository | Revision | What |
|---|---|---|
| VeoveoAI/veoveo-mcp-earth | `66421ad` | A view is the point looked at (`lat`, `lon`, optional `alt`), `range`, `heading` and `pitch` in the point's frame; without `alt` the globe puts the point on the surface it finds beneath it until the person moves. Up to 20 labelled markers, drawn on the page where their points fall. The address bar writes the point at the centre of the screen. Wheel and double-click zooms glide; arrows/W A S D move, + and − zoom, Q and E turn. The page has a loading screen, a compass, a top-down button and a copy-link button. `DESIGN.md`, the App and the skill follow |
| VeoveoAI/veoveo-mcp-earth | `2922927` | The page names its scripts and WASM with the build's digest (below) |
| VeoveoAI/veoveo-mcp-earth | `176c498` | `find_place` and the app origin's `GET /places?q=…` ask Google's Geocoding API with the installation's key. Each search is recorded as `earth.geocoding_request` before it is sent. Each place answers with its address, point and a view framed at 1.5 × the diagonal of Google's area for it. The page's search box flies there and marks it. Controls hand the keyboard back to the globe after a mouse click; E turns right |
| VeoveoAI/veoveo-mcp-earth | `5be81f7` | Looking straight down, the arrow keys move toward the top of the screen; a heading that rounds to 360 is written as 0 |
| VeoveoAI/veoveo-installation | `14455c5` | `vv-factory-map-tiles` also binds the key's placeholder at `GET maps.googleapis.com/maps/api/geocode/json`, strict |
| VeoveoAI/veoveo-template-installation | `67ffcc2` | The same profile, and its `DESIGN.md` paragraph |

Outside the repositories:
- **Google Cloud:** the installation's key ("bevy_3d_tiles P3DT dev", the same key as the installation's `.env` by
  SHA-256 prefix `0ecc14d4c4071efd`) is restricted to `tile.googleapis.com` and `geocoding-backend.googleapis.com`.
  The Geocoding API was already enabled on the project. A geocode of "Eiffel Tower" with the key answered `OK`.
- **The installation:** `veoveo-installer … apply --step profiles` from `14455c5` updated `vv-factory-map-tiles` to
  version 2, and a re-plan matched.

## Component evidence

Earth's gate on the Mac for each revision: rustfmt, clippy (workspace and `earth-viewer` on wasm32), cargo-deny,
cargo-hack, the release WASM, and the tests (46 at `176c498`, 48 at `5be81f7`). The new tests:
- **`earth-viewer`:** a view round-trips through the pose at five views including the whole Earth, with the point on
  the centre ray; the old default's geometry is checked; a glide starts and ends at its looks, turns the short way and
  rises between Stockholm and Paris; a pan keeps height and heading; looking straight down, a pan moves toward the top of
  the screen for three headings.
- **Server unit tests:** view and marker bounds, the query with form-encoded labels, query bounds, framing ranges, and
  a viewport's great-circle diagonal (368 m for Google's Eiffel Tower area).
- **`tests/places.rs`, against a local stand-in for Google:** `find_place` and `/places` send
  `/maps/api/geocode/json?address=Eiffel+Tower&key=PLACEHOLDER` and record one `earth.geocoding_request` for `tenant-a`'s
  `user-1` per search sent. `ZERO_RESULTS` answers an empty list, `REQUEST_DENIED` a 502 naming it without the key,
  and an empty query reaches nothing. No token gets a 401, a refusing ledger or a missing provider sends nothing, and
  `find_place` without the provider is an error.

## Deployed

Lore revisions `4ffe99f5…` (`66421ad`), `213a683f…` (`2922927`), `03f92970…` (`176c498`) and `0300fe44…` (`5be81f7`),
each verified by size and SHA-256 before the push and in a fresh clone, served 69 to 102 s after its push.

**A cache skew found on the way.** The first deployed run failed: `LinkError … __wbg_getAll_…: function import
requires a callable`. The owner's Chrome had paired the new WASM with its cached old glue:
- **What Chrome held:** a fetch through its cache returned `earth_viewer.js` modified 14:48:10 with no `getAll`; one
  bypassing it returned 15:23:16 with `getAll`.
- **Why:** Cloudflare in front of the app origin answers `.js` files with `cache-control: max-age=14400`, while the page
  and the WASM keep the origin's `no-cache`.
- **The fix (`2922927`):** `openshell/run` writes the build's digest into the page's script and WASM URLs.

**Through the Hub, from the owner's Computer with `veoveo-hub-sdk-cli`** (a deployed probe, no model):
- `earth__find_place {"query":"Eiffel Tower"}` answered one place, "Av. Gustave Eiffel, 75007 Paris, France", 48.8583701,
  2.2944813, view range 552 m at −45°. Its request went through OpenShell's binding at the new endpoint to Google.
- `earth__open_view` with a marker answered
  `…/?lat=48.858370&lon=2.294481&range=552.0&heading=120.0&pitch=-30.0&marker=48.858370%2C2.294481%2CEiffel+Tower`.

**In a new window of the owner's Chrome through the DevTools relay**, at `5be81f7`, 1728 × 941 CSS pixels:

| Step | Address bar after it | Page |
|---|---|---|
| Open `lat=48.858370&lon=2.294481&range=2500&heading=300&pitch=-30` with markers Eiffel Tower and Louvre | unchanged until input | `ready`; loading screen shown at 1.5 s, hidden after; Eiffel Tower dot at (864, 471), the window's centre; Louvre hidden (behind the camera) |
| Click, then E held 1 s | heading 357.7 (+58°), alt 140.2 m | |
| Compass | heading 0.0 | Louvre marker appears to the east |
| Double-click at the centre | range 2454 → 1213 m | |
| One wheel notch out | range 1633 m | |
| Top-down button | pitch −90 | |
| Arrow up held 1 s | lat 48.858192 → 48.872647, lon unchanged | |
| Search "Stockholm City Hall", Enter | `lat=59.327789&lon=18.055179&range=505.2&heading=0.0&pitch=-45.0` | one result, "Hantverkargatan 1, 111 52 Stockholm, Sweden"; flown to and marked at the window's centre |

No console error in the run. The copy-link button, clicked with a mouse event, showed "Link copied", and focus went
back to the canvas. An earlier version of that check also read the clipboard back, which waits on Chrome's
clipboard-read permission. The script was stopped and its tab closed; the prompt may have shown in that window.

## Not proved

- The usage ledger's `earth.geocoding_request` records in the deployed installation: the stand-in test shows a search
  is recorded before it is sent, and the deployed ledger was not read.
- The point settling on the surface in high terrain (such as Bogotá at about 2,600 m): until the tiles under the point
  load, the camera stands against the ellipsoid there. Not tested deployed.
- Touch and trackpad gestures beyond the wheel: unchanged and untested.
- After the 1,500 km flight from Paris to Stockholm the city was still coarse 12 s after arrival, as time to detail was
  measured before (`2026-11-28-earth-time-to-detail.md`).
- Links written before `66421ad` carry `height`, which the globe no longer reads; they open at the same point with the
  default range. No compatibility was kept, as the rapid-development rule says.
