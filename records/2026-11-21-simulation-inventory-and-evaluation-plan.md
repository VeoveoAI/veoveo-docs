# Simulation inventory and evaluation proposal — 2026-11-21

Status: investigated and proposed, not implemented or qualified. This continues the
[simulation integration](2026-11-21-simulation-integration-plan.md),
[Axionomy boundary](2026-11-21-axionomy-simulation-investigation.md) and
[robot_lab first mission](2026-11-21-robot-lab-first-mission.md) records, which remain
unchanged. [PLAN section 21](../PLAN.md#21-simulation-integration-proposal) tracks
the pending direction. Current facts below describe inspected source; proposed
objects, tools and views describe work still to design.

## One inventory view over existing owners

The recommendation is one coherent simulation inventory view backed by the current
owners, with a small simulation-owned integration layer and query index. A person
and their agent author in a Computer, publish source through Lore, deploy trusted
simulation code through the factory, and call it through the Hub. Tasks govern
execution and Artifact holds products. Axionomy owns semantic state and evaluation
definitions inside the simulation component. This adds no global registry or second
platform. See the [architecture](../ARCHITECTURE.md).

Keep definitions, executions and evidence distinct. A useful typed model is:

| Object | What identifies it |
|---|---|
| Robot | Source asset/configuration and exact revision; geometry, joints, actuator/sensor contract |
| Scene | USD entry point, selected variants and resolved dependency closure |
| Simulation environment | Native registered Gym task ID plus configuration and source; distinct from the scene and runtime image |
| Controller | Native source or weight Artifact, with observation/action/joint-order/scaling contract |
| Mission | Axionomy package, goal, strategy and objective definitions |
| Evaluation suite | Native experiment definitions plus explicit bindings to physical trials |
| Simulation run/episode | One admitted physical execution, its inputs and outcome |
| Evaluation product | One frozen invocation or rescoring result, its constituent trials and evidence |

Hub branch/deployment selection is not a named simulation environment. An Axionomy
`RunId`/`Point` is not a physical-run ID or a core Task ID: one evaluation Task can
contain several trials, and one physical trajectory can span forked semantic runs.
Expose these native identities. Add typed simulation run/evaluation identities only
where the composite object has no native identity; do not remint every package,
script, function or source file.

## Source discovery, validation and launch

Build source inventory from repositories the caller may read, at exact Lore revision
and path, and from native task registration in the trusted installed runtime. Repo
already owns source browsing/history and USD owns scene discovery/inspection. They
remain the read paths rather than being copied into a simulation source database.
See [Lore files](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#files-from-lore),
[Repo](https://github.com/VeoveoAI/veoveo-mcp-repo/blob/main/crates/veoveo-mcp-repo/DESIGN.md)
and [USD](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md).

For example, a project may hold `missions/visit-stations/package.rhai`,
`definitions.rhai`, `ontologies/`, `laws/`, `instances/`, `scripts/`, `lib/` and
`tests/`, with USD and robot assets beside that subtree. Compile only the mission
subtree: Axionomy's source compiler admits its native source paths and rejects
unknown file kinds. Trusted Python environments live in deployed simulation server
source/dependencies. Do not create a handwritten `catalog.yaml` or another script
registry. Expose package/module/function and relevant native definitions.

Axionomy already supplies manifests, package contents, typed definition getters,
prefix listing and original source retrieval. Its build checks vocabularies,
dependencies, declared ontology interfaces and economic tests. `validate`, `test`
and `build` reuse that compiler; these checks do not establish physical behavior.
See [source files](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/source/files.rs#L13)
and [build/test path](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/source/mod.rs#L497).

Unpushed work remains a draft in the Computer. Mutable aliases such as `main` are
useful for browsing; launch resolves source revisions, package bytes/hash and engine
revision, native server source/runtime image, backend/configuration, robot/controller,
USD variants/dependencies, checkpoint and seeds. A package version label is not a
content digest. Recheck current read permission, materialize private inputs and reject
a mismatch before physics starts. An invalid newer revision gets explicit diagnostics;
do not silently execute an older validated revision under its name.

Source discovery/status caches are derived and rebuildable by revision. A cache hit
never grants access. A linked runner tracks its linked branch at `@LATEST`, even
when the parent's link names a pinned revision, so admission records the actual
resolved parent and linked revisions. Top-level Lore links start runners; use them
only for deliberate project-content runners, not one per robot or environment.
Ordinary asset references/files suffice for library contents. Linked content cannot
automatically import arbitrary Python. See
[linked repositories](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories)
and [execution identity](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#execution-composition-and-deployment-identity).

## Storage, lifecycle and durable products

| Owner | Proposed inventory responsibility |
|---|---|
| Lore | Source and native metadata: robot/scene/environment/controller bindings, Rhai missions/tests and suite definitions |
| Private Axionomy redb | Working semantic history, receipts, refs, native groups and results, with one owner per experiment |
| Simulation server's PostgreSQL schema | Admission records and source/run/Task/Artifact bindings; rebuildable discovery/query projections |
| Core Tasks | Operational execution/cancellation/outcome for the owning caller and deployment |
| Artifact | Immutable reports, consistent store/package exports, physical checkpoints, weights, traces, videos and tensors |

The redb store is domain work product, not a new private control-plane database.
PostgreSQL holds simulation-owned integration facts, not copied kernel balances or
another Task status machine. Large tensors and benchmark media belong in Artifact.
Factory disk is disposable, so recovery needs safe exports and paired checkpoints.
Use Axionomy's snapshot/export API, not a copy of an open database. Its export follows
selected definitions/refs/groups and run ancestry; `BuiltPackage::archive` closes
the exported destination before reading bytes. See
[export](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-store/src/lib.rs#L311)
and [archive](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/source/archive.rs#L34).

Native `Immediate` durability commits the local file; it does not make that file
survive sandbox recreation. Show the last published paired checkpoint/semantic
point separately from the live unpublished tail. A completed run is archived only
after its export reaches Artifact. Interruption can lose the tail; classify it
unknown/unavailable rather than promising a complete history. Stronger durability
for a persistent world requires an explicit future owning-design decision, not a
new persistence fallback.

Current Tasks are principal/profile/deployment scoped, with a default seven-day TTL.
They are operational records, not a durable shared experiment archive. Artifact
retention is separate; Task expiry does not imply output expiry. A retained run
resource/product may outlive its Task through retained reports and the integration
index. A missing Task means its execution record may have expired, not that the
experiment never happened. See
[caller access](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/task/DESIGN.md#caller-access)
and [retention](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/task/DESIGN.md#retention).

At completion, publish outputs first, then a typed final run report linking stable
Artifact IDs, source identities and complete/partial outcomes. Preserve failures,
interruptions and unavailable members explicitly. Cross-service publication is not
one transaction. Artifact bytes and creation metadata are immutable; its ID is not
a content hash and it does not verify a consumer-supplied digest. Compute hashes in
the simulation consumer and record their algorithm. `derived_from` links Artifact
IDs only, so Lore provenance belongs in explicit typed report/source fields. Signed
URLs are temporary transfer capabilities, never durable provenance identities.
Keep mission outcome distinct from infrastructure/Task outcome: a fall, worker
crash and publication failure mean different things. A failed/canceled Task can
have a retained diagnostic report linked by its simulation run record without
turning the Task into a success.

## Current access and discovery constraints

A project is a Veoveo group, not a new workspace ID or data realm. Source access is
checked through Hub/Lore as the caller; Repo and USD already apply those checks.
Artifact access follows its current owner/read/share grants and caller data labels.
Artifacts are private by default. Sharing a root report does not share the
checkpoints/videos/exports it references. A deliberate publish/share operation uses
the caller's current authority and explicit group grants on the report and selected
members. Source permissions remain separate, and partial visibility must be clear.
See [Artifact access](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#access-control)
and [calls from servers](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#calls-from-other-servers).

Initially, live admission/run visibility follows the existing owner-scoped Task
boundary; retained product access follows Artifact. Cached catalog rows never
substitute for a current read. Do not join another component's schema or mirror its
ACLs privately to decide permission. Data labels are security labels, not robot/task
keywords; taxonomy belongs in typed metadata/source and Axionomy tags.

For shared completed discovery, start with Artifact's already-authorized search and
reads, then enrich simulation fields only after admission. Its generic list filters
are limited, including owner, media type, name and release state; it is not a robot
registry or a relational experiment database. Knowledge indexing uses name and string
metadata, not the contents of binary redb files. Reports therefore need explicit
searchable kind, robot, task, mission, suite, outcome and source identifiers alongside
typed details. Numeric comparisons use typed values, not semantic-search ranking.
Artifact metadata is capped at 16 KiB of JSON. Put the complete resolved input
closure in typed report bytes and only its searchable summary in metadata; Artifact
does not interpret that object as a simulation schema. See the
[metadata contract](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/src/contract/values.rs#L17).
Metadata is caller-supplied: `kind=simulation` or `qualified=true` proves neither
production nor qualification. Simulation validates the typed report against its
retained run binding, platform-filled provenance and pinned tuple; imported reports
remain identified as external. Provenance establishes the producer, not physical
correctness. Qualification follows explicit evidence scope and results.
See [Artifact knowledge](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#knowledge)
and [lists](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#lists-and-paging).

The simulation component can expose exact structured queries over records it owns.
SDK knowledge search is optional: each server owns its collections and read rule,
and clients federate across servers. `PgKnowledge` cannot automatically evaluate
remote Artifact/Lore grants inside SQL. Efficient rich shared faceting or relational
queries across products remain a gap requiring an explicit owner API/read-rule
design, not a claim that existing generic search already supplies them. See
[SDK knowledge](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#knowledge).

## Native Axionomy evaluation and inventory

Axionomy's manifest carries name/version, format, host API, refs and definitions.
Studio's package projection already exposes experiment arms/limits, strategies,
objectives, goals and candidates. Reader APIs list runs/steps, exact tag matches,
definition/ref prefixes, branches, group members/summaries, run/step metrics and
quantiles. These are per-store queries, not federation. Run/group IDs are unique
across stores; refs/definition paths can collide. Native evaluation groups are not
Veoveo sharing groups. See
[package projection](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-studio-api/src/packages.rs#L202)
and [store queries](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-store/src/read.rs#L400).

Native experiment definitions bind starts, strategy arms, goal, objectives, trial
count and effort. Trial seeds are matched across arms. Effort's expansion budget
and turn horizon are not GPU time, physical duration or training iterations. Native
`run_experiment` still executes economic strategies; the external Isaac trial runner
is an adapter to implement. Reuse definitions and seed schedules without advertising
an existing physics hook. See
[experiment execution](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/experiment.rs#L172).

`results(path)` is the last completed invocation; a later invocation replaces that
named definition while prior runs/groups remain. Preserve an immutable evaluation
export/report per invocation. Failed/interrupted invocations may leave previous
completed results in place; bind evaluation to its invocation/group and completion,
never treat existing named
results as success of a new attempt. `measure(point, objective)` uses currently
installed objective/script definitions, whereas saved `Trial.values` retain exact original
measurements. Scripts/objectives/package releases are mutable named definitions, so
freeze package bytes and engine revision with each evaluation. Group `f64` summaries
are approximate diagnostics, not authoritative rankings; current conversion maps
values beyond `u64` to `f64::MAX`. Preserve exact values. See
[results/comparison](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/experiment.rs#L266),
[measurement](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/lib.rs#L269)
and [metric conversion](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/experiment.rs#L372).

Distinguish three comparisons. Exact objective/Pareto comparison evaluates reachable
points in one engine without a shared-ancestry guard. Trace divergence requires a
common historical Point, not merely equal roots. Source-build comparison uses
isolated stores, matched definition paths/opening holdings/history/limits/seeds and
reports the first exchange/state difference. Default cross-version evaluation should
use frozen isolated stores. Generic merge preserves destination names on conflicts;
package load of another version replaces shipped definitions, and same-version load
is a no-op even if bytes differ. Do not merge heterogeneous releases and silently
interpret old results with whichever script won. See
[divergence](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/divergence.rs#L87),
[source comparison](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/source/compare.rs#L42)
and [package replacement](https://github.com/BiomaAI/axionomy/blob/3c63b67fd97f8e2a6464cec37121be2cde3d11e6/crates/axionomy-engine/src/package.rs#L630).

## Evaluation products and user experience

A versioned suite binds scenes/variations, seed sets and initial states, stopping
and termination rules, controller contract, metric units/quantization, Rhai scoring
objectives/engine hash, and runtime/backend where fixed. Baselines and candidates
name exact checkpoint Artifacts. Record the mapping between physics and Rhai RNG
seeds; paired seeds do not promise bitwise GPU determinism.

Start serially with bounded GPU work under existing Tasks, without a new DAG
scheduler. Preserve each trial's event trace, physical metrics, exact objectives and
selected video. Summaries include uncertainty, failure denominator and explicit
canceled/truncated counts. A smoke-test batch does not establish learning convergence.
Rescoring an old accepted trace creates a new evaluation product naming new scoring
source; it is distinct from rerunning physics. Qualification/compatibility evidence
names the exact tuple and suite, not an editable global `qualified` flag. Discovery,
source validation, runtime execution and qualification in a context are distinct.

The proposed simulation App has Library, Runs and Evaluations views. Library brings
robots/scenes/controllers/missions and native environments together; Runs show
admission/provenance/outcomes; Evaluations compare frozen evidence. Reuse Repo
files/history and Computer editing links, USD gallery/viewer, Artifact library and
Hub UI components. No UI has been implemented. Agent skills and typed MCP
list/get/validate/run/evaluate/compare routes would expose the same contracts; these
are proposed capabilities, not existing tool names or shell-CLI replacements.
Optional n8n campaign orchestration can follow outside the physics loop, using its
existing lifecycle rather than adding another runtime.

An App reads only its own server. The simulation backend aggregates through
caller-bound typed server calls, then the view renders its admitted response.
Navigate other admitted Apps through `ui/open-link`; do not fetch other servers
directly from the browser or frame Axionomy Studio. Native Axionomy view/trace
inspection can be reused behind this boundary. Browser OPFS scratch is not the
authority for a published run. See the
[Apps contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/apps/DESIGN.md).

## First slice and evidence boundary

Inventory the current Go2 Flat/Rough IDs, one courtyard USD scene, a qualified
controller, the visit-stations Rhai package and one evaluation suite. Validate source
and fixture tests, then run one finite physical mission with resolved inputs, paired
store/physics export and retained report. Repeat a fixed-seed batch comparing
station orders A→B and B→A. Show run/evaluation provenance and current permission
checks, invalid-revision diagnostics, interruptions/failures, Task expiry and archive
behavior. Broaden robots, scripting, viewing and search after this slice works.

The coordinator (GPT-6 Astra) inspected current Veoveo owners; the coder (GPT-6.1
Sol) audited native Axionomy source. Builder GPT-6 Luna verified repository identities
in 0.85 s, log `/tmp/repo-identity-snapshot-20261121.log`. Inspected snapshots:

| Repository | Revision |
|---|---|
| docs / Hub / SDK / core | `8fcde32871ef` / `085c5ab90ef3` / `82e0de16b600` / `9be8fac67816` |
| Repo / USD / Artifact | `c41520a67873` / `ccffe9af115f` / `3f264d0aad2c` |
| Media / n8n / Hub UI | `05d44fff7dc8` / `ce6b7cf28b2f` / `04e6d21c475e` |
| Axionomy | `3c63b67fd97f8e2a6464cec37121be2cde3d11e6` |

Trees were clean except the expected pending documentation. No simulation, training,
runtime tests or deployment qualification ran. Existing hardware inventory proves
only infrastructure visibility. Pending decisions include exact typed report and
resource contracts, shared faceted-query admission, retention, source discovery
scope, suite metrics and external physics-adapter behavior. These belong in the
owning designs before implementation, once the direction is accepted.
