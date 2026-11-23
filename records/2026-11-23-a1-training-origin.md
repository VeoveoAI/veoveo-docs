# An A1 controller trained on the reference host and imported into Veoveo

The reference machine trained a Unitree A1 locomotion policy in Isaac Lab 3.
The training process ran directly on the GPU host. Veoveo owns the resulting
private checkpoint Artifact and can supply its verified bytes to a later
simulation. The original training process has no Veoveo Task ID.
[A1 controller candidate](https://veoveo.bioma.ai/view/artifact/01a20a1b-ac03-71d1-9246-c3c27d2af951/a1-flat-seed17-model-4999.pt)

## Training evidence

GPT-6 Luna used `RobotLab-Isaac-Velocity-Flat-Unitree-A1-v0` from
robot_lab `26acb225aad129e222da7a34ba11f39e29b73e39` and Isaac Lab
`e3f7d9ff1f5d7f8280de3ece9000b7117f66bcf4`. The upstream flat PPO
configuration has 24 steps per environment per iteration and a 5,000-iteration
budget. A focused verification matched the imported A1 flat configuration to
its Git blob `9157582919aa82eaf3e3790491b0589b6de9ec80` both on the
training host and in the serving factory image.
[Pinned training configuration](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/config/quadruped/unitree_a1/agents/rsl_rl_ppo_cfg.py)

An initial attempt with the Warp frontend failed before training because nine
registered MDP callbacks lacked Warp implementations. The error log SHA-256 was
`92db84547d640f8342ea8af0c673775fff3b5db5f24775cfde9f1dbe3a456e3b`.
A 256-environment, 25-iteration pilot then completed in 9.18 s using the
Torch CUDA frontend and the same Newton/MuJoCo Warp physics backend. Its
`model_24.pt` was 4,565,857 bytes, SHA-256
`4726fe4bd932e2073dbdbb1f15c5136112044fc64122b56903042cf6d3e3906f`.
The full run started from scratch.

| Full training input or measurement | Value |
| --- | --- |
| Hardware | NVIDIA RTX 4090, driver 615.71.09 |
| Environment | RSL-RL 5.5.1, Python 3.12.12, Torch 2.11.0+cu130, Newton 1.6.1, MuJoCo and MuJoCo Warp 3.12.0, Warp 1.17.0 |
| Backend | `NewtonMJWarpManager`, solver `mujoco_warp`, `use_mujoco_cpu=false`, simulation and policy on `cuda:0` |
| Inputs | 512 simulated environments, seed 17, 5,000 iterations, visualization off |
| Reported training time | 1,457.58 s |
| Final training window | `success_rate=0`, XY velocity error 0.4312, yaw velocity error 0.5892, timeout 1, out of bounds 0 |
| Final checkpoint | `model_4999.pt`, 4,566,005 bytes, SHA-256 `44a85da536f01b607c46432beac0c5b6344676826a9ed674a01a05bc250405ee` |

At 512 environments and 24 control steps per update, the specified budget
corresponds to 61,440,000 environment steps. This count is calculated from
the training configuration. The policy has yet to earn a passing, independently
measured locomotion result through the hosted Simulation App. No physical A1
participated in this run.

## Artifact and hosted training definition

GPT-6 Astra copied the candidate checkpoint into Rozgo's Computer and called
Artifact create upload, signed PUT, complete upload, create download, and GET.
The full sequence took 8,215 ms. A fresh read matched the host file length
and SHA-256. The private Artifact is `01a20a1b-ac03-71d1-9246-c3c27d2af951`.
Its metadata records an external reference-host training origin, native task,
pins, seed, environment count, and controller candidate status.

The team’s ordinary simulation definitions for A1, Lite3 and Go2W training
were published and checked back from Lore. They select the robot asset,
ontology, number of parallel environments, iteration count and seed. The
native trainer owns its actual flat terrain. The project’s locomotion
simulation uses the team’s composed Open Court scene to test a produced
checkpoint. At this checkpoint in delivery, the training definitions are
source. A hosted training launch, Task cancellation and checkpoint production
by Sim are still open.
[Training simulation](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@2248a211a0a468e2f9536bf7da53337d74cbfaede03ff08edf3f1221c767621e/scenarios/train-a1.json) · [Locomotion simulation](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@2248a211a0a468e2f9536bf7da53337d74cbfaede03ff08edf3f1221c767621e/scenarios/locomotion-a1.json)
