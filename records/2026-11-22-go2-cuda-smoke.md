# Go2 Flat on the Bioma RTX 4090

GPT-6 Luna ran the unattended upstream smoke under the GPT-6 Astra coordinator
on `rozgo-sim-pc`. The command began 2026-11-21 at 22:19:27 UTC, November 22
local time. This is a component measurement for checklist N1.

## Inputs and execution

| Input | Identity |
|---|---|
| Isaac Lab 3.0.0 | `e3f7d9ff1f5d7f8280de3ece9000b7117f66bcf4` |
| robot_lab | `26acb225aad129e222da7a34ba11f39e29b73e39` |
| Interpreter and lock | Python 3.12.3, robot_lab's locked standalone importers |
| Physics and control dependencies | Newton 1.6.1, MuJoCo and MuJoCo Warp 3.12.0, Warp 1.17.0, Torch 2.11.0+cu130, RSL-RL 5.5.1 |
| Device | RTX 4090, driver 615.71.09, 24,564 MiB total, 16,688 MiB available at start and finish |

The worker cloned the two source revisions, installed the locked environment in
88.14 s and invoked the upstream zero agent with CUDA device 0 visible.

```sh
isaaclab zero_agent --task RobotLab-Isaac-Velocity-Flat-Unitree-Go2-v0 \
  --device cuda:0 --num_envs 4 --max_steps 100 --viz none physics=newton_mjwarp
```

## Measurements

The process exited 0 after 60.49 s including setup and the SSH command wrapper.
The environment reported `cuda:0`, a 0.005 s physics step and a 0.02 s environment
step. Scene creation took 5.241542 s, simulation startup took 11.517757 s and CUDA
graph capture took 0.501425 s. The action space was four batches of 12 joint-position
actions. Policy and critic observation widths were 45 and 48. The command requested
100 environment steps. The upstream console emitted no final step counter and
reported an unset environment seed. No rollout throughput or position trace was
measured.

The importer reported missing URDF stiffness and damping fields and used actuator
defaults at conversion. The log alone does not establish the closed-loop gains of
the task's separate actuator model. There were also upstream deprecation warnings.
The task used its bundled URDF and training plane. The Bioma stage, controller,
Rhai, Tasks, replay and Artifact remain separate checks.

| Builder log | Bytes | SHA-256 |
|---|---:|---|
| `/tmp/go2-mission-source-setup-20261122.log` | 1,903 | `9d2b7b59103776bdbc067287e6bf15dd2372e1cc8f0f36bc9470e6c178aa96db` |
| `/tmp/go2-mission-uv-sync-20261122.log` | 13,575 | `f89a3f7c3f53ddbee8df78a253bd8639af303bb6f14a97b2ff45e0fc1ab39241` |
| `/tmp/go2-mission-zero-agent-20261122.log` | 14,743 | `6c4a0563f5100f912f06d916068855b9a88dba4e0c72b2115882cb19586f5d39` |

## Matching the shared robot to the task

The shared library stages eight robot_lab Git blobs, one URDF and seven DAE
meshes, totaling 25,959,985 bytes. Acquisition verified each blob ID against
the pinned source tree. The URDF SHA-256 on the Mac and the Linux box was
`6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`.
The seven meshes also match Unitree's Git blobs at
`157ff950351e5f535e03c5d85a16b7d594b3dbcc`. The two projects supply different
URDF blobs. The shared inputs use the robot_lab version exercised above and carry
both upstream license notices.
