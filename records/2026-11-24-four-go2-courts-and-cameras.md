# Four GPU worlds with two Go2 robots apiece

The component ran eight Unitree Go2s together on the reference RTX 4090. Four independently recorded courts each stepped through ten simulated seconds. In every foreground court, Chrome showed both robots on their red and blue starting pads. In two recordings another pair was visible in the background. An individually shareable trial needs a camera that renders only that world.

## Physical result

GPT-6.1 Sol implemented the native Isaac Lab component. GPT-6 Luna ran the frozen source under Thumb confinement on the reference installation. All worlds used the same Bioma Open Court source and the same pinned Go2 policy; the commands differed. Measurements below describe the commanded motion interval. The camera recorded each world's entire 2,000-step run at 5 ms per step.

| Trial | Red command and measured horizontal travel | Blue command and measured horizontal travel |
| --- | --- | --- |
| 0000 | Forward, 0.274414 m | Stand, 0.004751 m |
| 0001 | Stand, 0.004748 m | Forward, 0.292899 m |
| 0002 | Forward, 0.266775 m | Forward, 0.261684 m |
| 0003 | Stand, 0.004750 m | Stand, 0.004748 m |

The report is 59,236 bytes with SHA-256 `a773c37502c73ef3537365af65f15459550a55014f2d4b3f24875d38e46a7a23`. The scenario digest is `6c5b21014e844f860f4b92dc04b3bda73e41e65b738afa973f26925b74131b40` and both controllers have digest `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The report records `hostedTask=false`. Game scoring, native per-trial Axionomy histories, hosted publication and visual isolation remain separate.

## Original recordings

Newton ViewerGL rendered native physics states through EGL. Warp converted device pixels to NV12 and PyNvVideoCodec submitted those surfaces to NVIDIA NVENC. CPU work wrote and muxed compressed packets. The four 1280 × 720, 20 fps H.264 files each contain 201 frames, including the terminal frame. Each frame map independently passed checks for the trial ID, native world, both participants, zero additional viewer offset, and a physics step of ten times its frame index.

| Trial | MP4 bytes | SHA-256 | Cumulative camera and encoder API wall time |
| --- | ---: | --- | ---: |
| trial-0000 | 1,912,613 | `3a2d7b0feed9857be747915672524a5530c718a806fbaf9793b0094e32ab4854` | 1.270 s |
| trial-0001 | 1,615,557 | `cca268f0f377702b0f8bf934f11d8bddb8cfbae3a709305bbaafc660ecc1b9e2` | 0.562 s |
| trial-0002 | 1,849,473 | `a798476995670b78911369e266534afcd346d691457a2cd4c1b5396eb4999e0d` | 0.562 s |
| trial-0003 | 1,149,158 | `95ec2ccd76d63cf8e0523acab1a1c3337fd7ac6c745216b8461dd9906d26f1ab` | 0.564 s |

The Linux evidence directory is `~/k3s-builds/robot-wars-20261123/paired-go2-fourcameras-offsetfix-20261124/component-one-20261124/job`. The byte-for-byte workspace copy is `.tmp/robot-wars/four-paired-go2-open-court-evidence`. Open `recording/trial-0000/live-camera.mp4` through `trial-0003/live-camera.mp4` in the corresponding directory.

## Why the earlier attempt failed

The first four-world capture stopped before physics. Two cameras saw uniform frames because Newton's automatic visual world spacing shifted geometry a second time after Isaac Lab had positioned the cloned worlds. The component set Newton's additional visual offset to zero using its native API and checked the offsets on CUDA. Forty-seven component tests passed before the corrected confined run. GPT-6 Astra copied the four original movies and frame maps, checked their byte identities, and opened each in the owner's desktop Chrome at five seconds. Trials 0000 and 0002 included another court and its two robots in the upper right. Trial 0001 included a neighboring boundary. Trial 0003 showed the selected court. Distinct native world and media identities alone do not prove that each image excludes neighboring actors.
