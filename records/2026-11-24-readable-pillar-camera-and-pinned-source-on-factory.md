# Pillars opens on a camera the reviewer can watch

Rozgo can read one recording from Alex’s four-trial Pillars batch. The Simulation run list now selects that recording, trial 2, for Rozgo. Alex owns all four and gets trial 0. Both people can open the same saved event, follow the run to Alex’s exact project revision, and open that revision’s shared library in the Repo Files gallery. [Pillars trial 2](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002) · [Alex’s project](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=55a164b326fc0d5b8c26158eb91a863c&revision=ed643d002ce103a1044676a4804d82c32c462b91a437c491ec1e2615a90f6eaf&scenario=scenarios%2Ftag-pillars.json) · [Pinned library gallery](https://veoveo.bioma.ai/apps/repo/activity?view=files&repository=11f87ec3020fba766819ac5e44e1f8e8&branch=%40821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370&revision=821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370)

## Deployment

GPT-6.1 Sol prepared Simulation source `5343ec0d3dddd164f8657b196f2f2d7842ffe82d`. GPT-6 Luna checked 86 source files after the build. The Rust suite passed 132 library and 31 scenario tests. The JavaScript suite passed 114 tests and skipped one. The build and Clippy succeeded. Luna published a 19-path delta of 178,068 bytes, SHA-256 `e700163f09d59246dbb11f487ad762e191a2233960a651ad3dd4337dbcaa0e4d`, and read the changed files back from Lore. The worker image manifest is `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. [Worker’s four measured physical endings](2026-11-24-four-independent-camera-endings.md)

Factory previously served `756ea5b543d0e4cfc02a44ae2aa04e1cc3965f6b2765bb5c9aa6afa96a341e0d`. The publisher’s readiness watch lost its SSH connection during rollout. A separate native status call returned applied and serving revision `96f6d7fbccb56a631367ee2d402827e9f7f60f3dbb3a4d107a0d1611ab2c2c19`, sandbox ready, with no Factory failure. The release was published once.

## Two reviewers opening the same saved trial

Through each person’s own Computer, Luna verified its identity, read `ui://sim/runs`, inspected the saved report, resolved assets for trials 2 and 0, inspected trial 2’s native point, then found the report on the first page of `sim__list_runs`. The App resource from both Computers had 415,988 bytes and SHA-256 `00d0abbf78e1301998c69ef9cd670fdcc79ed4ab3cff9b4f94700d4ebecfabda`. The source link came from executing the served App’s URL-builder on each actual report projection. Each library link addressed the same immutable repository revision in the Files gallery.

| Caller | Default film in the list | Trial 2 | Trial 0 | Asset, history and list calls | Total including resource and report |
| --- | --- | --- | --- | ---: | ---: |
| Rozgo | Trial 2 | Readable | No recording returned | 15.441 s | 17.146 s |
| Alex | Trial 0 | Readable | Readable | 12.226 s | 13.756 s |

Both callers received native point `run-d6357b2ca6948e2400000000000000f1:73` for trial 2 in report `01a20be4-ec5a-7702-86b7-70457da423e0`. These measurements exercise hosted discovery, grants, native history and the App’s source-link code. Rendering the selected film, event seeking and opening the Files gallery by clicking the new controls in signed-in Chrome are still outstanding. The earlier signed-in warehouse playback is recorded separately. [Verified warehouse playback](2026-11-23-synchronized-recording-review.md)
