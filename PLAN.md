# Plan

Remove completed work from this plan. Keep design in the repositories mapped by
[Architecture](ARCHITECTURE.md) and test criteria and outcomes in the [qualification
checklist](QUALIFICATION_CHECKLIST.md).

[Immediate work](#immediate-work) · [Pending qualification](#pending-qualification) ·
[Decisions and proposals](#decisions-and-proposals) · [Planned work](#planned-work) · [Deferred work](#deferred-work)

## Immediate work

**Active goal — Read-only Rhai exploration.**

Open a pinned script from Repo, navigate highlighted functions and literal imports,
compare revisions, and follow authored ontology references and related runs.
Use the selected MCP's Rhai context and explicit compile-only diagnostics.
Verify isolation, current access, partial discovery and withdrawal in the browser.
Keep controls for starting simulations on their existing surface.

**MCP-native composition.**

Qualify multiple skills directories, OKF roots, knowledge collections and Rhai
scenario directories on one provider. Exercise branch selection, unrelated
pushes, partial discovery, withdrawal and independent reader revocation on
the installation with
[K10](QUALIFICATION_CHECKLIST.md#k-skills-and-groups).
See [MCP composition](ARCHITECTURE.md#mcp-composition).

**Continue the [ontology plan](#32-ontology-and-evidence-driven-learning).**
Give each capability one typed contract and each rule one owner. Start with a recording and
the run that generated it. Prove that the relationship follows current access to the run,
recording and report.
Move from that evidence to executable definitions, composable worlds and the shared Rhai runtime.
Demonstrate that one client can use different script hosts and one Sim binary can run different
missions. Show which duplicate definitions and special cases disappear.

Make a clean cutover as each breaking contract lands. Rebuild from source and trusted
installation and identity configuration. Reset affected development state and restart affected
services when needed. Old runs, recordings and test data are disposable. Omit migrations,
compatibility paths and backups for superseded application data. Recreate the qualification
worlds from source and verify replay and provenance for runs made under the new contracts.

Completion requires the [ontology and world checks](QUALIFICATION_CHECKLIST.md#l-knowledge)
and paired experiment G11. Keep source tests, deployment checks and model acceptance separate.

### Repository access and Factory recovery

- Measure group-membership removal against the 240-second bound
  ([C7](QUALIFICATION_CHECKLIST.md#c-repositories)).
- Reconcile Factory pusher grants with push, admission, start and removal times to distinguish
  revocation after startup from admission without a grant.
- Resolve the fresh-runtime recovery failure so every expected instance serves its intended revision
  after a node reboot without manual intervention
  ([D11](QUALIFICATION_CHECKLIST.md#d-factory-serving-stage-1)).
- Bring instances using an outdated start command onto the current command at their next publish.
- Require derived Artifacts to inherit the appropriate source labels.
- Authenticate the local registry and qualify admission
  ([H9](QUALIFICATION_CHECKLIST.md#h-security-controls)).

### 31. Shared routing and the Logs and Audit Apps

On the reference installation, verify that an ordinary member can read only permitted instance logs.
Withdraw Audit access while the page is open and verify that reads stop. Separately, let an authorized
reader's view expire and verify renewal
([I21–I23](QUALIFICATION_CHECKLIST.md#i-apps-and-server-surfaces)).

### 32. Ontology and evidence-driven learning

Veoveo is designed to help agents accumulate knowledge, reason about it, conduct experiments, and improve their understanding through evidence.

Make each component simpler while making the platform more expressive. Measure duplicated
definitions, host bindings and domain-specific branches before and after each change. Keep the
[architecture and worked example](ONTOLOGY.md) together and write each owning design before
changing its code. Record outcomes in the [qualification checklist](QUALIFICATION_CHECKLIST.md#l-knowledge).

Use one question across services. At the point where a fork inherits a delivery, which run
earned it? Follow the recording to its generating run, event, receipt and actual producer. Compare the
counts before and after a change of route, then contribute a finding and let another reader
challenge it.

#### Discovery and current access

- Exercise the [typed MCP contracts](ONTOLOGY.md#mcp-capability-contracts) through a direct
  provider, the aggregate and a linked runner. Change profile, resource and tool grants
  separately. Try the cached references before rediscovery. Keep search independently usable
  when a server offers no semantic description.
- Keep the [live catalog](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#live-catalog)
  open while a slow provider is replaced, a healthy one withdraws and access changes.
  Confirm that the first usable list stays interactive and a late response cannot restore an
  invalid selection, schema or graph.
- With two authorized readers, share the generating run, recording and report independently.
  Change each grant after a successful read. Check the direction and membership of
  [RDF statements](ONTOLOGY.md#first-ontology-contract) and the recording constraint against
  the native owners. Follow the same change through search, typed traversal, delegated reads,
  cached actions and [RO-Crate export](ONTOLOGY.md#portable-run-evidence). Restore each grant.
  Separately interrupt a source check and verify that the reader signals incomplete evidence
  while keeping independently verified facts available.

#### Worlds, definitions and review

- Compare the [scope bindings](ONTOLOGY.md#composable-worlds) and the
  [Rhai profile](ONTOLOGY.md#platform-rhai) with what each host admits. Withdraw one imported
  definition while another world stays open. Only the dependent world should lose access.
  Verify playback and pointer interaction in both rendered viewers at the selected points.
- Use the [review App](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md)
  to compare competing predictions and inspect a finding and its feedback. Have separate
  reviewers direct agents to publish a scoped correction and attempt a stale edit. Verify the earlier revision
  through Lore and resolve the shared label across domains before and after withdrawal.
- From a readable n8n execution, follow the link to the exact workflow and its native authority.
  Distinguish equally named workflows on separate runners. Do not infer that a workflow never
  ran from an empty list of executions visible to one caller.

#### Paired experiment

Before repeating [paired acceptance](QUALIFICATION_CHECKLIST.md#g-model-driven-acceptance-last),
verify that each client can see its registered MCP connection and permitted tool inventory
when it needs them. Preserve the advertised connection and URI together on each read.
Prove the route works without a model and that the other connection stays refused.

Run a fresh matched pair only after the client path is qualified. Keep the
[independently checked metric results](QUALIFICATION_CHECKLIST.md#l-knowledge)
outside both sessions. Compare correctness, evidence citations, tool calls, cost, tokens
and elapsed time with and without ontology access. Reopen each contributed draft and check
whether its sources support the conclusion.

### 13. MCP Apps, server surfaces and n8n

Open a direct App link while signed out and verify that sign-in returns to that App (I1). Connect a
service through browser consent and verify that OpenShell keeps its refresh credentials (I10). See [Apps
checks](QUALIFICATION_CHECKLIST.md#i-apps-and-server-surfaces).

#### Caller-scoped skill discovery

Complete [K9](QUALIFICATION_CHECKLIST.md#k-skills-and-groups) on the reference installation. Revoke
access to one guide while a second guide stays readable in the same session, then restore the original
grant.

## Pending qualification

### 33. Explore actors and work in Console

Complete the [Console checks](QUALIFICATION_CHECKLIST.md#i-apps-and-server-surfaces)
with a service principal, a second signed-in reader, a revoked grant,
linked parent and child Tasks and an observed subagent. Reconcile the
individual usage entries against the ledger by participant and service. Keep the
[boundaries between authority and participation](ARCHITECTURE.md#actors-and-work)
visible when reporting which relationships could be verified.

### 5. Daily use

Observe credential refresh for 24 hours across Computers, services and Factory instances. Check that
open connections survive each refresh (B22 in the [Computer
checklist](QUALIFICATION_CHECKLIST.md#b-computer)).

### Installation and operations

- Qualify a clean installation from the template
  ([F6](QUALIFICATION_CHECKLIST.md#f-installation-and-operations)). Resolve step dependencies for image
  pins, workspace namespaces, Lore's issuer discovery and Hub's claim check before the next fresh
  installation.
- Qualify the first installation using in-cluster
  [Keycloak](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/identity/README.md#keycloak-in-the-cluster)
  including realm import, Hub and gateway authentication, operator sign-in, Computer and Factory push
  (A1–A3, F6).

### 18. USD viewer and tools

- Qualify chameleon `Camo` camouflage, animation scrubbing above 10 frames per second and browser memory
  use.
- Complete deployed Lore read isolation, content-domain cookie isolation and expiring share-preview
  checks, plus preview coverage in other browsers.
- Requalify M26–M30 on the current cryptography profile. See the [USD
  checklist](QUALIFICATION_CHECKLIST.md#m-usd-previews-and-the-content-domain).

### 30. One Rust CLI for Hub, Lore and the factory

Use the [CLI
design](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md),
[installed qualification guide](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/tests/installed_qualification/README.md)
and [checks Q4–Q17](QUALIFICATION_CHECKLIST.md#q-veoveo-cli).
The installed user, operator, publication, reader and restricted access scenarios
replace duplicated routine probes. Keep independent release, image digest, build
disk, infrastructure and recovery checks.

- Complete standalone Linux native sign-in and transfers, and standalone CLI
  qualification on Windows (Q4).
- Surface native authorization refusal when a reader attempts to push to an
  existing branch (Q5). New-branch refusal is qualified.
- Exercise fresh human device approval inside a Computer (Q7).
- Exercise scoped recovery and verify the resulting state on an isolated installation (Q11).

## Decisions and proposals

### Repository browsing and active content

Review the branch defaults in [Repo](https://github.com/VeoveoAI/veoveo-mcp-repo/blob/main/crates/veoveo-mcp-repo/src/mcp/mod.rs)
and [USD](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/src/mcp/mod.rs).
Both can browse `main` when a caller omits a branch. The USD scene browser
can do that across every readable repository. Decide how to distinguish a
repository browser from a gallery of active contributions. Preserve explicit,
authorized inspection of files outside the selected composition.

### Security and identity

- §11. Decide on per-action human approval, OpenShell's policy advisor, a model evaluation or
  red-teaming service, and a restricted-egress installation profile.
- Decide whether refresh re-reads identity-provider groups and whether logout also stops running Tasks.
- §18. Decide whether gateway logs may contain the path of a share link.

### 23. Searchable documents

Proposal awaiting approval with three decisions for the owner.

- Should everyone who can read the source be able to search its text, or only the person who ingested
  it?
- Who authorizes and calls paid OCR and transcription?
- How should passages from untimed recordings be cited?

If approved, write the owning Documents design and proceed in order.

- Implement and serve text extraction and retrieval, checking current source grants and labels. Qualify
  source revocation, deletion and page citations, and measure retrieval on a judged corpus.
- Add the approved paid extraction and rendition workflow, with a skill for reading and citing
  documents.
- Complete signed model-driven acceptance of a question about an ingested invoice, with a page citation.

### 26. Website publication

Confirm the visibility of `veoveo-website` and decide when to make it public. Replace the monolith's
website directory with a pointer to it when approved.

## Planned work

### 11. AI security controls (NIST AI RMF)

Use the [security checklist](QUALIFICATION_CHECKLIST.md#h-security-controls) for test criteria.

- Configure and qualify OpenShell supervisor middleware, gateway interceptors, the policy prover and
  sandbox OCSF export (H1–H4).
- Qualify Core and Hub audit sealing and write refusal (H5), block export (H6) and branch-environment
  coverage (H7).
- Define how identity-provider role removal reaches a live session and qualify it (H8).
- Pursue upstream OpenShell argument-matching MCP rules (H10). Measure streamed partial-response
  behavior before extending model-response middleware (H11).
- Complete the crosswalk to NIST AI RMF 1.0, NIST AI 600-1 and NIST SP 800-53 Rev. 5 with checklist
  references.

### 14. Workflow previews and controls

- Add on-request branch preview runners.
- Verify that a schedule outlives the collection interval and that the Assistant asks for approval
  before a tool changes data (J11, J13 in the [n8n
  checklist](QUALIFICATION_CHECKLIST.md#j-n8n-editing-and-shared-workflows)).

### 27. Cryptography exceptions and rotation

Follow the [cryptography profile](ARCHITECTURE.md#cryptography) and [checklist
P](QUALIFICATION_CHECKLIST.md#p-post-quantum-cryptography).

- After the owner schedules a maintenance window, remove the old K3s intermediate and replace the tokens
  invalidated by rotation. Track K3s leaf key selection and Go service TLS exceptions.
- Make both legs of each egress connection visible to operators, including their negotiated groups.
  Qualify detection and classical-peer reachability (P8–P9) and maintain the exception inventory.
- Follow up with GitHub, Cloudflare, Microsoft Entra and other providers identified by detection using
  the [vendor
  questions](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors). Track
  sqlx, S3 transport and Go TLS dependencies with their owning projects.
- Inventory remaining SHA-256 uses and move chosen digests to SHA-384 where protocols allow.
- Move certificate authorities to ML-DSA-87 when all clients support verification.

### 19. Galleries

- Add thumbnails for DWG drawings and loose USD stages stored as Artifacts.
- Restore the gallery's filter, item, scroll and focus on Back from a full `/view/` page.
- Measure the server-to-Hub request path and route it inside the cluster if needed.

### 28. Earth: tiles from several providers

Bring the multi-provider proposal into the [Earth
design](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md) on
main.

- Extend the tile crate for a shared tile budget and host-resolved files and caching.
- Implement provider configuration and conditional requests, and expose repository tilesets, ground
  selection and scene inputs through the server, globe and Rhai.
- Qualify a second provider beside Google and a caller-authorized repository tileset.
- Support cutting away one provider's tiles where another replaces them.

### 29. Simulation with Bevy and Nexus

See the [Sim
design](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md) and
[N.1](QUALIFICATION_CHECKLIST.md#n1-bevy-and-nexus-simulation).

#### Choose where the simulation runs

See [execution
location](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#execution-location)
for Browser and Background choices.

- Complete deployed active-run authorization checks with distinct signed callers, including executor
  claims, observation and control after access removal.
- Measure repeatability across devices and qualify headless native Bevy against tick-matched windowed
  observations.

#### Solver checkpoints

- Qualify continuation from a restored whole-world checkpoint against an uninterrupted run, including
  solver, controller and Rhai state. Verify physical resume independently of prefix reconstruction
  before exposing it.

#### Requests from downstream users

- Nexus. Define force accumulation, command duration, late ticks and missing entities. Add selected-body
  bulk observations and benchmark 5,000 bodies per tick on native GPU and browser WebGPU, recording
  readback size, throughput and latency. Define the batched ray workload before targeting 10,000 rays
  per tick, compare with a CPU reference and qualify swept shapes separately.
- Sim. Exercise simultaneous Rhai and external commands and verify both effective ticks. Measure scaling
  across concurrent runs, bodies and observers before choosing GPU slot limits. Evaluate batched rigid
  worlds for compatible workloads.
- Measure tire contact, clearance and load, and alignment of physical ground with surveyed terrain and
  Earth tiles. Verify curvature, gravity and centimetre-level local precision across region boundaries
  over 400 km.
- Reconcile the primary-window capture with N.1's direct pixel-readback check and qualify any uncovered
  native Bevy rendering path. Extend vehicle coverage when independent authors supply other reference
  models.
- Earth. Benchmark 5,000 entities at 1–10 poses per second, measuring frame time, memory and seek
  latency. Verify stable geographic position through camera rebases, expose picked entity and displayed
  time, and address camera-context discovery.
- Rhai. Exercise qualified names, generated signatures and pinned package imports in a composed engine,
  removing the conflicting host feature. Follow the shared runtime and host contract in
  [§32](#32-ontology-and-evidence-driven-learning) across Sim, Earth and Axionomy.
- Axionomy. Qualify ordered events at the same tick. Preserve named-event random draws across externally
  run trials and compare endpoints. Define native experiment arms for those trials.

### 21. Simulation: missions, matches and review

Extend [§29](#29-simulation-with-bevy-and-nexus) to composed scenes and team matches. Author mission
types, rules, measurements and actions in the composed worlds of
[§32](#32-ontology-and-evidence-driven-learning), starting with delivery and station inspection.

- Qualify the shared reviewer with signed participants, scene, mission-event selection and playback,
  followed by model-driven acceptance.
- Reproduce admission and stage-preview Lore read failures, missing Sim discovery in signed OpenCode and
  incomplete mixed-project participant reads on supported inputs.
- Verify signed mission launch, monitoring, cancellation and reopening of terminal runs. Interrupt
  hosted physics and qualify partial playback and measured stop time.
- Authorize and freeze the selected stage's contributing mounts, including a private team layer whose
  owner completes a physical run. Qualify exact selected model and mission reads on training admission.
- Add visible tag cues, Pillars occlusion, game-only recovery feedback and an inline MCP App result in
  an external host.

Complete contract work before game development or new training.

## Deferred work

### 7. Hub contract proofs

Resume when Charon/Aeneas can translate the Hub's Rust code. The [proof coverage
map](https://github.com/VeoveoAI/veoveo-hub/blob/main/proofs/README.md) owns the assumptions and
obligations.

Requalify retained proofs on current source, then extend and compose proofs according to that map.

### Simulation, Earth and USD

- Plan dedicated Sim query projections, persistent project runners and an arena editor (§29).
- Add Earth model animation and qualify shadows.
- King of the Hill (§21). Two Ackermann cars and two differential-drive robots per team share a world for 45 simulated
  seconds using the RC model and controller. Only a team alone on the hill earns control time, measured from chassis
  positions. Highest total wins, with draws for ties. Show the hill, team colors, establishing and contested views,
  score and clock. Expose decisions and scoring.
- Import a compatible pretrained locomotion policy for a new chassis with provenance and digest, and
  qualify walking before a match.
- Evaluate Go2W wheel-speed-penalty weights with the 15-second walk and 12 cm paired hold when a mission
  needs Go2W.
- Stress-test high-end USD scenes selected by the owner, including [Moana
  Island](https://disneyanimation.com/resources/moana-island-scene/) (check license and Ptex assets) and
  [ALab](https://dpel.aswf.io/alab/), against browser memory and thumbnail time limits.
- Optimize Nexus Boxes contact coloring in Linux Chrome (O.12).
- Qualify gallery shadows and large-scene culling.

### Installation, Factory and OpenShell

- Add installer component builds and lock updates.
- Add seed Job reconciliation.
- Remove historical Linux Compose launch paths while retaining macOS fixtures.
- Reject control planes with a mismatching signing key thumbprint before publication.
- Move the gateway PKI to cert-manager or retain its CA key for rotation.
- Stop terminal supervisor exit-report retries.
- Fix delete grace-period races.
- Explain supervisor warnings.
- Recover the gateway connection after pod replacement in scripts that call the upstream
  OpenShell CLI outside the installer. See [Q14](QUALIFICATION_CHECKLIST.md#q-veoveo-cli).
- Add Factory instance service dependencies.
- Add GPU placement and mounts, and decide whether repositories own sandbox sizing.
- Narrow build egress to the branch toolchain.
- Replace sandboxes through generation-based routing without a gap.
- Allow sleep and wake only when every unfinished Task is waiting on a provider webhook.
- Enforce per-person caps.
- Provide Console instance cleanup.
- Aggregate browser activity across Hub replicas.
- Support server dial-in.
- Preserve strict-binding refusal status through OpenShell HTTP/2.
- Fix scoped npm path fetch failures in Computers.

### SDK, Lore and platform services

- Require continued registration of the stored call chain, index a write made by a child Task and refuse
  chains exceeding eight servers before creating a Task.
- Shorten repository-token reuse and removal latency.
- Evaluate Lore QUIC storage transport only for measured benefits.
- Preserve permission-denial responses for repositories, pushes and links.
- Allow clones to continue past unreadable links without falsely reporting partial trees as
  synchronized.
- Replace `serde_yaml` 0.9.
- Reduce rmcp debug request stack usage.
- Retry SDK CLI Task polling after transport errors.
- Extend repository build caches.
- Add long-text knowledge chunking and fused cross-server retrieval when a non-agent client needs it.
- Version Time knowledge by key and version.
- Qualify deployed multimodal Embedding at service bounds, Artifact authorization, composed calls and
  restart recovery.

### n8n

- Restrict node and credential types, workflow-run permission and MCP-registry nodes.
- Isolate the loopback listener from workflow nodes.
- Name the source server in skill approval.
- Investigate missing n8n tools and editor reconnect failure.
- Use the release channel.
- Fix the Veoveo Result node icon.
