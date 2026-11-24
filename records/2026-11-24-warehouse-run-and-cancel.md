# The Warehouse run and its cancelled repeat

GPT-6 Astra opened the bare [Simulation App](https://veoveo.bioma.ai/apps/sim/runs) in a new tab in Rozgo’s signed-in desktop Chrome. It selected **Visit Stations** and showed a Unitree Go2 model preview, pinned URDF, Warehouse stage link, measured stops, ontology, strategy and laws. The text read “Unitree Go2 visited A, visited B, and returned to dock in 23.9 simulated seconds.” The most recent row was a cancelled run without a recording. The App selected the next row, which had one. [Open the completed run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20b2f-1907-7bf2-bdfe-f6838354ebfd)

## Completed route

GPT-6 Luna submitted the warehouse simulation through the owner’s Computer. `sim__run` took 110.100 wall seconds. Caller-bound Artifact downloads and digest checks brought the total to 115.175 seconds. The project revision was `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19`, controller SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`, and serving Simulation revision `1321d211fdffd575868be995de9c704a7fea37f5f089149f3cb2461a580e1120`. The run used seed 17 and a zero-degree initial heading. Each accepted leg carried its measured physics-step count. With the run’s 5 ms clock, A took 1,296 steps (6.48 s), B another 1,508 (14.02 s cumulative), and dock another 1,976 (23.90 s cumulative).

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| Report | 27,469 | `d34da7000f000d951d8f2e0504acabdeadd9a45d642d614b76f54ab786c8af9e` |
| Camera MP4 | 6,674,928 | `f2b6fb6819c8343f523ab490c1d495642a71b44fc0788d06884d8cc8ad95f783` |
| Frame-time map | 259,307 | `7a1ec9817f8901552076ee360a0a8a4631ae4dfec8895720f81ef4887dd98ef4` |
| Axionomy snapshot | 110,592 | `0bd13cbc7fd6a14c586ae2ed5a5fa2a55ad832f36b1d7c553c074f675b2aaf28` |
| Worker log | 15,776 | `f536d6bc4e0f5169b78808a515ab75ef51616488e288ada6b76097947887d213` |

## Cancellation during the first request

Astra clicked **Run the pinned simulation again**. The same tab showed a working Task and a Cancel control. Luna’s owner-authorized `console__logs` watcher saw the first A navigation command for invocation `01a20b31-e64e-79e1-af90-df683c01bd70` at 01:36:43.286545284 UTC, 2.590 seconds after the log timestamp. Astra clicked **Cancel** in the originating tab. Hub marked the Task cancelled. On returning to Recent runs, the cancelled entry opened and displayed “The run was cancelled with no accepted physical observation retained” and “The recording could not be saved.” [Open the cancelled run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20b32-f409-7300-b080-53d5f3c1ed83)

The owner’s Computer independently found the report by its invocation in `sim__list_runs`, opened it through `sim__inspect_run`, and read the members. The 23,430-byte report had SHA-256 `c96afcb008ac8c14033f8f90290e20faab652e1a6d5d38a284cf26a0fcadff42`. It contained no accepted observations. The worker required forced termination, its exit was unsuccessful, and capture validation recorded `missing_or_inconsistent_native_capture`. No video or frame-time map reached Artifact. The 143,360-byte native snapshot had SHA-256 `8dd0e0e927414522af82f3ce76a29c07508c28d2497e9bb346c8819be55a5281` and opened at `run-8ff211959bdc5bff0000000000000001:2`. The 15,701-byte worker log had SHA-256 `fae102584294e14c8d6fb97d13f6db2705e5ed23dc140d0b3366beeb127eb948`.

The viewer displayed “0.0 simulated seconds” and “0 physics steps”. Only zero **accepted** steps are established. The physical time of the stop is unmeasured. This differs from the [earlier post-dock cancellation](2026-11-23-go2-cancel-after-arrival.md), which preserved all arrivals and a frame map and lost the movie during publication. Playable partial media from a physically interrupted hosted run remains an open acceptance check.
