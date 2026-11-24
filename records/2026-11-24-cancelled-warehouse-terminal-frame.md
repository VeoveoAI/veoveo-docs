# Go2 stopped during its first Warehouse interval and retained the terminal frame

The pinned Go2 mission accepted cancellation after **one measured 5 ms physics step** on the way to A. It reached zero stations. At step one its reported base position was (0.00001252, 0.00000280, 0.41988847) m. The final camera sample contains that exact measured position and orientation. The short recording shows the initial and terminal poses. The completed Warehouse recording shows the entire walking route. [Open the cancelled exchange](https://sim.apps.veoveo.bioma.ai/review/01a20b87-a1ab-7a31-ab46-600981508ff5?point=run-95dd92917d7a702c0000000000000001%3A2) · [Watch the complete Warehouse route](https://sim.apps.veoveo.bioma.ai/review/01a20b65-b818-7e02-9ce4-b68fefe4b597)

## Native Task and physics

GPT-6 Luna started the pinned inspection through the stored Rozgo Hub SDK grant, verified the returned opaque Task handle was working, observed the new invocation’s A dispatch through Rozgo’s Computer and cancelled using the original grant. The Computer profile and Linux local SDK profile have distinct Task-handle scopes. A first launch completed before cancellation was attempted. A following late cancellation returned a cancelled Task after the robot had already completed all three stations. The final invocation below received cancellation during its first physical interval.

| Event | Observed UTC |
|---|---|
| First dispatch to A | 03:08:52.325 |
| Worker cancellation observed | 03:09:09.761 |
| First interval accepted as cancelled | 03:09:20.191 |
| Worker leader cleanup | 03:09:23.958 |

The invocation was `01a20b86-412a-7eb0-9944-2e5bce2ad04a` on Simulation Lore `cc7ebfa170fc30895c584956d493a7a0f02a4baed9e3003b123b7db8aab2a69b`. The acknowledgement was `measured_reply`. The worker exited normally when its input closed. The descendant-check flag was false. No infrastructure error or missing output was recorded. The report keeps `unreportedPhysicalTailKnown=false`. One step is the accepted interval and the camera’s last captured step. Wall time included cold initialization and is not a measure of how long the robot moved.

## Evidence from the same invocation

GPT-6 Astra read the returned exact-name Artifact resource under the owner’s Computer. A known completed run verified the parser before it selected the cancelled report. The SDK returns native `contents[0].text` with `items[].artifact`. Earlier qualification scripts unpacked a tool-call envelope and incorrectly reported an empty collection. Astra then downloaded and hashed each member, read the native Axionomy history, parsed the retained MP4 sample table and compared the terminal frame-map pose to the physical observation. These were authenticated service and file-format checks.

| Member | Artifact | Bytes | SHA-256 |
|---|---|---:|---|
| report | `01a20b87-a1ab-7a31-ab46-600981508ff5` | 33,612 | `0332f2ea9a2faf520209547da660d387c274b463047c83809dc45c71e5121908` |
| frameTimeMap | `01a20b87-9ede-7073-bb79-8985262ef8c3` | 1,022 | `1ded0f98f3ebb72c71c9748c8625e2d15ec8ea1e4cd7d132fdc8c23d2c16c161` |
| semanticSnapshot | `01a20b87-941e-74e3-ae67-c9350c4f8cb0` | 143,360 | `d04ee87e48ae7eb473ceaf5e75d4635f41dced958fea94ea152c4565feb682e6` |
| video | `01a20b87-9ad2-7141-a913-60e24d03b86f` | 18,325 | `2da01e95f2648e79996db5b4c52bdb389a794675a3bc80f2b4c33ba94c8808d5` |
| workerLog | `01a20b87-97c2-7600-b26c-baa0da388205` | 15,776 | `8a108443eb8b4b2625c6b256ddb0bcf15b56286c2c5cab38f0a95888de4ad62a` |

The MP4 has two H.264 samples at 1280 × 720, 20 fps, with a 0.100 s container duration. Frame zero represents physics step zero at media time 0.000 s. Frame one represents physics step one at media time 0.050 s and simulated time 0.005 s. The map marks it `terminalOffCadenceSample=true`. Newton ViewerGL rendered the frames on EGL. Warp converted their color on CUDA and NVENC encoded them. The capture recorded zero raw-pixel host transfers and no CPU video processing. Native history reached `run-95dd92917d7a702c0000000000000001:2`. Browser inspection and a cancellation after sustained visible walking are separate acceptance checks.
