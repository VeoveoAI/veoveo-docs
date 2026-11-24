# Lite3 walked 1.210 m and passed all four held-out checks

The controller trained through Veoveo reached the required forward distance, completed the commanded turn and finished upright and slow for 3.620 consecutive simulated seconds. The original 512-environment controller advanced 0.04744 m on its forward trial. The two controllers used different training widths, project revisions and worker revisions. The recorded results establish each outcome separately. [Watch the new forward check](https://sim.apps.veoveo.bioma.ai/review/01a20e3e-a083-7c60-b0b5-76baddc28c0d?point=run-3412214c523abbb10000000000000003%3A4) · [Compare the earlier and current walking runs](https://sim.apps.veoveo.bioma.ai/review/01a20b6e-b7dc-7342-be31-932449d4bfa1?compare=01a20e3e-a083-7c60-b0b5-76baddc28c0d) · [Open the training run](https://sim.apps.veoveo.bioma.ai/review/01a20e35-0a07-7800-8b57-f6aecc0605fd)

| Action | Simulated time at observation | Measurement | Camera frame | Axionomy result |
|---|---:|---|---:|---|
| Stand | 5 s | 920 consecutive slow, upright steps | 100 | [`observe/stand/pass`](https://sim.apps.veoveo.bioma.ai/review/01a20e3e-a083-7c60-b0b5-76baddc28c0d?point=run-3412214c523abbb10000000000000001%3A2) |
| Forward | 8 s | 1.209916 m along starting heading | 160 | [`observe/forward/pass`](https://sim.apps.veoveo.bioma.ai/review/01a20e3e-a083-7c60-b0b5-76baddc28c0d?point=run-3412214c523abbb10000000000000003%3A4) |
| Turn | 10 s | 1.581854 rad of yaw | 200 | [`observe/turn/pass`](https://sim.apps.veoveo.bioma.ai/review/01a20e3e-a083-7c60-b0b5-76baddc28c0d?point=run-3412214c523abbb10000000000000005%3A6) |
| Stop | 15 s | 724 consecutive slow, upright steps | 300 | [`observe/stop/pass`](https://sim.apps.veoveo.bioma.ai/review/01a20e3e-a083-7c60-b0b5-76baddc28c0d?point=run-3412214c523abbb10000000000000007%3A8) |

The held-out project started the robot facing 90° at seed 27,183. Its forward criterion was 0.60 m along the initial heading. During that command the robot also yawed −0.728 rad. The turn lasted two seconds. The stop criterion required 200 consecutive upright, slow steps. These are observed simulator outcomes for this controller, plant and scenario.

## Native training and evaluation

GPT-6 Luna submitted the training Task on Rozgo’s Computer, invocation `01a20e0d-91a5-7121-9151-07b2bf8a1fa8`, under Simulation revision `82f6e6a8b13ed75d2df0dfc70a1db1d46fb03016b5629ff7a60e85c18142a0a2`. Isaac Lab initialized `RobotLab-Isaac-Velocity-Flat-Deeprobotics-Lite3-v0` with Newton MuJoCo Warp, GPU solver, seed 17, 4,096 environments and the native 0.02 standing-command sampling probability. The learner took 2,501.844 wall seconds for 5,000 updates, ending at native index 4,999. A lost SSH observation left the original native Task running. GPT-6 Astra recovered its terminal report by exact invocation and downloaded the original report, checkpoint, snapshot and worker log through Artifact. The four downloads and the native final-history check took 4.519 s after inspection. The native head was `run-2b8d2e9b6a71681e0000000000000001:2`, with rate `training/rate/observe/completed`.

| Training output | Artifact | Bytes | SHA-256 |
|---|---|---:|---|
| report.json | `01a20e35-0a07-7800-8b57-f6aecc0605fd` | 44,303 | `0e45e16f8dfaa7ec8b2fd31476e367e0908da08aae7ec6e7d812b94e29a21362` |
| checkpoint.pt | `01a20e35-00d5-7641-ba9d-0677142d8518` | 4,566,597 | `d565d6c157e97ab07114bd897a3d0fdf95fdd64f77d1a7ede1969cad5b5e6eee` |
| semanticSnapshot.bin | `01a20e34-f97c-75d2-a79f-aacc80ea6457` | 143,360 | `413336451a81ac1e75fc007e13f8366bc95b803a460d1ae36c9849407ac9350f` |
| workerLog.bin | `01a20e34-fdba-7b81-b495-e3951c339acb` | 16,460 | `e18df562d1c1904bfb9ec21ab2cfab682ac010f94a8afaa1ea7842c0ccbac1a2` |

The walking trial used the trained checkpoint as its controller and retained the training report’s ID and digest as its explicit parent. Luna dispatched the separate evaluation through the same owner, using the [Lite3–Go2 project](2026-11-24-lite3-and-go2-open-court-project.md). The request reservation at 15:45:55.531 UTC preceded native motion dispatch at 15:47:53.475 UTC. A second wrapper found the reserved request while the trial was in progress. Its duplicate submission guard held. The original invocation `01a20e3c-c078-73b0-bf93-5bbeb1572cf4` produced a single matching child, discovered through the deployed parent-report filter.

Astra compared all four accepted Rhai/Axionomy observation points with the camera’s world pose and orientation at steps 1,000, 1,600, 2,000 and 3,000. All matched. The trial retained 301 NVIDIA-encoded camera frames from the same invocation. Capture used CUDA input to NVENC, recorded zero raw-pixel transfers to host and disabled CPU video processing. Report `01a20e3e-a083-7c60-b0b5-76baddc28c0d` is 118,028 bytes with SHA-256 `7ce6bedc3631189ce4a9b71a00dbe47074427e2489d44548f3a30dea6713e7d0`. Video `01a20e3e-8d05-7c02-a4d2-6bc5ce0ff52c` is 3,704,864 bytes with SHA-256 `7858cd95ff6982a7a33f7dfe1c687f820a7f9a5695bd5c71488ac92f0fa67080`. Snapshot `01a20e3e-85a6-7961-bf69-4347206863eb` is 143,360 bytes with SHA-256 `f1298de75c6c9c0927536a190dabcec393b578f5c344413e8406adeb179f560a`. The worker exited successfully and the report lists no missing outputs. The user’s signed-in Chrome playback of this particular trial remains to be exercised.
