# A1 and Go2 passed their walking runs on the mixed project

A1 walked 1.197 m and Go2 walked 1.294 m before their turns. Both held the final stop for more than four simulated seconds. Rozgo can open each result with its own recording, the exact robot’s portrait and 3D model, the Open Court preview and the native decision at the end of the stop. [Watch A1](https://sim.apps.veoveo.bioma.ai/review/01a20dba-1d51-7833-a376-1fb161c1a8a6?point=run-b5254978d855182f0000000000000007%3A8) · [Watch Go2](https://sim.apps.veoveo.bioma.ai/review/01a20dce-f79e-70d0-b21a-16f7ce1fc07c?point=run-a1ae56454f68d2630000000000000007%3A8) · [Inspect the paired project](2026-11-24-a1-and-go2-open-court-project.md)

## Source and execution

GPT-6.1 Sol prepared the finite launcher. GPT-6 Luna submitted one ordinary Veoveo Task per robot from Rozgo’s Computer using the installed Hub SDK. The two Tasks used project `16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e`, library `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`, Factory source `96f6d7fbccb56a631367ee2d402827e9f7f60f3dbb3a4d107a0d1611ab2c2c19` and sealed worker `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. Both selected the same composed stage (`e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`) and Rhai mission manifest (`6affb7399383cd98f69f527b8ca47d1be83d26f453c9964bccb6e271855a05dd`). The controller for A1 came from its recorded Veoveo training parent. [A1 training and earlier independent evaluations](2026-11-24-a1-standing-controller-in-open-court.md)

| Measured result | Unitree A1 | Unitree Go2 |
| --- | ---: | ---: |
| Standing dwell at 5 s | 932 ticks | 913 ticks |
| Forward progress at 8 s | 1.19656 m | 1.29357 m |
| Signed turn at 10 s | 1.48524 rad | 1.44371 rad |
| Stopping dwell at 15 s | 4.905 s | 4.915 s |

Newton ViewerGL rendered live frames through EGL. NVENC encoded CUDA device images at 1280 × 720 and 20 fps. Each run retained 301 frames, reported zero host pixel transfers and CPU video processing disabled, and exited normally. Its 5 ms physics step places the four accepted observations at steps 1,000, 1,600, 2,000 and 3,000.

## Independent readback

GPT-6 Astra reopened both reports through the owner’s grant and fetched each report, movie, frame map, Axionomy snapshot and worker log. Eight observation poses matched their frame-map positions and quaternions. Each native point ended with the corresponding Rhai observation. The selected frames were 100, 160, 200 and 300 in each film. Reading and checking the A1 outputs took 17.986 s and Go2 took 17.712 s. The two reports qualify their own controller and model on this worker. The four-world match has a separate invocation.

| Identity | A1 | Go2 |
| --- | --- | --- |
| Invocation | `01a20db8-16f4-7a00-aa98-0c28b5457f36` | `01a20dcc-ca64-7190-b61b-297cdfb809cf` |
| Report | `01a20dba-1d51-7833-a376-1fb161c1a8a6` | `01a20dce-f79e-70d0-b21a-16f7ce1fc07c` |
| Report bytes | `109750` | `110264` |
| Report SHA-256 | `7ce2c5cc3839f4d44f8c09750bcdc486e152434a6d43ae98176be95c608e28d5` | `ad0a01fed5adf26b92cdb88712bc826a143166e354f92fcf5e213eb2856b261c` |
| Controller | `01a20d45-6d5c-71e0-9728-69fc9d6bb080` | `01a2007c-8e98-7e70-8987-54a2e077efa4` |
| Controller SHA-256 | `32c0c0c7887ff544ea713435e0cf14365904e6372ca3f8f9fc258aa1409ab967` | `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` |
| Movie | `01a20dba-06b6-7f92-9c82-8386074f95dd` | `01a20dce-dbe7-7731-894a-0a71f4829494` |
| Movie bytes | `3566808` | `4151487` |
| Movie SHA-256 | `001f918f5469939273f7fdf913607d88afa3c5fa92ba9d134412edc903a83796` | `da2cef053c36a7c422f5a6cd728d10753d1df34b6d763c565d0e37bd2e4576a8` |
| Native snapshot | `01a20db9-ff98-7cc0-a0c2-42519360eaa4` | `01a20dce-d3b6-7e91-9d2c-010a4a2f3c3b` |
| Frame map | `01a20dba-19f8-77c2-ab52-3020acb2b5e2` | `01a20dce-f43f-7ce1-b0e4-e0b84e9111ef` |
