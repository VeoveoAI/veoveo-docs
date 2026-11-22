# Go2 controller trial and native project inputs

On November 22, Helsinki time, GPT-6 Astra published and verified the native
inputs on the Bioma installation. GPT-6 Luna ran the CUDA training, component
gate and runtime build on `rozgo-sim-pc`. GPT-6.1 Sol corrected the worker's
quaternion conversions. These measurements precede the hosted simulation Task.

## The controller trial

The earlier [CUDA smoke](2026-11-22-go2-cuda-smoke.md) lists Python 3.12.3.
That is the host system interpreter. The training and physics virtual environment
ran CPython **3.12.12**. The runtime image independently reported the same version.
The Isaac Lab checkout is tag `v3.0.0` at
`e3f7d9ff1f5d7f8280de3ece9000b7117f66bcf4`. Its
`source/isaaclab/pyproject.toml` declares distribution version `28.0.0`.

RSL-RL trained the Flat Go2 task for 1,500 iterations with 1,024 environments
and seed 17 on Newton/MuJoCo Warp. The trainer measured 528.84 seconds.
Checkpoint `model_1499.pt` has 4,566,005 bytes and SHA-256
`78a842a31cdf72368e487a81f78fcf947ab0dd0cdd3e1aa7b60d207cc4737c33`.
The Bioma owner's Computer called `artifact__create_upload`, put the file,
called `artifact__complete_upload` and `artifact__create_download`, and fetched
the retained object. The readback matched the training checkpoint byte for byte
by size and SHA-256. The Artifact ID is `01a2005c-b278-7c13-93ff-e3a9c4394657`.
This sequence took 7.907 seconds, including 5.685 seconds for PUT and 0.982 for GET.

The first gate stopped on tick 47 during the initial stand. The code review found
that the worker wrote wire-order WXYZ into native XYZW and interpreted native
feedback as WXYZ. With the conversions fixed, the same checkpoint on the same
authored floor completed 1,557 real ticks at 5 ms, with one policy action every
four ticks. The four phases took 10.34 seconds of wall time including startup.

| Test | Command and acceptance | Measured result |
|---|---|---|
| Stand from spawn | Zero command, speed at most 0.10 m/s and body-up at least 0.7 for the first 200 ticks | Failed the continuous speed gate. Minimum body-up 0.9995, final speed 0.0437 m/s |
| Forward | 0.4 m/s for 600 ticks, at least 0.60 m along the starting heading | 0.2040 m, failed |
| Turn | 0.6 rad/s for 400 ticks, at least 0.60 rad in the commanded direction | 1.5213 rad, passed |
| Stop | Zero command, 200 consecutive slow and upright ticks within 5 s | Passed at tick 357 of this phase. End speed 0.0233 m/s |

The floor appeared in the Newton model as a static collision shape with friction
1.0 and restitution 0.0. The robot stayed upright during the corrected trial.
The checkpoint did **not** qualify. No successful station visit follows from
these measurements.

GPT-6 Luna also built the first Linux/amd64 runtime image in 275 seconds. The
11,394,838,553-byte image at local ID
`sha256:a783488481bde6ecd3303c694016377e7259b2aeb5a301d51ebf4e0236fd565b`
passed dependency imports as UID 10001. Its source was
`82a41e35058b3a56566cfc5f6c6a72adcd2a5f78`, before the quaternion correction.
The image ID identifies this local build only.

## The native source and its owners

| Native Lore repository | ID | Content verified here |
|---|---|---|
| `veoveo-sim-library` | `11f87ec3020fba766819ac5e44e1f8e8` | Warehouse collision floor, Go2 URDF, seven meshes and license notices at `b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e` |
| `bioma-sim-inspection` | `c73f861c4f9c928fb9d7a53eaa5d9f20` | Initial fixed link at project revision `9ea01a0e20802a38062f9facfd77fd788642afae7e15185ac4456f988b2a68f7`; team scene and script are a subsequent publication |
| `veoveo-mcp-sim` | `c5115e2706a42636c7bf5461be4d9b20` | Created for the factory's reviewed server source |

The library and project were created in 1.857 and 0.917 seconds through
`console__create_repository` in the owner's Computer. A fresh native checkout
of the project verified the linked floor SHA-256
`52bcf64d16ddad09e34382abd7d04b2d5463085d4776498c4bffff6364858d90`
and Go2 URDF SHA-256
`6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`.

An earlier project revision
`ba5bb1dbc612f1883c2454f1cb6257633264de0409a8d9db20b9beac5d652c41`
recorded the right target revision but retained automatic branch tracking.
After updating the mount with native `--disable-branching --pin`,
`lore --json link info library` reported `linkPath=library`, `sourcePath=/`,
`sourceNode=0`, the expected child revision and `tracking=false`.
In a separate metadata probe on the earlier revision, a parent and a child
checkout with a view excluding all files shared a temporary 688 KiB native
store. An offline native link read recovered the target and source path
without materializing any working files. The two checkouts used the owner's
Computer. The application route with separately issued repository grants needs
its own deployed check.

For the access test the owner granted `alex.rozgo@vrx.group` reader on the
project alone. In that person's own Computer (`01a176b7-e6cb-7872-9ba6-3d3fc5e5942a`),
the exact parent revision above was readable. The attempted clone of the exact
child revision exited 29 between 23:13:34 UTC and 23:13:36.938 UTC on November 21.
The client reported an HTTP/2 cancellation and “Repository not found.” Six
server-side Lore Code 7 (`PERMISSION_DENIED`) records occurred in the probe
window. This checks native isolation. Refusal through `sim__run` before the
GPU starts is still pending.

## Evidence

Paths below are relative to `~/k3s-builds/go2-mission/` on the Bioma Linux box.

| Log | Bytes | SHA-256 |
|---|---:|---|
| `rslrl-flat-go2-1024e-1500i-seed17-20261122.log` | 3,242,497 | `01a7ac2b77b8123f9c77f94ea7f0b44c97defc4a5343b28dc7a354dfa7b29470` |
| `four-phase-gate-model1499-20261122.log` | 14,537 | `2617b8364f37377d4aabbb6aa71fae4e69d1b10346d1897b0b88c53078b2321e` |
| `four-phase-gate-model1499-quaternion-fixed-20261122.log` | 15,479 | `703e1491f3fccbdfe9b1de8bc511d467e6caf7e29f1b3fa390c2453a91b2a6cb` |
| `controller-import-qualified.log` | 521 | `c4be2b9e2ceb56ced4c6bf536af55b452e1bdd0d4071e826eb90c57cd03b10f1` |
| `project-verify-fixed.log` | 700 | `177db237a846d6dc1aefeb7dc8269129e0360b89e2ba203d38a549ed578fa684` |
| `second-person-native.log` | 441 | `b45dea0a50fccd61dd9eb56ca980d7fc6784905add5e9f4afd75776cda0c99e3` |
| `second-person-server-denial.log` | 300 | `e95bd1ebd57623082182b9d05a6a331d8700f1629f495be54a1db5c60fd93128` |
