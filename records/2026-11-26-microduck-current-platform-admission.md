# MicroDuck on the deployed Simulation stack

The question under test is whether a project author can run the pretrained duck through the ordinary Simulation service on the deployed stack. The [upstream reference movies](2026-11-26-microduck-pretrained-obstacle-course.md) exercised a separate dependency environment. Their physics steps, sensor data and goal arrivals do not qualify a hosted Task.

## Deployed route and source

On 26 November, GPT-6 Luna used the owner’s Computer to read Factory status, the selected route, the serving Lore revisions and their worker image references. Both sandboxes were ready. The owner selected the first row. No route selection or deployment was changed.

| Route | Serving Lore revision | Worker image digest |
| --- | --- | --- |
| `dev/rozgo/native-rhai-sealed-inference` | `4c3fed3eef258efac535363b255d3e808e17723834cc6185b60ac8da8274929b` | `f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203` |
| `main` | `d3ae442b097f827b72d3149ac379e19a646d559f2cb3c84ada90fdc762e54815` | `0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531` |

The live caller tools include `sim__list_projects`, `sim__inspect_scenario`, `sim__run`, and the run, asset and timeline inspection tools. The caller’s catalog returned three projects. The deployed source pins and the exact-image interpreter identities are retained under `.tmp/microduck-platform/` in the engineering workspace.

## Application inputs

GPT-6.1 Sol checked the serving source and the publisher’s inputs. The owner-selected route accepts an installed native task ID and a Rhai controller contract tied to a checkpoint digest. That contract checks the declared observations and actions against the installed task. It does not register a new task. Model packages for this interface use URDF. The upstream avoidance experiment supplies a USD articulation, a learned steering policy, a head-depth sensor and a frozen walking policy. Even the simpler published walking checkpoint needs the matching task to turn its 14 actions into MicroDuck joint targets. Reusing the checkpoint container or converting the model file alone cannot supply those semantics.

The default route has an older model binding table keyed by four known URDF digests. The owner-selected route is the more relevant test for a new project. The comparison of upstream library versions is descriptive. A physics-engine upgrade is not a result of this investigation.

## Released worker lookup

On the reference host Luna used the stock Python 3.12.12 in both pinned worker images. In each process the installed `robot_lab.tasks` imported successfully before `gymnasium.spec` ran. This is the same registry lookup used by the selected worker’s native-task resolver. Each process queried three identifiers.

| Native task | Owner-selected worker | Default worker |
| --- | --- | --- |
| `IsaacContrib-Velocity-Rough-MicroDuck` | `NameNotFound` | `NameNotFound` |
| `IsaacContrib-ObstacleAvoidance-Flat-MicroDuck` | `NameNotFound` | `NameNotFound` |
| `RobotLab-Isaac-Velocity-Flat-Unitree-Go2-v0` | Resolved to the installed environment and runner | Resolved to the installed environment and runner |

The worker log is `.tmp/microduck-platform/20261126-host-worker-gym-resolution.log`,  SHA-256 `6431bda1ade0157d8d11a1ed705cb1eeeb2ceeba560514b75bdbefd1b1a9bb2e`. This check exercised the worker image’s task selection before physics. It constructed zero environments, advanced zero physics steps and submitted zero hosted Tasks. It identifies a blocker in the current project interface. It yields no measurement of engine compatibility or duck locomotion on the deployed stack.
