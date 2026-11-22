# Simulation repository topology proposal — 2026-11-21

Status: proposed repository names, ownership and layouts; no repositories have been
created and name availability has not been checked. This investigation refines the
[integration proposal](2026-11-21-simulation-integration-plan.md),
[Axionomy boundary](2026-11-21-axionomy-simulation-investigation.md),
[first mission](2026-11-21-robot-lab-first-mission.md) and
[inventory/evaluation plan](2026-11-21-simulation-inventory-and-evaluation-plan.md).
Those records remain unchanged. Current designs and the architecture diagram are
unchanged; [PLAN section 21](../PLAN.md#21-simulation-integration-proposal) tracks
the pending direction. Implemented primitives and integration gaps are distinguished
below from proposed work.

## Four repositories first, one optional permission boundary

Split repositories by ownership and release boundary, rather than by every robot,
environment, script or run. The first four proposed names are:

| Proposed repository | Owner and purpose | Publication |
|---|---|---|
| `VeoveoAI/veoveo-mcp-sim` | Simulation application maintainers; Rust Hub SDK server, caller-bound admission, source materialization coordination, Tasks, Axionomy bridge/store, small PostgreSQL admission/query projection and inventory App | GitHub source; exact reviewed tree pushed to Lore for factory deployment |
| `VeoveoAI/veoveo-runtime-sim` | Simulation runtime maintainers; pinned Python/CUDA/Isaac Lab 3/Newton/MuJoCo Warp/Warp image and worker, trusted native task registration and closed-loop controllers | GitHub source and qualified image releases, pinned as the server's dependency |
| `VeoveoAI/veoveo-sim-library` | Library maintainers; reusable licensed robots, scene inputs, bindings, complete Rhai mission packages and suite templates | Native Lore content; no required duplicate GitHub repository |
| `BiomaAI/bioma-sim-inspection` | Bioma project team; selected library revision, team USD overlays, scenario binding, mission package/tests and evaluation inputs | Native Lore project; no required duplicate GitHub repository |

Add `BiomaAI/bioma-site-private` only when site scans, calibration or USD layers need
a narrower read policy than the team project. Its owner is the restricted site
group. This is a fifth content repository, not another running service.

The organization/name forms above are proposed display and ownership namespaces.
Actual Lore repository IDs identify dependencies and grants; a GitHub-looking name
does not establish a Lore URL or permission. Code repositories have GitHub and Lore
roles in the current workflow; content repositories need Lore alone. Do not create
`sim-runs`, `sim-evals`, a new Axionomy fork, or repositories per robot/script/run.
Runs and evidence use the existing owners from the inventory proposal.

The runtime placement is an explicit refinement of the earlier broad phrase
“server source/dependencies”: trusted Python task implementations and controllers
live in `veoveo-runtime-sim`, released as a pinned dependency of the Rust server.
The worker owns continuous physics/tensors and receives bounded commands. It holds
no MCP registration, Hub credential, database access or economic authority. The
Rust server owns admission and the semantic bridge, and the installation still owns
OpenShell placement, credentials and policy.

## Proposed code layouts

These trees describe responsibilities, not generated files or an existing API.
Component designs must be written before implementation.

```text
veoveo-mcp-sim/
  crates/veoveo-mcp-sim/
    DESIGN.md
    src/
      contract/             typed project/run/evaluation requests and references
      admission/            caller reads, resolved source closure, run binding
      semantic/             embedded Axionomy engine/store and request/report seam
      worker/               bounded versioned private IPC and process ownership
      runs/                 Task work and retained product bindings
      inventory/            native-source and authorized-product projections
      apps/                 Library, Runs and Evaluations views
  openshell/
    image/Dockerfile         pinned heavy runtime environment plus Rust tools
    run                      build Rust, install locked worker package, start server
  tests/                     owning component and composed acceptance scenarios

veoveo-runtime-sim/
  DESIGN.md
  runtime/                   image build and exact dependency inputs
  python/veoveo_sim/
    worker/                  private command/report admission and lifecycle
    tasks/                   trusted registered native environment extensions
    controllers/             waypoint follower and supported policy adapters
    observations/            declared terminal/metric extraction
  qualification/             hardware, module-root, reset and lifecycle checks
```

The image is private infrastructure for the simulation component, not another
public service. Keep runtime compatibility inputs authoritative in their owner;
the application pins the released image rather than reproducing package versions.
No project content can install arbitrary Python into that image. A new native task
or controller follows the trusted runtime source/release path. Content can choose
only an admitted registered task and its declared binding/configuration.

This follows the factory's existing source-build pattern. Only `openshell/image/`
is the environment-image build context; other repository files do not enter that
build implicitly. Its Dockerfile composes the pinned heavy CUDA/Lab environment
with Rust build tools. At startup, `openshell/run` builds the checked-out Rust
source and installs the exact locked worker source/package, never a moving Git
branch. Record both the runtime source/package identity and environment-image
digest. Exact dependency installation/packaging remains an implementation design
choice, not a new wire format. The first worker is a private child in the same
GPU factory sandbox, not an out-of-band service/container. Python/CUDA confinement
and compiler/cache access still require their own qualification. See
[factory packaging](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md#factory).

## Proposed content layouts and native packages

```text
veoveo-sim-library/                         native Lore content
  README.md
  robots/go2/
    usd/                                  supported representation and dependencies
    urdf/
    mjcf/                                 only when independently supported
    LICENSES/
    bindings/                             robot/controller/observation contracts
  scenes/warehouse/
    base.usda
    materials/
  missions/visit-stations/
    package.rhai
    definitions.rhai
    ontologies/
    laws/
    instances/
    scripts/
    lib/
    tests/
  suites/                                 reusable physical trial-binding templates

bioma-sim-inspection/                       native Lore project
  README.md
  scene.usda
  library/                                 native link to shared library root
  site/                                    optional native link to private site root
  overlays/inspection.usda
  missions/visit-stations/
    package.rhai
    definitions.rhai
    ontologies/
    laws/
    instances/
    scripts/
    lib/
    tests/
  scenarios/go2-inspection.json             proposed thin typed adapter binding

bioma-site-private/                         only when its ACL needs separation
  layout.usda
  scans/
  calibration/
```

Include robot representation provenance and licenses. USD, URDF and MJCF are explicit
supported representations, not a promise of lossless conversion or equivalent
dynamics. Qualify each robot/backend/task/controller combination. Curated checkpoint
bindings hold Artifact IDs, digests and observation/action contracts; training outputs
do not get copied into the library repository merely to become discoverable.

A reusable Rhai mission is a complete native package. A project can initially use
it directly at `library/missions/visit-stations/`. Copy/adapt it into the project's
own `missions/` only when the team deliberately owns different mission logic,
preserving provenance. There is no automatic template-update relationship. Do not
invent cross-package import resolution. A later native
Lore subtree link inside a permitted `lib/` location needs materialization/compiler
qualification before becoming a supported authoring pattern.

Compile only `missions/visit-stations/` as an Axionomy source tree. Its compiler
recognizes its native source paths and rejects foreign files; USD, robot assets and
scenario bindings remain outside that subtree. Native Axionomy experiment arms,
goals, strategies, objective definitions and economic tests remain in Rhai. Physical
trial matrices and gates belong in the simulation adapter only where Axionomy has
no native owner. See
[source tree](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/source/files.rs#L13)
and [experiment definitions](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/experiment.rs#L20).

`scenarios/go2-inspection.json` is a proposed typed integration binding, not a
working file format, catalog or general behavior language. It would name the
registered native task ID, root scene path, mission package path, checkpoint
Artifact ID and consumer-computed hash, observation/action contract, physics/policy
timing, seeds and mission goals/gates. Prefer references to native definitions over
duplicating their contents. The schema and its owner remain design work.

## USD composition without a custom resolver

An illustrative project root is:

```usda
#usda 1.0
(
    defaultPrim = "World"
    upAxis = "Z"
    metersPerUnit = 1
    subLayers = [
        @overlays/inspection.usda@,
        @site/layout.usda@,
        @library/scenes/warehouse/base.usda@
    ]
)

def Xform "World" {}
```

The base scene supplies the existing `/World` structure and assets; team/site layers
author opinions over compatible prim paths. Earlier sublayers are stronger than
later ones; the root layer's own opinions are strongest. Relative paths resolve
from the layer where they are authored, so dependencies inside the library remain
relative to library layers. See OpenUSD's
[sublayer API](https://openusd.org/release/api/class_sdf_layer.html) and
[default resolver](https://openusd.org/release/api/class_ar_default_resolver.html).

First materialize the authorized frozen composition to an ordinary filesystem,
preserving those relative paths. Do not start with a custom Lore `ArResolver`.
Required denied/missing layers fail preflight; never report a partially loaded
world as the requested scene. A public project variant without `site/` needs a
root/variant that does not require that private layer. Frozen inputs are read-only;
worker transforms and outputs are private run state, not writes into the shared
library. These “overlays” are versioned USD layers, distinct from Lore's local,
machine-specific layer mechanism.

Keep a stable prim contract such as `/World/Site` for the static environment.
The trusted native task spawns Go2 from the bound model at a declared articulation
prim and spawn point. Choose one owner of robot instantiation: a base USD scene
and an Isaac task must not each create the same robot. Layer validation includes
that contract, collision/material support, units and up axis; a file opening in a
static viewer does not establish correct robot contact dynamics or navigation.

## Native Lore pins, permissions and visibility

Lore already records a link as target repository/revision/subtree mounted in the
parent. Every parent revision pins exact linked content. Default auto-follow
mirrors branch operations, not the moving latest pointer. Use disabled branching
for a stable shared library dependency; upgrade through explicit link update and a
new project revision. Native nested links and subtree remapping work independently
of the Hub factory's stricter link policy. See
[native link design](https://github.com/VeoveoAI/lore/blob/main/docs/explanation/system-design.md#22-sub-repository-links),
[LinkReference](https://github.com/VeoveoAI/lore/blob/main/lore-revision/src/state.rs#L1382)
and [link add](https://github.com/VeoveoAI/lore/blob/main/lore-revision/src/link/add.rs#L106).

Grant the library, team project and optional private site independently. Proposed
library-maintainer, project-team and restricted-site groups express ownership/read
policy through actual group/repository IDs. Readers can use the library without
writing it; project writers do not gain private-site rights merely by editing a
link. A branch or sparse view is not an ACL. A repository is the partition boundary;
split a directory into another repository when its permissions differ.

Parent readers see link names and target identity even when they cannot descend.
Do not put secret information in a mount name in a broadly readable parent. A
parent grant does not imply a child grant. Views decide materialization, not access.
Revocation can prevent new authorized reads/launches; it cannot retrieve bytes
already downloaded into a Computer or worker. See
[partition boundary](https://github.com/VeoveoAI/lore/blob/main/docs/explanation/system-design.md#56-sub-repository-links-and-per-directory-access-control).

Full native client traversal opens a target repository connection; ordinary
identity-based auth obtains that repository's authorization. A supplied explicit
access token is reused rather than exchanged, so a parent-scoped bearer is not a
child credential. ThinClient `RevisionTree` checks link reads synchronously from
the incoming token and skips unauthorized subtrees; it cannot obtain another
repository token. Its partition announcements and link addresses expose the
native target identity needed for a separately authorized read. See
[context switch](https://github.com/VeoveoAI/lore/blob/main/lore-revision/src/repository.rs#L1424),
[token exchange](https://github.com/VeoveoAI/lore/blob/main/lore-transport/src/auth/exchange.rs#L267),
[link authorization](https://github.com/VeoveoAI/lore/blob/main/lore-server/src/grpc/mod.rs#L255)
and [tree protocol](https://github.com/VeoveoAI/lore/blob/main/lore-proto/proto/lore/thin_client/v1/model.proto#L130).

## Current generic read gap and owning changes

The native building blocks do not yet prove Veoveo's composed file path works.
The inspected Hub file implementation issues a token for the requested repository,
returns a file address without retaining its resolved repository, and fetches
content under the original repository. Its public tree entry omits link target
details; the factory read path discards partition messages. The USD gather path
reads root and dependencies under one repository/branch and does not freeze that
branch to the root's resolved revision. Thus independently granted linked assets
and fully frozen USD dependency resolution need implementation/qualification.
See [Hub files](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/bin/hub/contributions/lore/files.rs#L326),
[factory reads](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/bin/hub/contributions/lore/factory/read.rs#L110)
and [USD materialization](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/src/stage.rs).

Extend the existing generic Hub/Lore read boundary, and SDK consumer support where
needed, to resolve/expose native target repository, pin and subtree and use a
current caller-bound token for each target. Reuse native machinery rather than a
custom link manifest. Repo, USD and simulation consume that correction. Keep
simulation-specific contracts out of Hub. No new credential proxy or authorization
as latest pusher is proposed. A pusher's materialized private bytes or a cache hit
never prove a later caller may read them.

An authorization matrix must cover project-only access, missing library grant,
private site excluded, required private site refused, warm caches, grant revocation
and separately granted targets. Distinguish absent/denied content from overload and
other read failures; a required unresolved dependency cannot become an empty world.
These are proposed qualification cases, not tests executed in this investigation.

## Ordinary deployment first, deliberate project runners later

Deploy one ordinary factory server from `veoveo-mcp-sim`; a caller selects a content
project by source reference. Links inside that content do not start servers by
themselves. Keep the library out of the factory server's top-level tree: in a
factory-served code revision, top-level links request one project runner per link.
Hub deliberately serves each runner's tracked branch at latest, distinct from
native immutable link pins. See the
[factory runner contract](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories).

A later persistent operating mode can deliberately use one factory runner per
project. It still needs current caller child-source authorization, frozen per-run
inputs and trusted native Python. A linked project is not authority to install
code or leak a runner pusher's cached site data. Do not adopt this mode merely to
display library assets or create an inventory card.

## Run flow and evidence ownership

1. Resolve the project alias once to a full revision. Discover required native
   linked closure and authorize each source repository as the current caller.
2. Bind selected physical assets, USD variants/payload/load set and dependency
   closure, checkpoint/policy contract, trusted runtime source/package and image,
   server source and Axionomy/package revision to the run. Required dependencies
   cannot resolve through ambient absolute/network paths at worker runtime.
3. Emit a proposed immutable input record mapping logical paths to repository IDs,
   exact revisions/subtrees and content digests. This is derived provenance; native
   pins remain canonical. It is not another mutable lockfile or registry.
4. Materialize read-only inputs and compile/validate the Rhai mission subtree.
   Reject missing inputs, incompatible contracts and source mismatches before
   launching physics.
5. Start finite work through core Tasks and a private worker. Versioned/schema-bound
   IPC carries semantic goals/budgets/results, not a 200 Hz service RPC. The local
   worker updates the controller/environment loop.
6. Axionomy validates proposed requests and accepted observations with ref CAS and
   request/world-sequence fencing. Physical execution is not transactional or
   exactly once; interrupted/unknown outcomes follow the earlier explicit policy.
7. Publish products to Artifact and then the run/evaluation report. Preserve native
   exact U256 objective values as well as measured physical data. A clean native
   Axionomy store export can retain semantic history. A claimed resumable
   simulation snapshot additionally requires a matched, qualified physical
   checkpoint plus runtime and sequence identity; semantic export alone cannot
   resume physics. Never copy an open database and call it a consistent snapshot.
   The first finite evaluation need not implement resumption.

Exact pins and seeds establish input traceability, not bitwise GPU determinism.

Artifact `derived_from` references only Artifact IDs; the explicit Lore closure
belongs in report bytes. Outputs begin private. The caller can share reports and
selected evidence through Artifact independently of source grants, subject to
current authorization. There is no automatic transitive sharing: sharing a report
does not share its children or the private site repository. A published result may
reveal information derived from private inputs, so selecting what to publish is a
deliberate caller action, not an inferred group grant.

## Implementation sequence and proof limits

First design/qualify generic exact linked reads and USD dependency freezing with
the existing owners. Introduce runtime/server components with their own designs,
using the current GPU opt-in and measuring the shared 4090. Populate one library
Go2/base scene and one project mission only after these contracts are concrete.
Qualify a finite visit-A/visit-B/return mission, adverse/reset outcomes, caller
access/refusal, source replacement and retained paired exports before broadening
libraries or persistent project runners.

Hub owns generic link reads; SDK exposes reusable consumer contracts; USD owns stage
composition/materialization; Repo owns source inspection; Artifact owns outputs;
Axionomy keeps native package semantics; simulation owns the adapter and composite
run binding. Each owner writes design changes before code in the same branch.
No new repository, infrastructure path or hidden compatibility mechanism was
introduced by this proposal.

Coordinator GPT-6 Astra audited Hub/USD/platform behavior; coder GPT-6.1 Sol audited
native Lore and wrote this record. Inspected source identities: Lore
`344647cd44356a47ebb3409061796a1116951c54`, Hub `085c5ab90ef3`, USD
`ccffe9af115f`, Axionomy `3c63b67fd97f8e2a6464cec37121be2cde3d11e6`. Lore was clean.
The native audit loaded `lore-development` and read engineering principles,
glossary/language and relevant system design; the coordinator also read the
comments standard. Documentation work follows the documentation repository's
instructions. This is source inspection, not a deployed
linked-read proof or physics qualification. No CLI probes, builds, tests, installs,
repository creation, commits or pushes ran for this record.
