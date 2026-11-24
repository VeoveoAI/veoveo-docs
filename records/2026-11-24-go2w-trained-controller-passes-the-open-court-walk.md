# The Go2W trained controller passed all four walking actions

Go2W finished its independent Open Court evaluation. It stayed upright and slow for the last 4.715 seconds of stand, advanced 1.367 m, turned 1.159 radians and finished the stop with 4.800 consecutive seconds upright and slow. The same controller still crept forward on zero command. The camera measured 0.150 m of horizontal travel over the final three seconds of stand and 0.175 m over the final three seconds of stop. The paired-world check has its own 0.12 m reference and requires a separate measurement. [Watch the held-out trial](https://sim.apps.veoveo.bioma.ai/review/01a20ead-4f86-7b01-90dd-c500b591ee84?point=run-f90aeeecc3511fe70000000000000007%3A8) · [Open the training parent](https://sim.apps.veoveo.bioma.ai/review/01a20eaa-148f-7162-92a3-5df79b1e602e)

## Training and ordinary evaluation

The owner’s existing learner completed 5,000 updates, through native index 4,999, in 4,910.302 learner seconds. It used Isaac Lab with Newton MuJoCo Warp, 4,096 environments, seed 17 and native standing-command sampling of 0.20. The submitted source was `fe56854e227c8a2d4c0f3c98d24cda59@7ea9d39bc206c6618d6dabf56c8757d08f683249b7d0ca8cc862602dbf377df4`. The same owner’s existing watcher read the parent and verified the checkpoint bytes before submitting the held-out simulation once with seed 27183. Both ran with server `e61d5db59cd2f7788fd39e3f2dde5767ea1ffcca9ffaf23bc81b09c991b4f4e3` and worker `0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. [Original launch and experiment definition](2026-11-24-go2w-standing-sampling-task-on-factory.md)

| Evidence | Identity |
| --- | --- |
| Training invocation | `01a20e5d-db59-7452-8bf2-fd0ef520059e` |
| Training report | `01a20eaa-148f-7162-92a3-5df79b1e602e` · SHA-256 `64480cf31f08ff552b63bd4fabbad2c7ac8235d80387632c99d3d1a3f3e75392` |
| Checkpoint | `01a20eaa-08c1-74b3-8798-774224eada7e` · 4,720,581 bytes · SHA-256 `8faa3012d689bd43da714c9775cc3aa7e4e44c77a439fec90c5d65e3a199d22e` |
| Walking invocation | `01a20eab-4b10-79c0-b202-c4f5c237a93f` |
| Walking report | `01a20ead-4f86-7b01-90dd-c500b591ee84` · SHA-256 `21cf2905a68f4f0f0de25a77a93ffc62cf5a54345c76839bdb3dfcf8759f0176` |
| Recording | `01a20ead-37fb-7512-82bb-efbe2a650154` · 301 frames · report SHA-256 `e10daa8542b4bb2b8ad6ba6377e55ef5a89d8a4da27224bb5bc26b7737f784b3` |
| Verified camera map | `01a20ead-4b9e-7a41-bbc9-27a90dcc3eab` · 164,490 bytes · SHA-256 `247d966f90879c7cef1e156a7685bb9fcdd7c1df27147b07696676547ed4edd9` |

GPT-6 Astra checked the terminal receipts against the owner’s native service. Using `sim__inspect_run` and `artifact__create_download`, it obtained and hashed the original camera map and matched the final position and quaternion of each action against the exact reported observation. The four accepted exchange rates were `observe/stand/pass`, `observe/forward/pass`, `observe/turn/pass` and `observe/stop/pass`. The ends of the four actions were at physics steps 1,000, 1,600, 2,000 and 3,000. The terminal native point was `run-f90aeeecc3511fe70000000000000007:8`. The separate full-member verifier initially expected the report to provide a worker-log digest. The actual report supplies the worker log’s Artifact ID and truncation flag. That verifier stopped after reading the parent report, snapshot and checkpoint. The camera-map measurement above was made independently.

The [previous trained checkpoint](2026-11-24-go2w-native-controller-open-court.md) moved 0.6155 m over the five-second stand and failed before moving on. This one moved 0.2255 m over its full five-second stand and met the required consecutive slow dwell. These are horizontal endpoint displacements. The two training widths and evaluation starts differed.

The ordinary mixed Open Court scenario at the same project revision selected Go2 as Red and Go2W as Blue. The native source read took 20.977 s and returned both role models on library revision `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`. Both selected the same scenario digest `d44b367c9f3f975276560c808dde2b8932c3d3220afad070043849ecfb72ba60` and USD root `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`. Inspection of each participant’s walking report verified its own URDF, checkpoint, four passing actions and sealed worker. This read did not submit a mixed game.
