# MicroDuck pretrained obstacle course

Two local evaluations on a reference RTX 4090 reached the fixed goal in NVIDIA’s native obstacle course. GPT-6 Astra coordinated, GPT-6.1 Sol implemented the isolated evaluation and spectator tools, and GPT-6 Luna ran the native checks and captured the evidence. No learner ran. Hosted Simulation admission and model-driven acceptance are pending.

## Inputs and execution

The upstream Isaac Lab revision is `802b8d5daa12b42c48ee205de506a07b08d412c1`. NVIDIA’s article gives a training-log path for avoidance playback. The public Isaac 6.2 checkpoint registry also contains the trained avoidance actor. Both downloads were hashed before inference. The navigation actor consumes 1,343 inputs including head-sensor history and produces three velocity corrections. The exported native walker consumes 61 inputs and produces targets for 14 joints. The 8×8 time-of-flight sensor updates at 15 Hz, control runs at 50 Hz and physics at 200 Hz. [Walkthrough](https://huggingface.co/blog/nvidia/microduck-obstacle-avoidance) · [Native task](https://github.com/isaac-sim/IsaacLab/tree/802b8d5daa12b42c48ee205de506a07b08d412c1/source/isaaclab_tasks/isaaclab_tasks/contrib/microduck_obstacle)

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| Navigation checkpoint | 12,676,853 | `148aa20cbf45375402c0dc9f46635a986c499f78f52b92624455382109208b2c` |
| Rough-walking checkpoint with backlash | 4,843,463 | `26c1c9f8667a17c593fe142312b5ab590a49edad4e280be238ea3157122327e3` |
| Native frozen walker export | 807,188 | `ef5729317d248395917223218bf9695565052102a9d3498568cfde3218e700dc` |

The evaluation used one world, seed 17, the native backlash preset, Newton MJWarp physics, a fixed destination, and a NewtonGL camera. Three prop packages came from pinned SimReady revision `9d4556bfe80868c1d27a7a7ba1c2774e63e8cedd`. Native RSL-RL playback first exported the walker, then loaded the avoidance actor and registered the evaluation through the upstream external callback. A native recorder wrote each post-step observation before reset. The first successful run took about 190 wall seconds for 15 simulated seconds.

The original 256-world collision buffer capacity caused a 7,516,192,768-byte allocation to fail before stepping. The evaluation sized the two global buffers for one world and kept native buffer verification enabled. The wide run recorded at most 9 rigid contacts and 11,611 reducer contacts with zero insert failures or drops. An initial export also needed a writable directory in the scratch container. This size budget was exercised only for this course and duration.

## Measured outcomes

| Native camera | Evaluation source | First arrival | XY path | Final distance from goal center | Original movie SHA-256 |
| --- | --- | ---: | ---: | ---: | --- |
| Wide | `9ae97bc49a063bb0fcbba705228f7411eabc524e` | Step 2,928 · 14.64 s | 2.854 m | 0.196 m | `8bc4341a772fcb9b122a94b1554e938c9f7259f553fbfa7c00d3fb2ed0c6d4d1` |
| Close tracking | `d429603d04a8af639761b4d24d5e3cac9a844d8c` | Step 2,936 · 14.68 s | 2.839 m | 0.198 m | `f0a9edca6e1f4ed9651b289f78ccc80cb10fd1628c09547fe8513e797ed9eed2` |

Each run finished 3,000 physics steps with an initial reset and zero obstacle-collision or fall termination flags. The destination flag first fired inside the task’s 0.20 m arrival radius. Each original H.264 movie decoded to 750 frames at 1920×1080, 50 fps. They measure 394,054 and 1,613,963 bytes respectively. The tracking camera kept the robot visible beside the box that occluded it in the wide shot. The trajectories differed slightly across the two executions. The cause was not instrumented. Some unsupported material inputs used the native renderer’s scalar fallback.

Close-camera telemetry measured 14,441,728 bytes, SHA-256 `31b5c50fdf4cf8ea3303cf75ea07ebc76e2c0bed75e746bb4c557458603cb819`. Valid distances occupied 41.79% of sensor cells across this clip. At 6.50 simulated seconds (6.48 media seconds), the turn changed from −0.411 to +0.283 rad/s. The proof joins decoded frame timestamps to consecutive post-step observations using the upstream recorder and matching observer source, including the one-control-step time offset.

## Review and qualification

Python passed 20 component tests and Node passed 13 using fixtures. GPU inference, actual recorded movement, sensor readings and arrival flags were checked separately against native outputs. In the owner’s Chrome, the local replay played the camera, displayed the 64 sensor cells and surfaced the 6.500 s measurement at a 6.480 s video seek. The standalone annotated MP4 added a 480-pixel data panel to the right of the original camera. Pillow and ffmpeg produced 750 frames at 2400×1080 in 11.52 wall seconds, 3,475,679 bytes, SHA-256 `7dd1be46ed5d7f4daa7333eb87f9f7193b99029cc1662cb470d7bfd7b2a968a2`. The close camera and its receipt remain available independently.

The hosted worker uses an earlier Isaac Lab package (28 vs 43), Newton (1.6.1 vs 1.8 development) and MuJoCo Warp (3.12 vs 3.15). It currently targets URDF, a single policy observation group and direct joint actions. Hosted integration requires a versioned installed task that can own native USD articulation, sensors and nested actions, with both pinned controller packages selected by a Rhai scenario. A normal Task must then return the movie, sensor observations and arrival point through Artifacts and Timeline. No hosted MicroDuck run or OpenCode qualification occurred.

Local team files include the [annotated MP4](../output/robotics-dev-update/microduck/microduck-cone-course.mp4), [synchronized replay](../output/robotics-dev-update/microduck/index.html) and [integration handoff](../output/robotics-dev-update/handoffs/microduck.md). The capture repository is `microduck-cone-course` in the workspace. Native receipts, telemetry and movies live under its ignored `evidence/seed-17-follow` and `evidence/seed-17-overview` directories.
