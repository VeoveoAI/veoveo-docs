# Axionomy and simulation investigation — 2026-11-21

Status: investigation recorded; integration direction proposed, not implemented or
qualified. This supplements the saved
[simulation proposal](2026-11-21-simulation-integration-plan.md), which remains
unchanged. Current design remains in [ARCHITECTURE.md](../ARCHITECTURE.md) and its
owning designs; [PLAN.md](../PLAN.md#21-simulation-integration-proposal) tracks the
pending decision.

## Vision and recommended boundary

Veoveo lets a person work through their agent in a private Computer, author source
and publish it through Lore, then use the deployed service through the Hub. The
factory and OpenShell own deployment and execution isolation; Tasks describe long
work and Artifact owns its produced bytes. Simulation should use those same
boundaries rather than establish another agent runtime or job platform.

Axionomy supplies executable domain semantics: distinct Account, Asset, Rate and
Role types, exact quantities, legal exchanges, commitments, observations and
objectives. Isaac Lab supplies the continuous physical world, native controllers,
GPU inference and training. A shared robot/task/policy/experiment library connects
them: a robot model is not a policy, a locomotion policy is not a navigation task,
and an experiment binds their exact versions and measurement contract.

For the first integration, embed `axionomy-engine` and `axionomy-store` in the Rust
`veoveo-mcp-sim` service, with a private store per experiment and one owner of its
live ref. Run a pinned private Python Isaac Lab 3/Newton/MuJoCo Warp worker through
the proposed simulation runtime. The simulator receives no database or server
identity. Introduce a standalone Axionomy MCP service later only when shared or
persistent ontology workflows require it; a new global service is unnecessary for
this experiment boundary.

Rhai authors scenario rules, decisions, observations and objectives. Native Python,
Warp and controllers own physics, tensors and continuous training. Do not inject
Python or an IO callback into the pure Rhai host to join the two.

This follows Axionomy's intended outside-proposer seam: its simulation contract
explicitly names MuJoCo as a simulator that submits exchanges through a transport.
Embedding first does not tie the ontology to Isaac; an independent persistent
economy or real robot can later use the same request/result boundary. See
[outside proposers](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/docs/SIMULATION.md#L262).

## What the source establishes

The audited Axionomy tree was clean at
`3c63b67fd97f8e2a6464cec37121be2cde3d11e6`. Its runtime scripts read economic state
and propose exchanges, using exact arithmetic and host-seeded randomness. Imports
resolve only to scripts the package store keeps; the host registers no physics,
network or process API. Separate authoring Rhai can build the full domain package.
This distinction avoids treating a pure execution host as a limit on authoring.
See [script contract](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/script.rs#L1),
[host registration](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/script.rs#L307)
and [authoring host](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-authoring/src/program.rs#L44).

`tick` is an ordinary work-league ontology rate selected by its `season` proposer.
It is not a core physics operation. `choose` exists as an internal strategy method,
not a universal physics API. The existing `axionomy-rl` adapter freezes a finite
list of exchanges, steps by action index, and rejects scripted candidate sets or
instances with free roles. Its float observations and rewards are learning
projections over exact state. It is not a batched torque or GPU tensor interface.
See [domain tick](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-problems/packages/work-league/scripts/work-league.rhai#L431)
and [RL implementation](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-rl/src/lib.rs#L106).

Refs are implemented, even though some continuous-agent planning prose describes
them as future work. A forward move checks the expected point and ancestry, then
uses compare-and-set; frames expose the steps a live ref committed. Repeating
advancement when the ref already equals the requested target is idempotent. This
establishes a committed trajectory and conflicts, not authority to move a ref or
execute physical work. The reference HTTP handler
accepts state/path/body without a caller principal or executor permission check.
Veoveo must enforce proposer versus reporter authority at its authenticated service
boundary. See [ref advancement](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/refs.rs#L82)
and [HTTP handler](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-studio-server/src/refs.rs#L47).

## Proposed request and result loop

```mermaid
flowchart LR
  P[Pure Rhai proposer] --> E[Kernel validates exchange]
  E --> C[Apply and CAS live ref]
  C -->|committed request only| B[Authenticated simulation bridge]
  B --> S[Bounded skill: N physics substeps]
  S --> R[Measured result and Artifact evidence]
  R --> V[Validate report and consume pending request]
  V --> C
  C --> P
```

Only a request committed on the live ref drives the authoritative world. The bridge
correlates it with a durable Veoveo Task and dispatches a bounded skill to the
worker. At the boundary, an accepted report consumes the pending token once,
records the outcome and advances semantic simulation time by the duration actually
completed. A tick rate can express that clock update as ordinary domain behavior.

For illustration, 24 substeps at `dt = 1/240 s` make a 100 ms decision window. This
is a design example, not a measured latency or selected robot-control frequency.
A valid controller may continue its current action when no new decision arrives;
rendering reads the same authoritative physical world. Explicit task policy governs
when continuing is allowed. Operational timeout uses wall time and is distinct
from completed simulation duration.

Rhai can choose among semantic skills or parameterized requests. The worker can
report at fixed windows or declared physical events, avoiding an MCP/database
roundtrip for every physics step. Do not duplicate Veoveo Tasks with another
scheduler inside the ontology: Tasks track execution, while the semantic trajectory
tracks what was committed and accepted.

## Measured values and admission

The existing kernel supports named `Quantity` parameters on exchanges, computed
amounts and rate conditions with equality and upper/lower bounds. A result rate
can consume a pending request, check a reported duration or cost, and produce a
denominated observation. Missing and unknown parameter names are rejected. The
first slice needs an ontology and adapter, not a new kernel callback. See
[exchange parameters](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/src/exchange.rs#L25),
[computed amounts and conditions](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/src/rate.rs#L792)
and [parameter checks](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/src/economy.rs#L1765).

Quantities are checked unsigned 256-bit integers, serialized as decimal strings.
Declare denomination, scale, rounding and admissibility for each projected metric.
Reuse `axionomy-units`, whose exact `Rational64`/`uom` authoring layer validates
denominations and rejects non-atomic values; do not invent another units framework.
Floating-point quantization belongs to the simulation adapter before that exact
boundary. See the [units contract](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-units/README.md).
Reject nonfinite and out-of-range physics values before conversion; signed values
need an explicit representation. Keep full tensors, poses, images and continuous
rewards in simulation outputs instead of encoding every component as a balance.
See [quantity semantics](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/src/quantity.rs#L23).

Kernel validation proves that the submitted result obeys the ontology's bounds and
conservation rules. It assumes the external measurement supplied at that boundary;
it does not prove that the rollout produced it. Reporter authentication, correlation
and evidence are therefore part of the simulation adapter's responsibility.

Keep intended, observed and evaluated outcomes distinct. The ontology can reject
an impermissible command, but it cannot reject away an accident or overspend.
Admit credible adverse reports: fall, damage, budget overrun and incomplete work.
Debt/overrun can use separate positive assets instead of negative balances. A
malformed, nonfinite or mismatched report interrupts or quarantines the observation;
it does not prove the physical world stayed unchanged or authorize blind replay.

## Counterfactual work, crashes and fencing

An ontology fork is cheap; a physical fork needs a cloned world or qualified reset
of the complete physical state. A proposer may evaluate private alternative worlds
and select an exchange, but current Axionomy native search explores economic
transitions. An asynchronous GPU simulator-in-search adapter is not implemented.
Never execute a losing speculative branch in the live world.

Speculative rollout results are predictions, not authoritative observations. First
select a command, execute it live, and report its actual outcome. Promoting an
entire simulator-only branch would need an explicit paired ontology/physics
checkpoint-promotion contract; ref CAS does not supply one.

Ref CAS makes one committed head win. It does not make physical work transactional
or exactly once: a failed CAS cannot undo a rollout, and an executor crash may lose
the acknowledgement after work happened. Correlate request ID, expected point,
world generation and sequence. Reject duplicate/stale reports and consume the exact
pending request only once. A crash with an unknown physical outcome stays explicitly
interrupted or lapsed under the declared policy; do not invent failure or repeat it
blindly. Use the original proposal's Task interruption/process cleanup rules.

## Storage and composite checkpoints

| Owner | Proposed contents |
|---|---|
| Lore | Rhai package source, scripts and tests; trusted native environment code; robot assets, USD scene inputs, bindings and experiment configuration |
| Private Axionomy redb store | Semantic state/history, receipts, experiment definitions and the single owning live ref; no concurrently shared writable database file |
| Veoveo Tasks | Run execution status, cancellation and outcome, linked to the semantic request/trajectory |
| Artifact | Safely exported store/package, physics checkpoints, policy weights, video, tensors, reports and their provenance |

Export through Axionomy's store/package API rather than copying an open database.
Factory sandbox disk is disposable; a recoverable experiment needs its consistent
export and paired physical checkpoint in Artifact. These are recovery artifacts,
not a reason to add development-state migrations or another storage authority.
See [store export](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-store/src/lib.rs#L317)
and [package export](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/package.rs#L201).

An economic point retains its exact rate book, constants and invariants in the
state tree. Scripts, goals, objectives, strategies and package definitions are
mutable named definitions; package replacement preserves historical runs but can
replace their current interpretation. Pin complete package bytes/hash and source
revision, not only the economic root. See
[state tree](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-store/src/state.rs#L1),
[script replacement](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/lib.rs#L194)
and [package replacement](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/package.rs#L265).

At a declared decision boundary, pair the Axionomy point/root, package hash and
engine revision with the physical integration snapshot, controller hidden state,
RNG states, simulation clock/sequence, robot/scene dependency closure, runtime image,
configuration and Artifact identities. Publish the pair only when both sides are
consistent. A semantic root alone does not identify this composite state.

A published USD scene is a versioned input. The worker owns its live transforms;
it does not write Lore on every tick. A small explicit binding can associate a
robot account with a scene prim, controller and observation contract. This should
remain an adapter contract, not a second general scene or behavior language.

Isaac Lab's `get_state`/`reset_to` expose useful pose, velocity and joint state, but
that does not establish a complete solver/controller/RNG snapshot. Inspect and
qualify every additional state the selected stack needs. The pinned
[Isaac Lab reset_to restore path](https://github.com/isaac-sim/IsaacLab/blob/v3.0.0/source/isaaclab/isaaclab/scene/interactive_scene.py#L519)
and its [get_state snapshot path](https://github.com/isaac-sim/IsaacLab/blob/v3.0.0/source/isaaclab/isaaclab/scene/interactive_scene.py#L592)
are starting points. MuJoCo documents integration state and warmstarts in its
[3.12 simulation guide](https://mujoco.readthedocs.io/en/3.12.0/programming/simulation.html).
CPU MuJoCo replay properties do not automatically qualify GPU Newton/MuJoCo Warp.

## Proof scope and proposed demonstration

Scope the first ontology to commitments and accepted observations. Economic replay
can be exact conditional on recorded measurements. Physical accuracy, repeated
rollout tolerance and checkpoint replay need separate qualification. A compressed
ontology observation can omit hidden controller/contact state, so it may not be a
Markov description of the physical world. Deriving or verifying the entire physical
world inside the ontology would be a much larger semantic project.

Axionomy's Lean specification proves economic meaning and Rust is checked against
its conformance fixtures. Neither proves the external physics solver. Keep synthetic
ontology fixtures, real simulation results and model-driven acceptance as distinct
evidence classes.

A useful demonstration is Go2 warehouse inspection: compare a safer route with a
shorter/riskier one under time, energy and information objectives, using a bounded
navigation skill and real controller. First qualify the controller and task-specific
navigation capability; robot_lab locomotion support alone does not make navigation
ready. Then compare alternative physical rollouts, and only then add learning.
Franka manipulation follows once the boundary works.

An ontology requests bounded capabilities such as locomote, inspect or grasp;
an explicit qualified binding chooses the robot, native task and policy. Keep
Isaac's low-level shaping rewards distinct from mission-level objective vectors
derived from accepted observations. Evaluate ontology decisions at episode/skill
boundaries first and measure before batching; this proposes no redb/Rhai/MCP call
per GPU environment per physics substep.

Proposed milestones:

1. Pure ontology fixtures: request/result laws, bounds, objectives, duplicate and
   stale settlement. Label all supplied outcomes synthetic fixture data.
2. One real request/result: pinned Go2/controller/scene, measured skill duration,
   semantic update and Artifact evidence through the Veoveo service.
3. Failure fencing: cancellation, source replacement, worker crash, unknown result,
   duplicate delivery and losing CAS without duplicate physical dispatch.
4. Paired checkpoint/export and replay with declared tolerances and state coverage.
5. Private counterfactual rollouts selecting the next committed skill; then learning
   and a richer robot/task/policy library.

## Evidence and remaining decisions

The coordinator's architecture/source analysis used GPT-6 Astra; the targeted code
audit used the coder role, GPT-6.1 Sol. Tool work was read-only source inspection
(`rg`, numbered file reads and Git identity/status). No runtime, test, build,
training or simulation qualification ran in this investigation, and no physical
timings or convergence results were measured. Prior host/GPU inventory remains
infrastructure evidence only, as recorded in the original simulation proposal.

Open: first ontology and units, navigation/controller suitability, reporter
authority/correlation details, paired snapshot completeness, physical reset and
counterfactual cost, sharing and retention, and the exact supported runtime tuple.
No kernel modification is justified by the inspected first-slice requirements;
settle these adapter/design choices before implementation.
