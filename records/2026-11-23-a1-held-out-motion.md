# A1 held-out locomotion observations

The imported A1 checkpoint missed the initial stand and forward-distance criteria on held-out seed 27183. This development probe ran on the reference GPU host outside a hosted Veoveo Task. The chassis remains a candidate. [Training origin and checkpoint](2026-11-23-a1-training-origin.md)

GPT-6 Luna loaded the trained 4,566,005-byte policy into the pinned RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0 environment with one world, a 5 ms physics step and policy decimation 4. Isaac Lab selected NewtonMJWarpManager and SolverMuJoCo on CUDA with the CPU solver disabled. The probe produced 551 state samples including the initial pose, spanning 2,200 physics steps and 11.0 simulated seconds. Probe elapsed time was 10.443 s. The policy and command tensors were on CUDA device 0. The probe did not instrument the observation tensor device successfully.

| Phase | Request | Observation |
| --- | --- | --- |
| Stand | Stand for 1 s | Missed the consecutive upright and speed criteria. The reset began with 0.7001 body-up Z. |
| Forward | 0.4 m/s for 3 s | Advanced 0.2701 m projected along the starting heading. The criterion was 0.60 m. |
| Turn | 0.6 rad/s for 2 s | The signed accumulated yaw was +1.3071 rad. |
| Stop | Recover within 5 s | 63 consecutive slow upright samples. The first complete one-second interval began at stop sample 9. |

Body-up Z reached −0.9303 within this trial. The simulator never signaled episode termination. The trace records a loss of upright orientation regardless of the termination flag. Maximum command readback error was 2.4 × 10⁻⁸. One held-out trial establishes behavior on this seed only.

The local trace is 621,934 bytes, SHA-256 49aca72a4cd0702425a85c6d8d0387b0eed37a8d8dabbca8500f0ce3bda9e525. Two earlier harness attempts ended before the first completed policy step. The first referenced a missing RSL-RL module name. The second passed a tensor with gradients into Warp. The completed probe used the native actor module and PyTorch inference mode. The exact checkpoint SHA-256 is 44a85da536f01b607c46432beac0c5b6344676826a9ed674a01a05bc250405ee.
