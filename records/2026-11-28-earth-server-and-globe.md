# Earth: the server, the globe and the Map Tiles key in custody

2026-11-28 (UTC), 22:40 on the 27th to 01:00. Coordinator: Claude Code (Opus 5.5); one research
agent (Sonnet) read the operator procedure from records and box scripts, read-only. No model
drove the globe or the tools; every call below was made by a script.

## What was built

| Repository | Revision | What |
|---|---|---|
| [VeoveoAI/bevy_3d_tiles](https://github.com/VeoveoAI/bevy_3d_tiles) | `5fdbbe8` over upstream `a6a9407` | The fork, with two carried changes recorded in its `VEOVEO_FORK.md`: a keyless live session under a forwarder's mount (`P3dtParams::api_key` optional, `P3dtParams::base_url`), and a Draco decoder base the page sets (`window.__tt_draco_base`) |
| [VeoveoAI/veoveo-mcp-earth](https://github.com/VeoveoAI/veoveo-mcp-earth) | `c878a0c`, then `8896b43` | The server (slug `earth`, permission `earth.globe.view` with risk `billed`, port 8809, app origin), the globe crate `earth-viewer`, the factory files and the gate |
| [VeoveoAI/veoveo-template-installation](https://github.com/VeoveoAI/veoveo-template-installation) | `d7292bb` | The grantable profile `vv-factory-map-tiles` and its line in the design |
| [BiomaAI/veoveo-installation](https://github.com/BiomaAI/veoveo-installation) | `e15f7e0` | The profile enabled, and `factory.providers` granting it to Earth's repository |

The fork's checks, as its CI runs them: rustfmt, clippy with all features and warnings denied,
159 library tests (one new), and both wasm32 checks, all passing. Earth's local gate on the Mac:
rustfmt, clippy for the workspace with all features and for `earth-viewer` on wasm32, both with
warnings denied, cargo-deny, cargo-hack on each feature, and 37 tests: 20 unit tests, 4 MCP tests
through the SDK's test Hub, 2 forwarder tests behind the SDK's authentication against a local
stand-in for Google, 2 configuration tests and 9 camera and geodesy tests. `docker build --target
check .` was not run.

## Component evidence on the Mac

- The globe's release build (`wasm-release`): 136 s cold; `earth_viewer_bg.wasm` 29,001,505 bytes,
  6,765,263 gzipped.
- `examples/local_globe` served the app origin at `http://localhost:8809` behind the SDK's
  authentication. `/`, `/earth_viewer.js` (gzip copy, 19,093 bytes), `/shims.js` and
  `/draco/draco_decoder_gltf.wasm` answered 200; `/tiles/v1/2dtiles/x` answered the forwarder's
  404 problem.
- A real request through the forwarder, `GET /tiles/v1/3dtiles/root.json?key=BROWSER_SENT_THIS`
  with a developer key: 200, `application/json`, 64,625 bytes in 0.263 s, the root tileset of
  Photorealistic 3D Tiles; the browser's `key` was dropped, and the stand-in ledger printed one
  session for the test user.

## Deployed

The box `rozgo-sim-pc`, gateway `k3s-user`, operator `rozgo@bioma.ai`.

1. **Profile.** `openshell profile lint` then `import --global` of `factory-map-tiles.yaml`. The
   installer's plan then showed the live profile without `credential_binding.strict`, which the
   import had not kept; `veoveo-installer apply --step profiles` updated it, and the plan matched.
2. **Provider.** `vv-factory-map-tiles` created in `vv-factory`, resource version 1, credential key
   `GOOGLE_MAPS_API_KEY`, the value passed only on standard input from the operator's file. The key
   is a Google Maps Platform key restricted to `tile.googleapis.com`, created for this in project
   `veoveo-490617` (key `c43aadf3-b75c-4d78-8edd-f8239299a074`).
3. **Repository.** From the owner's Computer (`c4itoit73lpkaheav7u`, Lore identity
   `624e4793-…`), `console__create_repository` created `veoveo-mcp-earth`,
   `a7b11f8dbd4f07e0d3685e30a447acca`. Revision `402bf031…` held GitHub `c878a0c`: 57 files,
   1,600,547 bytes, each verified by size and SHA-256 before the push and again in a fresh clone of
   the pushed revision.
4. **Serving.** `console__watch`, then status every 30 s: revision `402bf031…` served about nine
   minutes after the watch, with `ungrantedProviders: ["vv-factory-map-tiles"]`, since the grant
   was not yet published.
5. **Grant.** The installer's stored sign-in had expired (2026-11-27 17:50 UTC); `login.sh` through
   `ssh -L 3211` signed in through the owner's Chrome session without a prompt. The plan of
   `hub-control-plane` showed one difference, `factory.providers[2]`, and apply published revision
   `gcp-01a21f8b-63c8-7751-95cd-92e55673bc15` in 1.7 s without restarting Hub. The plan of the `hub`
   step showed an unrelated difference, the declared Hub image `1907d5b8…` against the running
   `9754db5d…`; it was not applied.
6. **The grant's push.** Revision `2d7fc82a…` (GitHub `8896b43`, the forwarder's log lines) made a
   new sandbox and served 433 s after the push, with `ungrantedProviders: null`.

### Deployed probes

| Probe | Result |
|---|---|
| `GET https://earth.apps.veoveo.bioma.ai/` without a session, as a page load | 303 to `https://veoveo.bioma.ai/app-origins/earth?path=%2F%3Flat%3D…`; without page-load headers 401 |
| `earth__open_view` through the Hub as the owner, `{lat:48.8584, lon:2.2945, height:600, heading:300, pitch:-25}` | `url` `https://earth.apps.veoveo.bioma.ai/?lat=48.858400&lon=2.294500&height=600.0&heading=300.0&pitch=-25.0`, `app` `ui://earth/globe`; 560 ms with the CLI's start |
| `tools/list` and `read ui://earth/globe` as the owner | `earth__open_view` listed with `_meta.ui.resourceUri` `ui://earth/globe`; the App read as `text/html;profile=mcp-app`, 8,408 bytes, with the bridge |
| In Earth's sandbox, `GOOGLE_MAPS_API_KEY` | A 62-character placeholder, `openshell:resolve:env:v<19 digits>_GOOGLE_MAPS_API_KEY`, not the key |
| `curl --http1.1` there, the root with the placeholder in `key` | 200, 64,625 bytes, 0.293 s: the proxy put the key in |
| The same with a literal `key` | 403 `credential_placeholder_required`; the gateway logged `DENIED … engine:credential-binding` |
| The placeholder at `/v1/2dtiles/createSession` | 403; the gateway logged `DENIED … engine:l7` |
| The same root request over HTTP/2 (curl's default) | `curl: (92) HTTP/2 stream 1 was not closed cleanly: CANCEL`; the forwarder's client speaks HTTP/1.1 and is not affected |

## Not proved

- The globe in a browser, locally or deployed: the owner's Chrome asks to allow each DevTools
  connection, and three attempts (two of the local globe, one of the deployed one) waited without an answer. Nothing here shows the WASM starting, the
  tiles rendering, the controls or the address bar following the view in a browser; the camera's
  math is proved only by its unit tests.
- The forwarder on the app origin end to end (the Hub's per-request admission in front of tile
  traffic, and its rate), and a usage record in the deployed ledger.
- The App opening the globe from a host with `ui/open-link`.
- The architecture diagram does not show Earth yet.
