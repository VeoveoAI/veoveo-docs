# Four Go2 trials ended at different times in the same GPU run

The four worlds ran in one Isaac Lab worker on the reference RTX 4090. One finished all 24 simulated seconds. Two stopped when the Blue robot left the court, and one stopped when Blue fell. Each camera’s last frame and its Axionomy trial report identify the same physics step. This was a component run on the [authored sideline court](2026-11-24-open-court-sideline-project.md). A hosted Task and an App recording for this case remain outstanding.

| Trial | Seed | Observed ending | Simulated seconds | Last physics step | NVENC frames | MP4 bytes |
|---|---:|---|---:|---:|---:|---:|
| 0 | 17 | Blue left the court | 20.215 | 4,043 | 406 | 2,790,095 |
| 1 | 27183 | Blue fell | 14.365 | 2,873 | 289 | 1,967,984 |
| 2 | 31415 | Blue left the court | 12.525 | 2,505 | 252 | 1,620,215 |
| 3 | 16180 | Completed 12 rounds | 24.000 | 4,800 | 481 | 3,307,666 |

GPT-6 Luna ran the compiled Rust `GameBatch` bridge and private Python worker. Both roles used the Go2 URDF `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3` and checkpoint `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The controller and arena bytes came from Rozgo’s authorized Computer. The simulation server source was `5343ec0d3dddd164f8657b196f2f2d7842ffe82d`. The worker used runtime source `ded1a1c1322ea5b6492b90bdcfc79f8f46451074` and registry image digest `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. The project scenario SHA-256 was `9d3bf0aa83f2821c1740128b08d6eb1934da8b9c30b6280def514289eeccd93d`.

The component invocation was `3e9e3b96-330a-4d1f-989f-1614014ce975`. The bridge accepted 15 presentation replies in 132.904 wall seconds and exported an Axionomy snapshot with SHA-256 `f81b3fd4fdca2f0eb21d53fa741514d37adb66f456d6a21043d115156e0cd365`. The aggregate mission status was `interrupted`. The worker and bridge both exited successfully. GPT-6 Astra independently compared all four terminal observations with their capture metadata and final frame-map entries, and hashed the original MP4s. Each capture reported 1280 × 720 at 20 fps, EGL rendering, CUDA input to NVENC and zero raw pixel transfers to the host.

Two earlier test-driver assumptions surfaced during qualification. One driver omitted the newly required per-world round boundaries and stopped before any physics. An older Rust bridge then compared every camera against the shared physical clock, which rejected a valid response after one trial reached a boundary between camera samples. Luna called the candidate server’s actual presentation validator in an isolated bridge build. The earlier outputs remain on the box. The outer summary script also initially rejected the legitimate interrupted aggregate. The figures above come from the original native mission, movie and frame files.

The retained component directory on `rozgo-sim-pc` is `~/k3s-builds/robot-wars-20261124/independent-worlds-ded1a1c/go2-open-court-normal-prod-validator-1/`. The recordings are in `job/recording/trial-0000` through `trial-0003`. Their MP4 SHA-256 values, in trial order, are `0cc455562625fbe294787af912219a4a48d4ca6d50705245e9a8f3ffa2675024`, `91ab466f8584e8ee934cbaecbec79d0b936210663e9f92f7c912c7379ac4ba39`, `42f3d9d2b5363b7fa1a50b10b1fb9749f8c53105a8c9f26b08d7b56a0c1af130`, and `b4ff68176cbaa165b3e7fe847556b8a14d1651ef892dc09d1db553999250d8bf`.

## What the viewer selects at 22 seconds

Luna exercised the candidate viewer’s actual comparison functions against the four frame maps and mission report from this one invocation. At 22 simulated seconds, trials 0, 1 and 2 selected their own last frames at MP4 times 20.25, 14.40 and 12.55 seconds. Trial 3 selected its live frame at 22 seconds and was still selectable at 24. Seeking back to six seconds selected the six-second frame in all four films. The SHA-256 of the tested comparison code was `f68b7207d0b0d5acf6a65173c4f0671ebca402ea210416343411c28de51df9c0`. This exercised the playback calculations in Node. The deployed Chrome players still need the corresponding interaction check.

## Cancellation during an active interval

Luna repeated the component with the same verified normal-job inputs in a fresh directory and sent cancellation 38.0 wall seconds after the first advance. The worker became ready at 66.84 s. The bridge sent the cancel on sequence 2 at 105.13 s, received the measured boundary and camera acknowledgement by 105.37 s, and requested shutdown at 105.38 s. The worker and native bridge exited successfully. A previous launcher attempt failed during input staging before a worker started.

All four trials ended at step 631, or 3.155 simulated seconds, each at native history step 12. Each camera retained 65 frames through step 631 and reported zero CPU pixel processing. Astra checked the four capture receipts and the native report for invocation `27d7ab2b-9534-46cb-8aa7-d4d6330eca86`. The Axionomy snapshot SHA-256 is `398f67ccf26ce200534cd5c5be11e72b1596c019a87b59053daf29fe310d7a6c`. The original component evidence is under `go2-open-court-cancel-38s-prod-validator-2/` beside the normal run. The cancel arrived while all four worlds were active.
