# robot_lab and the first Go2 mission — 2026-11-21

Status: proposed refinement, pending design and qualification. This continues the
[simulation proposal](2026-11-21-simulation-integration-plan.md) and
[Axionomy investigation](2026-11-21-axionomy-simulation-investigation.md).
It simplifies the first demonstration to waypoint visitation before warehouse
inspection, obstacle avoidance or visual understanding.

## What robot_lab supplies

The coordinator inspected upstream source through the GitHub connector at
`26acb225aad129e222da7a34ba11f39e29b73e39`, still the observed head. No installation,
execution, training, build or tests ran. These are source findings, not measured
simulation performance or controller qualification.

The pinned [README](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/README.md)
uses Isaac Lab `v3.0.0`, Python 3.12, sibling IsaacLab/robot_lab directories and a
uv project with `uv sync --extra importers`. Its Newton/MuJoCo Warp velocity tasks
can run without full Kit. The
[project configuration](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/pyproject.toml)
registers an `isaaclab.tasks` entry point, exposes optional extras, and pins Newton
`1.6.1`, MuJoCo `3.12` and Torch `2.11` with CUDA 13. Treat these as compatibility
inputs to qualify in our frozen runtime; the upstream development-directory layout
is not Veoveo's deployment contract.

Registered [Go2 Flat and Rough tasks](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/config/quadruped/unitree_go2/__init__.py)
provide native manager-based environment and
agent entries. The common velocity environment organizes scene, actions, commands,
observations, rewards, terminations, events and curriculum. Its defaults are 4,096
environments, `sim.dt = 0.005 s`, decimation 4 and 20-second episodes: 200 Hz physics
and 50 Hz policy decisions. Start explicitly with four environments for a load
check and one for the mission. Profile memory on the shared 4090 before choosing
a training batch; 4,096 is an upstream default, not a capacity claim. See the
[common velocity configuration](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/velocity_env_cfg.py#L689).

The [packaged Go2 model](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/assets/unitree.py)
uses a local 12-joint URDF and DC motor configuration. Its
policy observes angular velocity, projected gravity, velocity command, joint
positions/velocities and previous actions; the Go2 configuration removes base
linear velocity and height scan. It tracks body velocity. Pin joint ordering,
action scales and observation contract with the checkpoint. This controller alone
does not plan a route or navigate around obstacles.

[Rough configuration](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/config/quadruped/unitree_go2/rough_env_cfg.py)
includes randomized full roll/pitch resets and disables illegal
contact termination. Flat inherits Rough, then selects a plane, removes height scan
and terrain curriculum, and sets Newton capacities to 65/35. Those are training or
recovery choices, not mission defaults. Our mission starts upright, at an explicit
pose with zero velocity, with pushes/randomization disabled unless a declared
robustness campaign needs them. See also the
[Flat overrides](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/config/quadruped/unitree_go2/flat_env_cfg.py).

## First mission and control boundary

Use three environments in progression: A, the upstream Flat velocity baseline;
B, one Go2 in a small custom USD mission preserving that controller's contract;
C, Rough and stress scenes after B works. Keep the native registered environment
organization and extend only the command/termination terms the mission needs.

The first mission is **Visit A, Visit B, Return Dock**, at known fixed positions on
an unobstructed map. The choice is station order under a time budget. Ground-truth
pose navigation is an explicit simulation-only assumption. Arrival demonstrates
visitation; camera capture and actual inspection can be added later.

A bounded waypoint follower converts the current goal into body-frame `vx`, `vy`
and yaw rate, clipped to the trained command ranges. Trusted worker IPC carries a
bounded goal/skill and execution budget. The follower runs locally inside the
simulation worker and updates the environment's command term at the appropriate
control cadence; the policy runs at 50 Hz and physics at 200 Hz. Keep the command
manager and policy observation consistent, since rewards
and termination may read the manager. Merely patching the observation vector can
produce inconsistent environment behavior. Qualify stopping, including whether a
separate stop controller is needed. The mission command term replaces default
random command resampling/heading behavior so it cannot overwrite the follower.

Axionomy governs request, stop, arrival, fall, timeout, completed dwell and visited
stations at skill boundaries. An illustrative 10 Hz boundary would span five
controller decisions and twenty physics steps, or 100 ms; this is not a measured
requirement. Proposed arrival thresholds are within 0.3 m, speed below 0.1 m/s and
one second of dwell. Success requires both stations and return to dock without a
fall within the declared deadline. Thresholds and deadline remain proposed.

Admit fall/contact, timeout, out-of-bounds and incomplete outcomes. Capture terminal
state before automatic reset; respawn never continues the same mission. Isaac Lab
3's manager-based RL step returns reset observations, while optional
`compute_final_obs` and pre-reset recorder hooks can retain terminal evidence. See
[the upstream step](https://github.com/isaac-sim/IsaacLab/blob/v3.0.0/source/isaaclab/isaaclab/envs/manager_based_rl_env.py#L174).
Qualify our wrapper's final metrics per episode. Cancellation must stop/reap the
worker as previously proposed, and reset must not erase failure evidence.

## Checkpoints, scenes and missing integration

Upstream RSL-RL train/play provides the controller path. Flat and Rough PPO settings
specify 5,000/20,000 iterations and 24 rollout steps per environment in the
[agent configuration](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/source/robot_lab/robot_lab/tasks/manager_based/locomotion/velocity/config/quadruped/unitree_go2/agents/rsl_rl_ppo_cfg.py). These are
configured budgets, not convergence measurements or promised training times. No
compatible checkpoint was verified in this investigation; pretrained retrieval can
return missing. If none matches the exact robot/backend/observation schema, train
the Flat controller and qualify it first. A named checkpoint from PhysX does not
establish Newton compatibility.

[play_cs.py](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/scripts/reinforcement_learning/rsl_rl/play_cs.py)
shows a useful USD import seam using
`TerrainImporterCfg(terrain_type="usd", usd_path=--map)`, policy loading and
JIT/ONNX export. Its keyboard commands expose velocity control, but its hardcoded
start `(15, 10)`, 64-environment default, random reset velocities and disabled
illegal-contact/out-of-bounds checks are unsuitable mission defaults. Keyboard
requires Kit, and default video may select Kit. USD import also does not establish
valid collision geometry, materials, units, up axis, navigation or sensor behavior.

robot_lab supplies locomotion and environment building blocks. We still need the
mission ontology/policy, waypoint follower, authenticated request/report bridge,
terminal/cancellation handling and evidence publication. A minimal extension package
holds the robot binding, Flat/mission environments, native MDP terms, Rhai scenario
and USD input. Keep one explicit qualified ontology-to-controller binding; add no
general registry or behavior DSL. Lore owns source/scene, the private engine owns
semantic history, Tasks own finite mission execution and Artifact owns checkpoints,
video and metrics, under the earlier authority model.

Measure command tracking, falls, arrival and stop behavior, duration, an explicitly
named power proxy rather than battery truth, and cancellation cleanup over multiple
fixed seeds. Report test-batch counts separately from training convergence. After
this works, compare flat versus rough routes to expose real choice tradeoffs;
warehouse obstacles, perception and autonomous inspection follow later.

## Unexecuted upstream starter recipes

These two README commands are candidate discovery/load checks, not verification
performed in this investigation:

```sh
uv run --extra importers isaaclab list_envs --show_presets
uv run --extra importers isaaclab zero_agent --task RobotLab-Isaac-Velocity-Flat-Unitree-Go2-v0 --num_envs 4 --max_steps 100 --viz none physics=newton_mjwarp
```

Zero actions do not qualify walking or mission completion. Start training only
after runtime/load profiling, with an explicitly chosen environment count instead
of the 4,096 default.
