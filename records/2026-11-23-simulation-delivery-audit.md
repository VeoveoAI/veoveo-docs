# Delivery audit of the first Bioma simulation mission

The first mission runs through a Veoveo MCP tool. An owner arriving at the Hub
home page has no Simulation entry point to launch it or review a previous run.
The release proved the execution path. The remaining delivery is the operator's
path from project to run to evidence.

The November 21 proposal described Library, Runs and Evaluations. The agreed
implementation narrowed this to one robot, one project, one mission and exact
replay. The broader inventory App was explicitly deferred. The owner's later
requests made the browser launch and review workflow, inspectable decisions and
GPU recording explicit requirements for this mission. The original N1–N5 checks
could all pass through a Computer without visiting the Hub home page.
[Inventory proposal](2026-11-21-simulation-inventory-and-evaluation-plan.md) ·
[First mission scope](../PLAN.md#21-simulation-integration-proposal) ·
[Qualification checklist](../QUALIFICATION_CHECKLIST.md#n-first-bioma-inspection-mission)

## Delivered and qualified

| Requirement | Shipped evidence |
|---|---|
| Qualified robot and backend | Go2 Flat, checkpoint 6498, Isaac Lab 3.0.0, Newton and MuJoCo Warp on the reference RTX 4090. The robot visited A, B and dock in 4,780 physics steps, or 23.90 simulated seconds. |
| Team ownership and shared source | The Bioma-owned Lore project composed the shared robot and warehouse with team-authored waypoint and floor overrides. The accepted input closure contained 24 files. The running worker loaded the admitted URDF and composed floor. A second principal with project access and no library grant was refused before Task creation. |
| Mission decisions | Bioma's Rhai policy issued each request. The worker reported each measured arrival. Axionomy committed six exchanges and retained the initial and terminal refs. This run has one actual path. |
| Execution, cancellation, failure and replay | Native Tasks executed the mission. A separate cancellation during B prevented dock dispatch. A separate A-leg timeout retained 200 steps and zero visits. Replay after the project head advanced selected the same frozen inputs and produced a new run with its own report and observations. |
| Durable results | The accepted Task retained three private Artifacts: the 22,054-byte report, the 143,360-byte native history export and the 14,658-byte worker log. The report binds the Task-local ID, worker invocation, source revisions, controller, runtime, outcomes, and arguments for a fresh pinned run. |

The maintained code lives in `veoveo-mcp-sim` and `veoveo-runtime-sim`. The
reusable source lives in the native Lore library `veoveo-sim-library`. Bioma's
reference content lives in the native Lore project `bioma-sim-inspection`.
The Rust server and private Python worker form one deployed component.
[Hosted release](2026-11-22-go2-inspection-release.md) ·
[Team project and adapter](2026-11-22-go2-project-and-adapter.md) ·
[Owner's model-driven acceptance](2026-11-22-go2-model-acceptance.md)

## What the operator still lacks

| Operator action | What is available | Missing delivery |
|---|---|---|
| Find and run this project | The Sim server registers `sim__run`. It accepts a repository, revision, controller Artifact ID and SHA-256. Repo, USD scenes and Artifact each expose their own inventory. | A Simulation card and App from Hub home. Show the project, robot, environment, team layer, Rhai package and qualified controller together. Let the owner submit the admitted selection without assembling IDs. |
| Follow a run, return to it and rerun it | Native Task methods support progress and cancellation. A retained report supplies replay arguments. Artifact retains results independently of Task lifetime. | A runs view to monitor and cancel a Task started there, find earlier readable reports, understand success, failure or cancellation, and rerun the selected report’s exact inputs. The SDK scopes live Task polling to the view that started it. |
| Understand why the robot moved | The original semantic store opens in Axionomy Studio. A separately prepared HTML viewer shows one successful run using Axionomy's own tree, exchange and account inspectors. Step 2 records 1,296 steps, consumes `pending/a` and produces `ready/b`. | Open the selected run's authorized snapshot through those native components. Relate each request or outcome to the corresponding worker observation when one exists. The same path should explain where a timeout or cancellation stopped execution. |
| Watch the selected run | A separate worker harness rendered and encoded 479 frames on the RTX 4090. It sent the three goals directly to the worker. Its endpoint observations matched the hosted report. | Put the GPU capture path in the hosted worker and retain its media as a member of that invocation. Show available or partial footage explicitly. The original hosted Task ran headless and has no footage of its own. |
| Inspect the source models and scene | The guide links the original URDF, meshes, robot thumbnail, orbitable USDZ and a flattened environment. The original URDF gave no native thumbnail. The Hub USD viewer reported an unresolved linked warehouse layer for the authored project stage. Physics loaded that stage successfully. | Surface the existing assets from the project and the run. Clearly identify derived previews. Resolving the authored team/library stage directly in the browser remains a separate USD viewer gap. |

[Current one-run guide](https://veoveo.bioma.ai/view/artifact/01a209d6-4d59-7903-a03c-0f8077ba6e88/go2-inspection.html) ·
[History provenance](2026-11-23-go2-axionomy-history.md) ·
[Recording provenance](2026-11-23-go2-live-camera.md) ·
[3D asset and preview provenance](2026-11-23-go2-visual-evidence.md)

## Scope of the next acceptance

The smallest closure is one native App in the existing simulation server. It
uses caller-authorized Lore inputs, native Task controls, the private worker's
GPU recorder, readable Artifact reports and Axionomy's existing inspectors.
Start with the qualified Go2 project. Prove the journey from Hub home to a new
run, its own video and semantic history, and a pinned rerun. Then exercise an
A-leg timeout and cancellation during B through the same interface. Check the
second account's access separately for sources, Task ownership and retained
Artifacts. A report grant applies only to that Artifact.

The shared library currently offers one qualified robot and one flat environment.
The Rhai package defines three objectives and one ordered strategy. The broader
plan's multi-robot library, alternate station-order trials and comparative
evaluation products remain future work. Dedicated query tables, persistent
runners and resumable physics are outside this acceptance.
[Run and Apps contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/apps/DESIGN.md) ·
[Original robot and mission proposal](2026-11-21-robot-lab-first-mission.md)

## Review evidence

GPT-6 Astra compared the proposals, shipped route declarations and worker
design with the dated records. A fresh signed-in Chrome visit to Hub home
showed eight cards: Artifacts, Factory, n8n, Preparar reunión, Repo, Time,
USD scenes and Your Computer. The Sim server declares one Task tool and has no
MCP App resource. The release's model-driven check used
`deepinfra/XiaomiMiMo/MiMo-V2.6-Pro` to submit a run and inspect its report
from the owner's Computer. This audit used the existing runs for evidence.
