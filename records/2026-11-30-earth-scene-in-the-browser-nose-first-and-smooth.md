# Earth's scene in the browser: the aircraft flies nose first and moves smoothly

2026-11-30 (UTC), 04:35 to 05:05. Coordinator: Claude Code (Opus 5.5), no other agents. It follows
[the scenes' first record](2026-11-29-hub-app-origin-websockets-and-earth-scenes.md), whose browser and driver checks
had not run.

## What ran

- **Driver:** `earth-drive` on the Mac flew `flights/circle.rhai` into scene `drive-1` through
  `wss://earth.apps.veoveo.bioma.ai`, using the owner's SDK CLI sign-in, which they renewed (valid until 2026-12-07).
  - It joined at 04:35:50 and stayed connected through Cloudflare and the Hub's 5-second re-admissions.
  - When the Earth deploy below restarted the server, it got 502 and retried every 2 s. It joined again on its own once
    the new version served.
- **Browser:** the owner's Chrome, through the DevTools relay. The first relay, started on 11-29, had exited at
  23:17:05 with a WebSocket error while waiting for approval. A new one connected at 04:35:44.
- This proves four of the first record's open items:
  - the driver's bearer path;
  - Cloudflare's tunnel carrying the WebSocket upgrade;
  - the globe's own WebSocket on the session;
  - the model read through `/lore/…`: 200, `model/gltf-binary`, 3,708,048 bytes on the wire, in 8.7 s.

## What the owner saw, and the causes

The owner, watching the globe, reported that the aircraft seemed to fly backwards, flickered, and was jumpy from every
camera. Their report and the first screenshots agree:
- **Nose mount:** filled with the aircraft's own underside.
- **Tail mount:** looked 26.7° down instead of 10°, with the aircraft 308 px above and 320 px right of centre.

| Cause | Evidence |
|---|---|
| The prepared model's nose was on glTF −Z. The Blender script turned it a quarter turn the wrong way: the top render it relied on has Blender −Y up and −X to the right, and was read as an ordinary map view | A Blender check measuring the mesh: the published file's +Z end was 40.02 m wide (the wingtips) and its −Z end 4.61 m (the nose) |
| Poses reached the page late and in bursts, and the page showed each entity only 100 ms behind its newest pose. When nothing newer had arrived, the aircraft held still, then jumped | 20 s in the owner's Chrome: 515 of 600 poses arrived. Arrival gaps had a 95th percentile of 111 ms and a maximum of 152 ms. Lateness behind the fastest pose had a 95th percentile of 81 ms and a maximum of 178 ms. 34 gaps were missing two poses and 5 were missing three or more. The page drew at 120 fps (median 8.3 ms per frame) |
| The server spaced the poses it kept by arrival time (1/60 s) and kept the first of a burst, so poses that arrived together were dropped, the newest among them | `scenes.rs` |
| Cameras read each entity's pose from the previous frame, while models were drawn at this frame's | The system order in `globe.rs` |
| The page timed poses on Bevy's virtual clock, which drops time when a frame takes longer than 250 ms | `scene.rs` |

Turning off Nagle's algorithm in the driver changed nothing measurable: 515 poses again, with 31 gaps of two missing
poses and 7 of three or more. The bursts form after the driver. Where exactly was not measured; see below.

## Changes

| Where | Revision | What |
|---|---|---|
| Lore `earth-content` (`4006d413…`) | `3df86285…`, from `40014709…` | `models/rq-180.glb` with its nose on +Z (3,704,704 bytes). The mounts are unchanged, now at the real nose, belly and tail. `tools/prepare-rq-180.py` turns the model +90°. A new `tools/check-front.py` measures which end is the nose. All 5 files (3,712,736 bytes) verified by size and SHA-256 in a fresh clone |
| VeoveoAI/veoveo-mcp-earth | `7345913` | **Server:** keeps up to a second's allowance of poses, refilling at 60 a second, so a burst is kept whole. **Globe:** times poses on the page's real clock; shows each entity behind its newest pose by the most a pose was lately late plus the time since the pose before (at least 100 ms; held for 10 s after a pose raises it, then halving every 10 s); moves toward a new delay at a tenth of real time; resolves poses before the camera's script runs. **Driver:** sends without Nagle's algorithm. `DESIGN.md` says each of these |

## Component evidence

| Gate | Result |
|---|---|
| `docker build --target check .`, Mac | 73 tests passed, 22 s (incremental in the build's cache mounts) |
| `docker build --target check .`, box | 73 tests passed, 27 s |
| New tests | Timing: a steady stream is shown 100 ms behind; a stream with every sixth pose 90 ms late and two in fifteen lost, as measured, waits for no pose after 3 s and never steps back; the delay returns to 100 ms once the stream steadies. Server: three poses at once are all kept, a hundred at once keep sixty, and the allowance refills |

## Deployed

- **Publish:** `7345913` was published as Lore revision `05188191…` at 04:54:13.
- **Serving:** the app origin answered 502 at 04:55:31 and served build `bfe1f8253592ed28` at 04:56:11.

| Probe, owner's Chrome, scene `drive-1` | Result |
|---|---|
| Stream, 20 s | 540 of 600 poses arrived. Lateness: 95th percentile 76 ms, maximum 178 ms. 13 gaps were missing one pose and 24 were missing two. The loss is now upstream of the browser, not at the server's limit |
| Motion, camera still, 15 s, the marker's position on every frame | 1,801 frames. The longest still run was 25.4 ms; every still run is about one frame (16.7 ms), so the globe draws at about 60 Hz. Speed over 100 ms windows: 1st percentile 8.1 px/s, median 9.1, 99th 10.1. No hold, no jump |
| Cameras | **Nose mount:** pitch 0.0°, ahead, with nothing of the aircraft in view. **Sensor:** pitch −28.3°. **Tail:** pitch −9.5°, the model's 10° in an 18.4° bank, with the marker at the centre horizontally and 70 px below centre, where the mount's geometry predicts 69 px. Follow, Tower and Orbit keep the aircraft centred. No console warnings |

The motion probe ran only on the new build, so there is no "before" figure from it. The before evidence is the stream
measurement and the owner's report.

## Not proved, and next

- **Where the bursts form.** Lateness and loss are unchanged by the driver's TCP setting. Two senders on the path
  leave Nagle's algorithm on, because axum 0.8.9's `serve` sets `TCP_NODELAY` only when asked: the SDK's hosting
  server, through which Earth sends, and the Hub's Apps listener. Turning it on in both is the next measurement. Not
  done here; it changes two more repositories and the Hub's deploy.
- **The driver's own timer.** macOS may coalesce the timer of a process in the background. Not measured.
- **Flicker.** The owner's report of flicker was not reproduced by measurement. The nose mount inside the aircraft's
  body, now gone, is one likely cause.

## Then: a swarm, tinted red and blue

The owner asked for more vehicles, flying as a swarm, in two groups tinted red and blue. Earth still knows nothing of
teams: an entity gets an optional `tint`, and the driver decides what it means.

| Where | Revision | What |
|---|---|---|
| VeoveoAI/veoveo-mcp-earth | `ac774a6` | **Message:** `entity` takes an optional `tint`, `#rrggbb`, refused unless it is one, read back in lowercase. **Globe:** each mesh of a tinted entity's model takes its own copy of its material, with the base colour multiplied by the tint in linear light (instances of one file share their materials). A new tint makes a new instance. The marker's dot and the label's edge take the tint, and a selected entity keeps its tint with a ring. **Flight:** `flights/swarm.rhai` flies two swarms of eight, red clockwise at 600 m and blue counter-clockwise at 700 m, 2.3 km apart, so the circles cross. Each aircraft keeps a wedge slot (80 m back and 90 m out per row) and wanders around it, turning, pitching and banking with its wandering. `DESIGN.md` says each of these |

| Gate or probe | Result |
|---|---|
| `docker build --target check .` | Mac: 75 tests passed, 28 s. Box: 75 passed, 29 s |
| New tests | The swarm: 16 aircraft, 8 per tint, every pose valid, and no two within 60 m (one and a half times the 40 m span) over five minutes sampled twice a second. A tint reads back in lowercase; four malformed tints are refused |
| Deploy | Lore revision `4420d6d0…` at 05:32:36; build `9b2091d5a6d559ab` served at 05:34:26 |
| Driver | `swarm.rhai` on scene `swarm-1`, 16 entities at 30 poses a second each |
| Owner's Chrome | 16 markers with the two tints; one model download per page load for all 16 instances; no console warnings. Follow cameras on Red 1 and Blue 3 show the red and blue models. An overview from 7.5 km shows both swarms |
| Motion, 16 aircraft, camera still, 15 s on Red 1 | 1,803 frames. One still run of 41.3 ms; all others last one frame. Speed over 100 ms windows: 1st percentile 7.2 px/s, median 9.0, 99th 10.1 |

The first overview drifted from the asked 7,500 m range to 2,300 m. A repeat logged what the page received: 31 trusted
input events, 4 key presses and 27 pointer moves. That was the owner's own input reaching a window the check had brought to
the front, which also took a few keystrokes meant for something else. The checks no longer bring their windows to the front.
At 7.5 km a swarm's labels overlap one another.

## Then: labels that do not pile up, off by default

| Where | Revision | What |
|---|---|---|
| VeoveoAI/veoveo-mcp-earth | `03f22ee` | Labels never cover one another. Each frame they are placed in order: the selected entity, then labels already shown, then the nearest. A label left out returns only once it is 4 px clear |
| VeoveoAI/veoveo-mcp-earth | `5b8834c` | Labels are off by default. The selected entity's label shows, and so does the label of the entity under the pointer (the same 24 px pick a click makes). The labels button or `L` shows every label that fits, and the address carries `labels=1`. A label's box is its drawn size, which the page measures once per text |
| VeoveoAI/veoveo-mcp-earth | `3d185b0` | A labelled marker draws above markers showing only a dot, and the selected one above all |
| VeoveoAI/veoveo-mcp-earth | `555abb5` | The swarm test holds each aircraft within 1.9 km of its side's centre (measured: at most 1,814 m) |

| Probe, owner's Chrome, `swarm-1` | Result |
|---|---|
| `03f22ee`, sizes estimated from character counts | 19 overlapping label pairs in 150 samples. The drawn labels were 21.4 px tall against an estimated 20, so the estimate was replaced by measurement |
| `5b8834c` | Default: 16 on screen, no labels. Hover over Red 3: only Red 3 labelled, and nothing once the pointer leaves. Button: pressed, `labels=1` in the address, 3.6 labels on average and 0 overlapping pairs in 50 samples. `L`: off, and `labels=1` removed |
| Deploy | `5b8834c` served build `4ec78c3818d477b9` from 06:04:54. `3d185b0` changed only the page, whose build digest covers the compiled globe, so the digest stayed the same; the served page was checked for the new rule |
| Interruption | Another session restarted the Hub during the first check. The driver got 404 and joined again on its own; the check window, left open by the failed check, was found by the session attached to it and closed |

## A video of Earth

The owner asked for a short video of Earth's features: the vehicles, switching cameras and sensors, and how the server
works. Output: `~/Movies/earth-mcp/earth-mcp-overview.mp4`, 64.5 s, 1920×1080, H.264, 1,935 frames, silent.

- **Footage:** two takes of the deployed globe in a window of the owner's Chrome, through DevTools' screencast, with
  real mouse and key events logged with their times and places. An overview take of 20.4 s and a camera take of 79.1 s
  were each encoded at their real timing into a 30 fps recording. All cuts, ripples at the logged clicks, and captions
  are in the fframes crate, which reads the recordings at run time.
- **The edit:** title ("EARTH MCP"; the platform's name stays out, since it is white-labelled); a diagram of how a pose
  travels, with one bracket naming the WebSocket, `/scenes/{name}`, from the driver through the Hub and Earth's server to
  the globe, which runs on the viewer's browser GPU (WebGPU), with models from Lore; the swarms, "Drawn by your browser's
  GPU"; picking Red 1; then follow, mount nose, sensor, tail, orbit and tower; and `cameras/mount.rhai`. The owner
  dropped a labels section as too obvious. Captions are worded from `DESIGN.md`.
- **fframes:** `cargo-fframes` 1.4.0's project did not compile, because `fframes-media` 1.4.1, a patch release, changed
  a type that `fframes` 1.4.0 uses. 1.4.0 also cannot play a range out of the middle of a file. The project therefore
  pins `fframes` 1.4.2-rc.11, whose `Clip` does.
- **A recording pitfall:** the first camera take emulated a device pixel ratio of 1.2 on the owner's 2× display. The
  globe drew at the real ratio while its overlay used the emulated one, so every marker sat at 1.67× its aircraft's
  place. The owner saw it in the recording window. Normal tabs are unaffected: the earlier tail-mount check matched
  within 1 px. Re-recorded at the display's own ratio of 2, with screencast scaling to 1920×1080, the markers sit on
  their aircraft.
- **Pops:** `inspect --pops` reports only the footage's own one-frame changes, which are the menu highlight, Earth's
  instant camera switches, and tiles sharpening. One pop of the edit's own, a marker appearing abruptly, was fixed.

## Then: the final cut, and Earth's `main` on the factory

- **The final cut** replaces the 64.5 s cut above: `~/Movies/earth-mcp/earth-mcp-overview.mp4`, 78.0 s, 1920×1080,
  2,341 frames. It is re-cut from takes recorded later in the day, adds a shot from below and behind a red aircraft
  with the blue swarm crossing above it against the sky, and ends on two Rhai scripts, the swarm flight's `pose` and
  the mount camera's `frame`, under "Flights and cameras are Rhai scripts". The flights were not changed for the
  footage: `flights/swarm.rhai` in `555abb5` is the one in `ac774a6`'s swarm.

| Gate or probe | Result |
|---|---|
| `docker build --target check .` at `555abb5` | Mac: 83 tests passed, 145 s. Box: 83 passed, 22 s |
| Publish | `555abb5` (a test and `DESIGN.md` only since `3d185b0`) pushed to Lore `veoveo-mcp-earth` as `cea324a3…` from the owner's Computer; read back, 85 files byte for byte |
| Deploy | The factory applied `cea324a3…` and served it 69 s later, phase `ready`, no restarts |
| Origin | A navigation with no session: 303 to the Hub's `/app-origins/earth` |

**Running from `main`, read at 20:16 UTC:** Earth serves Lore `cea324a3…`, which is GitHub `main` `555abb5`. The Hub
runs `49d53d6` (image `67e7b9d8…`, the installation lock's), which is on Hub `main` and includes `db0dca8`'s app-origin
WebSockets. Lore runs `344647cd` (image `4a4a99b0…`), Lore `main`'s head. Hub `main` is one commit past what runs,
`c98d7e8`, another session's work that it has not deployed yet.

**Not running:** the swarm driver. The SDK command line's sign-in has no refresh token left: its renewal at 16:23:31 UTC
was sent and its answer lost, and the Hub turns a refresh token over on every renewal. It needs a new `login`. The
driver also exits when a renewal fails instead of retrying; neither is changed here.
