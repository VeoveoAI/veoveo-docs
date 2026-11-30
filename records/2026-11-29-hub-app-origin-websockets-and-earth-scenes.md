# Hub app origins carry WebSockets; Earth draws scenes of entities with scripted cameras

2026-11-29 (UTC), 20:40 to 22:30. Coordinator: Claude Code (Opus 5.5), no other agents. Every build, check, deploy and
probe was a script with a log. Plan: [section 22](../PLAN.md#22-earth-scenes-of-entities-and-cameras-over-websockets).

## The request

The owner asked Earth to draw what an external driver feeds it, without Earth knowing what the things are:
- an aircraft, the owner's `RQ-180.glb`, flown by a driver;
- cameras that follow, ride or watch any entity, set up by scripts;
- models read from Lore, as the USD server reads scenes;
- nothing added to `open_view`, and nothing hardcoded about aircraft or cameras.

They rejected server-sent events as a stand-in for WebSockets. The Hub's app origins answered 501 to an upgrade only
because their first version (`9401175`, 2026-10-30) did not carry one.

## Changes

| Repository | Revision | What |
|---|---|---|
| VeoveoAI/veoveo-hub | `87595cc` | App origins forward WebSocket upgrades through reqwest's own upgrade, joined byte for byte. An opening with a session cookie needs `Origin` exactly the app origin; a request without a session that carries `Authorization: Bearer` is admitted by that token through the profile its audience names. An open WebSocket, and any answer still streaming, admits its person again every five seconds by reads alone (the session or the token's revocation and family, the person's selection, the `app_origin` requirement) and ends on a refusal or the credential's expiry. At most 32 WebSockets per server. `DESIGN.md`'s server app origins say so |
| VeoveoAI/veoveo-hub | `db0dca8` | `curve25519-dalek` 5.1.0, past RUSTSEC-2026-0620, which cargo-deny raised on the day and which reached the Hub through core's `veoveo-audit` |
| VeoveoAI/veoveo-installation | `df85c95` | The lock names Hub `db0dca8` and its image |
| VeoveoAI/veoveo-mcp-earth | `4ac8069` | `/scenes/{name}`, a scene's WebSocket on the app origin, in memory per tenant; `/lore/{repository}/{branch}/{path}`, a `.glb` read through the Hub's files route as the person; `crates/earth-scene`, the messages and their bounds |
| VeoveoAI/veoveo-mcp-earth | `9f28c0d` | `crates/earth-drive`, the reference driver: a Rhai flight script fed to a scene as the person signed in with the SDK's CLI; `deny.toml` takes Rhai's `tiny-keccak` (CC0-1.0) and `smartstring` (RUSTSEC-2026-0249, unmaintained, no vulnerability) |
| VeoveoAI/veoveo-mcp-earth | `1e12e1e` | The globe draws a scene's entities, its models lit by a sun only they see; the Rhai camera host with `follow`, `orbit`, `mount` and `tower`; mounts read from each model's glTF cameras; the camera menu, selection by a click, and the scene and camera in the address bar |

Hub `main` moved from `4f61a94` by fast-forward through `2acc3a2`, `32c1680`, `7b37215` and `f6db705`, which the box
already ran from the unmerged branch `fix/caller-repository-text-metadata`, then the two commits above. The change was
made on that running revision so the deploy rolled nothing back.

Weighed and declined, on the owner's question: `transforms` (a tf2-style frame tree), `sguaba` and `geo3d`. Bevy's
hierarchy and Earth's geodesy cover what the globe needs; the record of that reasoning is the conversation, not a design.

## The model

`/Users/rozgo/Downloads/RQ-180.glb` (6,751,616 bytes, Blender glTF I/O 1.7.33) is a showcase scene: two aircraft, a
160 m mirrored ground plane, weapons, and a 25 s animation of the control surfaces, gear doors and wheels. A Blender script,
kept with the model, made `models/rq-180.glb`:
- the first aircraft alone, its front turned onto glTF's +Z (a top-view render showed the nose on Blender's +X first);
- the gear up, from the animation's middle frame, which side renders showed;
- an unscaled root, since the imported root carries a scale of 9.26 × 1.49 × 20.1 that skewed turned children;
- three glTF cameras as mounts: `nose` (0, 0.4, 9.77) ahead; `sensor` (0, −2.53, 4.17) 30° down; `tail`
  (0, 7.23, −27.27), 10° down.

The result is 3,704,696 bytes, 7,258 vertices and 5,218 triangles, with no animation.

## Component evidence

| Gate | Result |
|---|---|
| Hub `db0dca8`, `docker build --target check .` | Mac: 560 passed, 2 skipped, 222 s; box: 560 passed, 2 skipped, 283 s |
| Hub's new test | Over a real TCP listener: a WebSocket with the session and no or a sibling `Origin` is refused 403 and reaches nothing; with the app's `Origin` it echoes through, with a forwarded bearer that is not the session; a second one beyond the limit (1 in the test) answers 503; a profile's bearer without a session reaches the server, which never sees that token; a bearer for no profile answers 401; after the session's family is revoked the streaming answer ends with an error and the WebSocket closes, both within a few 100 ms re-admissions, and a new opening answers 401 |
| Earth `9f28c0d` | Mac and box: 60 tests passed |
| Earth `1e12e1e` | Mac: 70 passed, 50 s; box: 70 passed, 53 s |

The first Earth gates failed on what the change brought in, and were fixed before any push:
- a unit test that built a reqwest client without the crypto provider, which passed under `cargo test` and not under
  nextest's process per test;
- cargo-deny on Rhai's two dependencies above;
- `serde_json`'s `arbitrary_precision`, which a dependency of the server turns on, broke serde's internally tagged enums
  in `earth-scene` (numbers arrived as maps). Messages are now read by `type` first, and the crate's tests run with that
  feature on.

The globe's release WASM grew from 59,565,018 to 62,466,626 bytes (+4.9%), 10,683,646 bytes gzipped.

## Deployed

- **Hub:** image `sha256:fd13a622…`, built on the box in 152 s and pushed. The box's disk stood at 85.8%, over the build
  script's 80% stop; pruning Docker's build cache older than a day and unused images older than a week brought it to 72%.
  No one's files under `~/k3s-builds` were touched. The installer's `plan` showed the box's tree also differs from the live
  cluster at OpenShell, Lore, templates, two platform servers and the control plane; only `apply --step hub` ran, in 25.3 s.
  After it, a bearer for no profile on `earth.apps.veoveo.bioma.ai` answered the new `app-origin-bearer-refused` problem.
- **Content:** a new Lore repository `earth-content` of the owner's, id `4006d4132238ad92e9ed67da432937fc`, revision
  `40014709…`: the model, the example flight and the Blender script, four files and 3,710,392 bytes, verified by size and
  SHA-256 in a fresh clone.
- **Earth:** `9f28c0d` as Lore revision `7295ea25…` at 22:03:10, then `1e12e1e` as `5264a6cc…` at 22:15:41, each verified in
  a fresh clone by the publish script.

## Not proved

The browser, driver, Cloudflare and Lore-read checks ran on 11-30: [the follow-up record](2026-11-30-earth-scene-in-the-browser-nose-first-and-smooth.md).

- The browser check in the owner's Chrome: the DevTools relay waits on the owner's approval of a new connection.
- The driver's bearer path through Cloudflare and the Hub: the owner's SDK CLI sign-in on the Mac expired on 2026-11-02,
  and `earth-drive` stopped before connecting with that cause.
- Cloudflare's tunnel carrying the WebSocket upgrade to the Hub's Apps listener.
- Lore's files route under a person's `local` profile token, which the driver path would use.
