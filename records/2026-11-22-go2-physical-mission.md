# Go2 completed the three stations on the composed Bioma scene

GPT-6 Luna ran the shipped Python worker on the reference RTX 4090. It opened
the native checkout of project `c73f861c4f9c928fb9d7a53eaa5d9f20` at
`4f951d7d73d05fa229d1ae6fd10b1e939aa11d9e6b372f283fcd451733ce5a05`.
Runtime source was `5e8906802df27f209e0ff38524f1acd6070337bc`. The actor was
the 4,566,197-byte `model_6498.pt` from the [project and adapter record](2026-11-22-go2-project-and-adapter.md).
The request used seed 17, a 0.42 m spawn height, 5 ms physics steps, 20 ms
policy updates and 12,000 physics steps available per leg.

## What the controller can do

The first 200 steps from spawn included vertical settling. Body-up stayed above
0.9996, but speed peaked at 1.184 m/s. The strict first-second stand test failed.
In the separately specified five-second stand-acquisition test, a zero command
produced 200 consecutive upright samples at or below 0.10 m/s by step 287
(1.435 s). Final speed was 0.00184 m/s. The operational limit is explicit for
any mission that assumes a stationary robot immediately after spawning.

| Command | Measured behavior | Acceptance |
|---|---|---|
| Forward 0.4 m/s for 3 s | 1.24153 m projected along the starting heading | At least 0.60 m |
| Turn 0.6 rad/s for 2 s | +1.43072 rad accumulated yaw | At least +0.60 rad |
| Stop with a zero command | Recovered 200 consecutive slow, upright steps in 1.10 s | At most 5 s |

The actual solver was Newton's `SolverMuJoCo`, with `use_mujoco_cpu=false`
on Warp device `cuda:0`, compute capability 8.9. Isaac Lab represents the
manager with a lazy `ResolvableString`. Inspecting its Python type directly
had rejected this backend at initialization. Runtime `5e89068` resolves that
native proxy using Isaac Lab's own callable resolver and checks the concrete
manager, actual solver and CUDA device. The patched Python suite passed 14 tests.
[Controller gates](../../.tmp/qualification-2026-11-22-sim/physical-gate-model6498-resolved-20261122/run.log) · [Stand acquisition](../../.tmp/qualification-2026-11-22-sim/stand-acquisition-model6498-20261122/run2.log) · [Runtime tests](../../.tmp/qualification-2026-11-22-sim/runtime-tests-5e89068-20261122/python-tests.log)

## Three serial commands in one world

The component harness launched `python -m veoveo_runtime_sim`, sent initialize,
read the composed waypoints from READY, then sent the next navigation command
only after the prior `arrived` observation. It sent shutdown and observed exit
code 0. Invocation `35b0abfa-b6d0-49c4-8b78-0221cf7c0264` took 20.801 s
wall time including 12.518 s startup. Go2 completed 4,780 physics steps,
equivalent to 23.900 simulated seconds.

| Leg | Physics steps | Horizontal error | Consecutive accepted ticks |
|---|---:|---:|---:|
| A | 1,296 | 0.23879 m | 201 |
| B | 1,508 | 0.24097 m | 201 |
| Dock | 1,976 | 0.23804 m | 201 |

All three legs met the project limits of 0.30 m horizontal error, 0.10 m/s
speed, 0.7 body-up and at least 200 holding ticks. The retained JSON measures
3,212 bytes, SHA-256 `966eb042000ed72794b45d10a32fca5df58735fcb46b30f3cca580feca4fb635`.
The protocol harness supplied the three commands. Qualification of Rhai choosing
the legs inside a caller-authorized Task requires the separate hosted run.
The first harness launch exited before physics because the script was missing
on the remote host. The first stand-acquisition launch omitted the worker import
path. Their corrected attempts produced the measurements above.
[Worker observations and timings](../../.tmp/qualification-2026-11-22-sim/worker-mission-6498-20261122-attempt2/result.json)
