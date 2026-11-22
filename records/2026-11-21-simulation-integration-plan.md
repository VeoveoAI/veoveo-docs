# Simulation integration proposal — 2026-11-21

Status: proposed work saved for iteration at the owner's request. This record is an
investigation and recommended direction, not an approved implementation or a change
to the current architecture. Axionomy ontology, storage and scripting integration
will be investigated separately before settling the design.

## Product and platform fit

Veoveo gives each person an agent in their own Computer. They author and inspect
source there, publish source through Lore, and use services through the Hub. The
factory serves pushed server branches in OpenShell sandboxes; core Tasks represent
long work and Artifact owns output bytes and sharing. Simulation should follow
that same path: a person asks their agent to select a robot and environment, change
an experiment, run it, inspect evidence, and publish the useful result. Source,
execution and results retain their existing owners. See the
[architecture](../ARCHITECTURE.md),
[factory](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#factory-sandboxes),
[Tasks](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/task/DESIGN.md)
and [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md).

The recommended default is Isaac Lab 3 with Newton using MuJoCo Warp on Warp for
physics. Keep upstream native environment/task packages and configuration instead
of inventing a second robotics framework. Isaac RTX is available when an experiment
needs its sensors or visual fidelity; qualify the chosen rendering path with the
physics path. Backend choice remains explicit in each run, with no silent fallback.
The initial implementation should establish one supported path before adding a
matrix of backends and renderers.

Upstream identities observed during the investigation:

| Source | Observed identity | Role in the proposal |
|---|---|---|
| [Isaac Lab](https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0) | `v3.0.0`, commit `e3f7d9ff1f5d7f8280de3ece9000b7117f66bcf4` | Stable Lab 3 source to qualify, rather than inheriting the old EA lock |
| [robot_lab](https://github.com/fan-ziqi/robot_lab/tree/26acb225aad129e222da7a34ba11f39e29b73e39) | `26acb225aad129e222da7a34ba11f39e29b73e39` | Reference for reusable robot configurations, tasks and policies; compatibility and asset licenses must be checked per imported item |
| [Newton](https://github.com/newton-physics/newton) and [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) | Select exact compatible revisions during runtime qualification | The proposed GPU physics stack; no performance or compatibility claim has been measured here |

## What the old monorepo actually supplied

The audited old tree at `/Users/rozgo/BiomaAI/veoveo` was
`5e3f55198007158ac3396138b3dbe2589140269b`. It already contained a shared runtime
with Isaac Lab 3 EA, rather than Isaac Sim alone. Its
[lock](https://github.com/BiomaAI/veoveo/blob/main/platform/runtimes/simulation/simulation-runtime.lock.json)
selected Isaac Sim `6.1.0` (internal build
`6.1.0-rc.26+release.49347.2d230af4.gl`), Isaac Lab `v3.0.0-EA` at
`ae37b028ea415c91ea2bc32609efcd759ed2b974`, Warp `1.16.0`, Newton `1.5.2`, MuJoCo
and MuJoCo Warp `3.11.0`, Torch `2.11.0+cu128`, Python `3.12.13` and Kit `110.3.0`.
Those are historical inputs, not the new stack's selected versions.

Its useful boundaries were an immutable compatibility image, thin domain overlays,
one authoritative simulation/render process, a Rust MCP companion with typed private
control, GPU conformance probes, and nonblocking recording. The base deliberately
excluded training catalogs, policies and application assets. It also checked package
roots after Kit startup: installing another Warp/Torch/Newton in site-packages did
not establish which version Kit would load. Preserve that compatibility discipline.
See the old [runtime design](https://github.com/BiomaAI/veoveo/blob/main/platform/runtimes/simulation/DESIGN.md)
and [UAV boundary](https://github.com/BiomaAI/veoveo/blob/main/servers/uav-sim-mcp/DESIGN.md#authority-boundary).

The application was a PX4 UAV fleet. It hardcoded `iris.usda`, selected Newton's
MuJoCo scene with contacts disabled, and integrated fleet body state with custom
Warp kernels; MuJoCo Warp did not step the UAV fleet. Its `run_scenario` waited for
simulation time and `capture_dataset` returned recording references. This does not
establish general articulated-robot contact dynamics, robot-library support or RL
training. See the old [actual fleet step](https://github.com/BiomaAI/veoveo/blob/main/showcase/uav-sim/runtime/veoveo_uav_sim/fleet_runtime.py),
[application](https://github.com/BiomaAI/veoveo/blob/main/showcase/uav-sim/runtime/veoveo_uav_sim/app.py)
and [operations](https://github.com/BiomaAI/veoveo/blob/main/showcase/uav-sim/runtime/veoveo_uav_sim/server.py).

Historical footage and GPU probes are useful evidence for their recorded images.
They do not qualify the new tuple. The old progress log also leaves clock/reset,
recovery and composed acceptance gates open. Port useful mechanisms selectively;
do not bring back its direct Helm domain deployment, SurrealDB module plans, old
Gateway assertions or managed-agent kernel. Those responsibilities now belong to
the current components. Historical evidence is in the old
[progress log](https://github.com/BiomaAI/veoveo/blob/main/docs/PLATFORM_FOUNDATIONS_PROGRESS.md#fresh-uav-flight-and-runtime-output-repair--october-10-2026).

## Proposed components and content

| Piece | Proposed responsibility |
|---|---|
| `veoveo-mcp-sim` | Ordinary Rust factory server using the Hub SDK: catalog inspection, finite train/evaluate Tasks, caller access, run records, metrics and Artifact publication; later the interactive session lifecycle |
| `veoveo-runtime-sim` | Pinned private Python runtime image and runner packaging the qualified Lab/Newton/MuJoCo Warp/Warp tuple; no separate public service, registration or database authority |
| Lore repositories | Versioned robot/environment packages, assets, experiment recipes and trusted custom server source |
| Artifact | Checkpoints, evaluation reports, videos, datasets and other produced bytes, under the caller's existing ownership and sharing model |
| Existing USD service | Static stage inspection and previews; it does not become the authoritative live simulator |

Keep four concepts distinct. A **robot model** includes geometry, inertias, joints,
actuator and sensor definitions and backend-specific representations. An
**environment/task** supplies world construction, observations, actions, reward,
termination, randomization and reset behavior. A **policy** is a learned checkpoint
or controller together with its observation/action contract. An **experiment** binds
their exact versions to runtime, backend, seed and configuration and produces runs.
A robot appearing in the library does not imply every task/backend is qualified.

Use native Python package registration/entry points for the installed, trusted task
catalog. Start by adapting selected robot_lab configurations and assets rather than
forking its complete training/deployment surface. Preserve source attribution,
licenses and upstream revision. Keep USD, MJCF/URDF and other required asset forms
as explicit representations of a model; do not promise lossless conversion or
equivalent actuator/contact behavior across engines.

Custom Python enters through an ordinary versioned server repository/dependency
and factory deployment. A shared simulation service does not accept arbitrary
submitted Python. A linked repository can initially contain assets and declared
recipes interpreted by the trusted parent program, following the existing
[linked-runner model](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories).
Python discovery itself imports code, so a data-only linked recipe cannot add
arbitrary installed entry points. A project needing new rewards or environment
code can use a simulation server template and deploy its own instance.

Each finite run launches a private Python child, with only its materialized input
files, required toolchain/library reads and explicit IPC. It receives no registration
key, database credentials or inherited server environment. Use
[Thumb confinement](https://github.com/VeoveoAI/veoveo-mcp-thumb/blob/main/crates/veoveo-mcp-thumb/DESIGN.md#confinement)
as a starting point, then independently qualify Python, CUDA, device access, native
libraries, compiler children and run-private Warp caches. Thumb's renderer proof
does not prove this new runtime confined.

## Run identity, interruption and viewing

A run records immutable server/project revision, image digest, runtime tuple,
robot/assets, environment, policy/checkpoint, configuration and seeds. Resolve
references before execution and materialize private inputs. A branch name or
`@LATEST` alone is not a reproducible run identity.

Start finite Tasks with `interrupted_indeterminate`. Kill and reap the child's
whole process group on cancellation, service stop, lost ownership and worker
abort; a stopped database worker must not leave GPU work running. Publish periodic
checkpoints atomically to Artifact, advertising only completed publications.
Explicit resume creates a new Task from a selected checkpoint and matching pinned
source/runtime. It is not implicit reexecution after a deployment replacement.

This matters because factory replacement retains deployment identity and Core Task
recovery selects that deployment, while the factory starts source at the branch
head. A `resume` Task could otherwise run old inputs under new code. Automatic
recovery needs an explicit exact-environment restoration and process-fencing design.
See [Task ownership](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/task/DESIGN.md#ownership-and-recovery)
and [worker shutdown](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#task-work).

Interactive sessions have a separate lifecycle from finite train/evaluate Tasks:
explicit ownership, open/close, state, controls and idle policy. Keep stepping and
sensor tensors inside the simulator process; MCP carries coarse commands and
references. Evaluate [Viser](https://github.com/nerfstudio-project/viser) for a live
browser scene/control surface before committing to the old custom H.264 atlas
protocol. Choose live visualization separately from sensor outputs and static USD
inspection; a convenient viewer is not evidence of physics or sensor equivalence.

## Hardware and investigation evidence

The builder role, GPT-6 Luna, ran bounded read-only SSH inventory scripts against
`rozgo@rozgo-sim-pc` through `127.0.0.1:2222`. Recorded command wall times were
1.81 s for reusable-script discovery, 2.33 s for host inventory, 1.87 s for detail
and 2.05 s for the image follow-up. Local logs are
`/tmp/bioma-sim-infra-20261121.log`,
`/tmp/bioma-sim-infra-detail-20261121.log` and
`/tmp/bioma-sim-infra-images-20261121.log`; they are scratch evidence, not durable
artifact identities. No simulation or training was run.

Observed host: Ubuntu 24.04.5 LTS, AMD Ryzen 9 5950X (16 cores/32 threads), about
64 GiB RAM, RTX 4090 with 24,564 MiB total and 16,688 MiB free at that instant,
NVIDIA driver `615.71.09`. K3s node was Ready and inspected OpenShell workload pods
were Running. The OpenShell CLI connection was refused; its cause was not
diagnosed. Some inventory commands hit shell quoting/permission errors, so absent
image matches do not prove images were absent. A `mujoco-sandbox` checkout was found
at `/home/rozgo/BiomaAI/mujoco-sandbox`, revision `04ab9255316f`.

Current factory GPU device access is already qualified through image opt-in
(`NVIDIA_VISIBLE_DEVICES=all`) without a Kubernetes GPU claim. The 4090 is shared
with Embedding; allocation, memory isolation and training throughput are not
established by that access proof. Use the existing path for a bounded prototype,
measure shared-card behavior, and propose native placement/resource changes only
when evidence requires them. No mandatory GPU claims, quotas or new scheduler are
part of this proposal. See [USD GPU opt-in](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md#factory),
[checklist M7](../QUALIFICATION_CHECKLIST.md) and [plan section 18](../PLAN.md#18-usd-a-viewer-and-agent-tools-from-bevy_openusd).

Source snapshots for the audit: docs `8fcde32871ef`, Hub `085c5ab90ef3`, core
`9be8fac67816`, Bioma installation `211dd4d3d0da`. These identify inspected source,
not a qualified deployment of the proposed simulation service. No component tests,
deployed simulation probes or model-driven acceptance were performed.

## Proposed sequence and open decisions

1. Qualify the exact runtime on the 4090: module roots, real Newton/MuJoCo Warp
   stepping with articulated contacts, Warp compilation, camera path, package/asset
   loading and confined child lifecycle. Start with one supported Go2 task.
2. Run one finite rollout through Computer/Lore/factory/Hub/Tasks/Artifact. Verify
   outputs, caller access/refusal, cancellation, child cleanup and source replacement.
3. Add train, checkpoint, explicit resume and evaluate over recorded seeds. Measure
   memory, throughput, convergence and checkpoint compatibility with actual runs.
4. Broaden the library to Franka manipulation, then G1 and UAV-specific tasks as
   supported. Evaluate the live viewer and interactive lifecycle independently.

Open decisions: which first Go2 task and acceptance metrics; runtime and renderer
compatibility pins; robot asset licenses; policy portability contracts; checkpoint
cadence and storage; session sharing/ownership; measured shared-GPU capacity; and
whether any generic factory resource/placement extension is needed. The forthcoming
Axionomy investigation must establish its ontology, storage and scripting role and
how those boundaries fit before this proposal becomes an implementation design.
