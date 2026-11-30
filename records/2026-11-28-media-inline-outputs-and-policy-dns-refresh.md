# Media stores inline outputs, and a Computer's connections survive an expired DNS mapping

Jonathan Larios asked his agent to OCR documents with Media and embed them. On 2026-11-26 (UTC) it found
`media__models` and `media__model_schema` but no `media__run`, one `media__model_schema` call failed with
`EACCES: Was there a typo in the url or port?`, and three `embedding__embed` calls failed. Four defects were
fixed and deployed on 2026-11-27/28 (UTC); a security advisory and an upstream OpenShell fix were taken on the way.

## What was wrong

| # | Defect | Evidence | Cause |
|---|---|---|---|
| 1 | Media accepted and billed runs it could not finish | WaveSpeed, called directly with Artifact-signed inputs: `paddle-ocr` `output_format: markdown` answers a `.md` URL on the allowed CDN; `output_format: json` and `openai-whisper-turbo` answer an inline JSON object | `Prediction.outputs: Vec<String>`: an object made the provider's event fail to parse (`ProviderRejection::Malformed`), so the run would wait out its 2-hour deadline as `generation_unresolved` after the provider billed; a non-URL string failed as `output_not_stored` |
| 2 | Media's skill and docs describe `run` to callers who cannot see it | His role is `member` (no risks); `media.generations.run` declares `billed`; Hub's `granted_permissions` grants a permission only when a held role allows every risk, so `tools/list` omits it | By design in Hub; the skill did not say so, and his agent concluded the tool was unpublished |
| 3 | `EACCES` between OpenCode and Hub | Audit: 8 of 8 `model_schema` calls reaching Hub succeeded; the error string is ext-tasks' `MCP client request failed` over a socket error | Reproduced (below): OpenShell's policy-DNS mapping expires after its TTL (at most 30 s, no grace) while Bun keeps the synthetic address for its own fixed 30 s; a new connection after expiry was denied `transparent_tcp_mapping_denied`, which the broker returns as `EACCES` |
| 4 | Embedding answered a caller's own bad URL as an internal error | Embedding's log: `runtime rejected input before inference (source_origin)` as `-32603`; Hub recorded `upstream_failure` | `is_input_error` left out the `source_*` codes |

## Changes

| Repository | Commits | What |
|---|---|---|
| veoveo-mcp-media | `88df138`, `9c90a07`, `100e6ff` | Outputs are `PredictionOutput` (string or JSON value); an `http(s)` URL is fetched as before, other text stored as `text/plain` (`output-{i}.txt`), other values as compact `application/json` (`output-{i}.json`); `md`, `txt`, `json` extension guesses; the skill and instructions say `run` needs a role that allows billed tools; a fake `fake/image-to-text` model and tests in both completion modes; design updated first |
| veoveo-mcp-embedding | `b134c07`, `caeb77b` | `invalid_source`, `source_origin`, `source_redirect`, `source_size` answer `-32602`; `source_refused` (every refusing status, an expired signature and an outage alike), `source_encoding`, `source_timeout`, `source_unavailable` stay `-32603`; design updated first |
| VeoveoAI/OpenShell | `38628d8` on `main` | Backport of upstream `4b433e6e3` "refresh expired policy DNS mappings on connect (#5650)": a new connection to an expired, policy-backed mapping refreshes it through the trusted resolver and validates the new addresses; a failed refresh denies and never dials expired addresses. Adapted to the fork's native service ingress |
| veoveo-core, veoveo-hub-sdk, veoveo-mcp-artifact, veoveo-mcp-thumb, veoveo-mcp-usd | `d8b0e6f`; `109da84`; `b002c16`; `7ae5482`, `5accc53`; `3910495` | `url` 2.5.9 for RUSTSEC-2026-0592 (stack overflow in `Url::origin()` on nested `blob:` URLs), published 2026-11-20, which failed every gate's `cargo deny`. Each repository pinned `url = "=2.5.8"`, so the pins moved in dependency order; Thumb's first commit pins core, the SDK and `url` for its contract only, and the second regenerates its lock with the new Artifact and USD |
| BiomaAI/veoveo-installation | `22cebeb`, `5434ccd` | Media and Embedding images and revisions; `openshell-supervisor` from `38628d8` (gateway, sandbox runtime and chart stay at `5f630f42`); `computer-v1`'s release note; provenance and difference rows |

Every repository's `docker build --target check .` passed on macOS and on Linux before its push: core 373 tests,
SDK 388, Embedding 42, Artifact 126, USD 693, Thumb 38, Media 77; all with `advisories ok`. The OpenShell run
(`os-sync.sh gates deny images`) passed format, lockfiles, clippy, helm and markdown; its tests fail only
`endpoint_selector_single_star_crosses_path_separators` and
`confined_listener_peers_are_limited_to_this_network_namespace`, the two that fail on the deployed `5f630f42`
and on unmodified upstream v0.1.9; `supervisor-network`'s 1,778 tests also pass on macOS.

## Deployed

| Step | Result |
|---|---|
| `platform-servers` at `22cebeb` | Media `sha256:fa43b70b0b42…` and Embedding `sha256:2e211cde7022…` recreated in 17 s and 18 s; both "registered with the Hub"; Media's catalog refreshed with 1,177 models |
| `openshell` at `5434ccd` | Helm revision with supervisor `sha256:53dcf9f8d454…` (`0.1.10-dev.77+g38628d8a8`); the gateway pod rolled, every sandbox kept running |
| `templates` at `5434ccd` | `computer-v1` version `0689a152ddd5`, whose "What's new" names the `EACCES` fix |
| plan after | 15 of 18 steps match; `lore`, `hub` and `hub-control-plane` differ as they did before this work (other deployments, and the installer's expired sign-in) |

## Measured after deployment

Probes ran as `rozgo@bioma.ai` from that person's Computer (`c4itoit73lpkaheav7u`) through
`veoveo-hub-sdk-cli` under `openshell sandbox exec`, with no model calls. Inputs were a 1240×820 PNG with known
text (39,014 bytes, SHA-256 `48922bd1efa8…`, artifact `01a21f31-fadf-75f2-8bfa-98b4431adf35`) and 6.08 s of
synthesized speech (37,197 bytes, SHA-256 `67c931ea6c2d…`, artifact `01a21f32-6368-7ad2-a93a-3a0cba0b36a7`),
each signed by `artifact__create_download` right before the run; WaveSpeed fetched both well within the 5-minute
signature, which binds no headers.

| Probe | Result |
|---|---|
| `media__run` `wavespeed-ai/paddle-ocr` `{"output_format":"json"}` | Task `01a21f63-8b71-7f63-a90c-a5a06000a57c`, prediction `bcae904b41f6…`, succeeded by event in 26.4 s; one output, `application/json`, 1,926 bytes, artifact `01a21f63-d13e-7d13-9673-f44743c06e6b`, read back through Artifact (SHA-256 `4a14f89392e0…`); actual USD 0.01 |
| `media__run` `wavespeed-ai/openai-whisper-turbo` | Task `01a21f63-f648-7371-ac30-40ca8a71299b`, succeeded by event in 12.1 s; `application/json`, 145 bytes, artifact `01a21f64-0665-7763-878e-d5a4f9138247`: `{"duration":6.08,"language":"en","language_probability":1,"text":"This is the Viavia Transcription Probe. Invoice 4471 is due on December 15th."}`; actual USD 0.0049 |
| `embedding__embed` with an image URL off the storage origin | `-32602 … source_origin; inference not started; zero actual usage recorded` |
| `embedding__embed` with one text item | `google/embeddinggemma-2`, 128 dimensions |
| DNS expiry, before: 150 s of 8 parallel new connections every 400 ms from `/usr/local/bin/opencode` (Bun 1.4.4, `BUN_BE_BUN=1`) to a path the policy does not admit, so the proxy answers and nothing reaches Hub | 3 of 2,160 failed `EACCES: Was there a typo in the url or port?` at 16.2, 46.7 and 107.5 s; the supervisor logged `DENIED /usr/local/bin/opencode(0) -> 198.18.0.2:443 [reason:transparent_tcp_mapping_denied]` each time |
| DNS expiry, after the Computer restarted on supervisor `53dcf9f8…` | 2,128 of 2,128 connected (403 from the proxy); no `EACCES`, no mapping denial; 9 `Policy DNS mapped veoveo.bioma.ai` publications in the window |

Before the fix, direct WaveSpeed calls (no Media) cost USD 0.01 (`paddle-ocr` markdown), 0.01 (json) and
about 0.004 (whisper-turbo).

## Computers

| Computer | State |
|---|---|
| `rozgo@bioma.ai` (`c4itoit73lpkaheav7u`) | Restarted through its own `console__computer {"restart":true}`; new sandbox in 11 s on supervisor `53dcf9f8…` |
| Jonathan Larios (`c2sfyi6eerlbr5p4uei`) | Restarted the same way at 00:24:59 UTC, as the owner allowed; on supervisor `53dcf9f8…`. His OpenCode had made calls at 00:07–00:15 UTC, so a session in progress may have been interrupted |
| `alex.rozgo@vrx.group` (`cdjdlsct62djm3cnhv5`) | Not restarted: in its exec sessions `COMPUTER_HUB_REFERENCE` is unset (it is set in the other two), so its CLI cannot call Hub; it shows the update and takes the new supervisor at its next restart |
| Jonathan Flores, Josue Mejia | Not running; they start on the new supervisor |

## Unplanned work and its causes

- RUSTSEC-2026-0592 blocked every gate; the `url` cascade above is the fix, with no advisory exception.
- Three Media tests counted the fake catalog (3 models); they now count `fake::registry()`.
- The sweep's image smoke for Embedding failed with `write /dev/stdout: broken pipe` (`--help | head -1` under `pipefail`); the same checks passed without the pipe (help, uid 10001, revision `caeb77b`) and the image was pushed by hand, its registry digest verified.
- The Helm upgrade rolled the gateway and ended the box's `kubectl port-forward svc/openshell 18443:8080`; it was started again and `templates` applied.
- Upstream already had the DNS fix, so it was backported instead of the grace period first proposed.

## What this does not prove

- No model-driven acceptance (OpenCode) was run; the probes call the tools directly.
- Only `paddle-ocr` (json) and `openai-whisper-turbo` ran through Media; markdown OCR was observed only from WaveSpeed directly. Other text-producing models (captioners, `any-llm`, `subtitle-ocr`, moderation) were not run. An inline output larger than the SDK's 1 MiB callback bound is still refused.
- Jonathan's role is unchanged (`member`): he still cannot see `media__run`.
- Documents are still not searchable by their text: Artifact indexes a PDF or text file by name and metadata only.
- The fork's `cargo deny` fails on RUSTSEC-2026-0592 and RUSTSEC-2026-0600 (`openssl-tls` trusts OpenSSL's default CA store) in its own dependencies, as the deployed `5f630f42` would today. Hub, console, Time, n8n, the template, Repo and Simulation still pin `url` 2.5.8 and fail `cargo deny` until they take core `d8b0e6f` and the SDK `109da84`.
