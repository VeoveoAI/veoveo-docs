# Veoveo ontology and experiments

Veoveo is designed to help agents **accumulate knowledge, reason about it, conduct experiments, and improve their understanding through evidence.**

This plan develops [§32](PLAN.md#32-ontology-and-evidence-driven-learning).
The [architecture](ARCHITECTURE.md) maps each contract to its owner.
The [qualification checklist](QUALIFICATION_CHECKLIST.md#l-knowledge) distinguishes component
tests, live access checks and acceptance by independent clients.

The test of the architecture is whether adding an authored world makes the platform more expressive
while simplifying its components. Compare duplicated definitions, runtime and host bindings, and
domain-specific branches before and after the change. Show which ones were removed. A shared
contract should let the same client use multiple hosts and let the same Sim binary execute
different missions. Shared code belongs at the lowest layer that owns the behavior. Native
services continue to own their own data, operations and decisions.

## Start with a question

**How many deliveries did the fork complete?** Suppose a rover delivered before the fork. The child
inherits that receipt and a second rover delivers after the fork. The child's history contains two
deliveries. The child completed one new delivery. A rerun from tick zero has its own history, even
when it reproduces both deliveries at exactly the same ticks.

An agent should be able to explain both answers, name the definition it used and show the receipts.
It should then be able to ask whether a different route would improve the second delivery, try it
from the same physical boundary and leave a finding another agent can check.

The [knowledge extension](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#knowledge)
already finds records by meaning and words. An ontology gives different agents a shared way to
interpret them. It names the things in a domain, defines their relationships and identifies which
operation can answer a question about them. Simulation gives an agent a way to test an explanation.

## MCP capability contracts

Specify the shared capabilities before implementing more servers. Use
[MCP extension negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
for capability settings on `server/discover`, namespaced route metadata and references to standard
tools and resources. An ordinary MCP client can still discover and invoke an ordinary tool when it
does not understand optional extension metadata. An operation that requires a particular world or
host profile must refuse when the provider lacks that capability or its required revision, or when
the caller cannot use it. A client advertising support conveys no authority.

| Contract | Obligation |
|---|---|
| `ai.veoveo/knowledge` | **Which records might answer my question?** Discover a collection, search it by words, meaning and type, then open a result through its owner. A search score measures relevance. |
| `ai.veoveo/rhai` | **What can this script do here?** Read the host's profile, inputs, phases, effects, imports and limits. Follow its validator. The host checks the actual request again at admission. |
| `ai.veoveo/ontology` | **What does this record mean and what supports it?** Follow a description, resolve a definition, check directed relationships and find eligible native tools. Use the exact definition and evidence for a computation. |

Use the SDK's [knowledge](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#knowledge),
[Rhai](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#rhai)
and [ontology](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#ontology)
contracts as examples of how to declare a capability once and exercise it through ordinary MCP
requests. The [qualification checklist](QUALIFICATION_CHECKLIST.md#l-knowledge) tracks adoption.

- Define the wire types in SDK contract features and generate the corresponding input, output,
  resource and metadata schemas. Use typed route registration and derive
  `capabilities.extensions` from the provider's registered capabilities. Refuse inconsistent
  declarations during setup, including dangling context or validator references and mismatched
  host profiles. Specify supported feature and revision handling explicitly.
- Define the Hub's aggregate discovery projection separately. Advertise only capabilities the aggregate
  endpoint supports and use per-route markers to describe their caller-scoped availability.
  Project context URIs, validators, tool
  names and action references through the selected branch and linked runner with the same SDK
  conventions used for native routes. A client follows the advertised reference without guessing a
  server slug or an endpoint path.
- Reuse standard MCP listing, reads, calls, paging, schemas, errors and authorization. Filter
  route metadata and references by the current caller's discovery and read access. Recheck grants
  when the client reads or invokes the target, including after revocation and through delegated
  calls. Return documented invalid-argument or unsupported-capability errors and structured
  validation diagnostics for malformed inputs. Keep admission errors with the native owner.
- Specify any repeated world behavior exposed through MCP using the same approach. A provider may
  publish definitions, resolve or validate a composition, describe native bindings, execute an
  admitted world, or describe evidence. These are distinct obligations. For example, a vocabulary
  provider does not need an execution route, and a display provider does not own economic effects.
  Start with world support as a profile of the ontology and Rhai contracts. Introduce a separate
  extension only if a capability needs an independently discoverable contract.
- Test providers and the Hub with a client independent of their implementation. Cover the
  required roles, absent extensions, wrong revisions, invalid declarations, unresolved links,
  malformed and denied requests, and grant changes. An ordinary MCP tool listing must remain
  usable. Shared layers stay domain-free and use the existing transport and hosting machinery.

### First ontology contract

Let a provider expose a semantic description even if it offers no search. Let a search provider
link to its records even if it has no ontology. A client should be able to ask both questions
about the same resource without duplicating the record.

1. **Find the record.** A search hit, native tool or direct link identifies the owner's resource
   URI. Use that URI as the subject when describing the record. A change of search rank has no
   effect on its identity.
2. **Find its meaning.** Discover the [revision 1 description role](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#ontology).
   Follow the record template's explicit bindings to a visible description template. Read
   that resource with `resources/read` and compare its JSON-LD subject with the record URI.
3. **Check a statement.** Interpret the types, relationship direction, participants and supporting
   source using the [exchange formats](#representations-and-exchange) and native identifiers.
   An inaccessible participant cannot be inferred from a count or a broken link.

The SDK also defines roles for [scoped concepts and relationship pages](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#concept-resolution-and-relationship-traversal)
and [eligible actions](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#native-actions).
Discover the roles that the selected provider offers. A definition provider resolves a term within a scope and revision.
A record owner can link an action to a listed native tool. Follow that tool's schema and admission
policy. A mapping grants no authority to execute an operation.

Give people the same discovery path in the [live catalog](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#live-catalog).
From Home, open **Catalog**. The catalog follows the signed-in person's current profile.
Use a ready result while another provider is still answering. Check the list status before
concluding that a missing match is absent. A provider may appear, withdraw or change its
declarations without a page reload.

- **Capabilities** starts with the providers you can reach. Compare how many tools,
  resources, resource templates, prompts and skills each one offers. Choose a kind
  or provider to see its entries. Counts can grow while other lists are pending.
- **Contracts** starts with the profile's extensions and the operations that implement
  them. Follow a provider to an operation's schema. Ordinary tool schemas remain
  available too. Both views use the same current MCP descriptor for a tool. The Hub's `ai.veoveo/knowledge` capability tells
  a client that it understands search. A template's collection marker identifies the
  specific records the provider can search. Follow a metric's definition and evidence
  tools or check a Rhai context and validator. Reading these declarations never executes
  the tool.
- **Ontology** draws the classes and directed relationships declared by the providers.
  Focus on a class to inspect its neighbors and the templates that contributed them.
  A class diagram shows what a provider can describe. To see facts about a specific
  record, follow a link to that record or use **View ontology** in Simulation Runs. Read the direction of each relationship and follow a
  related record to check it independently. From a retained Nexus report, **Evidence graph**
  shows the run, its verified products and measured events. Follow an event to its origin.
  Read the evidence resource itself for the input revisions. **Report ontology** and **Recording ontology** open the respective
  Artifact descriptions. A reference alone cannot establish that the person
  may read its target.

The Servers view in Actors answers which deployments participated in recorded work. An
earlier participant may be offline now. A newly listed provider may have no recorded work.
When an authorized definition provider offers a review App, follow its listed link in
the catalog. The [Ontology App](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md#ontology-app)
opens at **Sources**. Choose a published source to see its current definitions.
Choose **Review this revision** to see readable drafts there. To find work
outside current discovery, select a readable repository, a specific push and
a bundle. An OKF index can supply the bundle's title. Browse folders when
there is no index. Only an exact read establishes what the bundle contains.
Browse the hierarchy or follow a neighbor
on the relationship map. A definition can both mention another definition and cite
it as a source. The map groups the neighbor once in that direction and keeps each
statement distinct. A direct link rechecks the exact revision and its sources.
An agent can prepare a cited change through MCP. A native Lore push records the
revision. The selected MCP determines which definitions enter current discovery.

To interpret a [retained world](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md#inspecting-a-retained-world),
follow a verified execution or observation citation in the review App. Read the declaring scope and
the import path for a class. Follow an instance to the entity it specializes and to
the relationships in which it participates. An MCP client can use the returned
domain and exact revision with `resolve_concept`. Names shared by more than one
scope require a choice. Opening this view neither publishes the class nor
establishes a physical effect.

A domain enters current discovery through the [platform's selected MCP composition](ARCHITECTURE.md#mcp-composition).
An active provider can declare several OKF roots through typed SDK routes.
Each resource in the reader's MCP catalog identifies one scope. Hub supplies the
native repository and applied revision. Open the exact owner URI returned for
that scope. No fixed root or separate publisher deployment is required.
Changing a branch tip alone does not change the selected definition. Compare a draft or
inspect a retained definition by its exact authorized revision. Reviewing that source
cannot make it current. Withdrawal removes the domain from current discovery and search.
A citation confers no access.

For example, two domains can both define **Delivery**. A warehouse counts an accepted
vehicle event. An editorial desk counts a complete submission once it has acknowledged
the packet. A label search can offer both. Choose the domain and scope before using a
definition. Keep the term when correcting the counting rule, and cite the exact revision
used in an earlier finding. A reviewer who starts from an obsolete revision must reopen
the current one before preparing a change to it.

Use a recording and its originating run to exercise this chain. [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#ontology)
describes a recording independently. [Sim](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#run-descriptions)
can establish which run generated it. With access to the run, report and recording, a reader can
start at the run and follow the link back to the recording and the report that cites it. Withdraw
the report or recording grant and repeat the read. Only the run should remain. Withdraw access
to the run and its description must fail, even if the recording remains independently readable.

## Three kinds of knowledge

| Kind | Example | What establishes it |
|---|---|---|
| Modeled | A new delivery belongs to the run that produced the accepted delivery event. | The published definition for this domain, its scope and revision, and the computation it specifies. |
| Observed | The child inherited one delivery and produced one. | The selected history, accepted measurements and native receipts checked by Sim. |
| Learned | With this payload, the detour may reduce the risk of missing the deadline. | A hypothesis linked to the trials, conditions, author, supporting and contrary observations, and limits of the inference. |

A definition settles how to count. The record of a particular run settles what happened. A finding
can motivate a new experiment or a revision to a rule. Keep all three distinguishable in search,
citations and exports. A popular hypothesis cannot change a receipt. A new rule can change how an old
run is interpreted, so retain the rule used for each answer.

```mermaid
flowchart LR
    D[Published definition] --> Q[Question and prediction]
    H[Hypothesis] --> Q
    Q --> X[Controlled experiment]
    X --> O[Measurements and receipts]
    O --> F[Finding with citations]
    F --> H
    F --> R[Domain review]
    R -->|Revise a rule| D
    R -->|Request a test| Q
```

## Use OKF and Apache Ossie in the first domain

Start with the upstream formats in Lore. Use **Open Knowledge Format for the explanation** and
**Apache Ossie for the formal model**. Give each fact one authoring home. Generate the representations
that clients need from those sources and the domain records. Qualify each supported part independently
so work on a query engine or an export format cannot hold up the first useful definitions.

Open the [delivery bundle](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/index.md)
to follow a definition from its sources to the model. The
[worked example](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/README.md#conceptual-example)
shows why a grandchild fork can contain three deliveries while contributing just one. Its rows
are illustrative. To compute those counts for a real run, follow the [native field mapping](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/README.md#reading-a-history)
and require complete evidence for the selected point.

### Write the definition in OKF

Use [OKF 0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md)
for a Lore bundle with one Markdown file per concept. Begin with delivery, fork, rerun and the
two delivery metrics. Use the bundle index for discovery. Include ordinary links between concepts,
source references for claims, review state, verification events, freshness and replacements.
Open the [new deliveries definition](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/metrics/new-deliveries.md)
alongside [total deliveries](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/metrics/total-deliveries.md).
The first definition cites the delivery concept, the fork concept and the semantic model.
Its Computation section links to a [separate executable definition](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/computations/new-deliveries.md).
This excerpt shows how the measure cites a source inside the bundle. The leading slash
selects the bundle root. The computation link is relative to the metric file.

```markdown
---
type: Metric
title: New deliveries
description: Distinct accepted deliveries originating in the selected run.
status: draft
sources:
  - id: measure
    resource: /semantic-model.yaml
    title: Delivery history measures
---

# Computation

[New deliveries computation](../computations/new-deliveries.md)
```

Reviewing a definition and checking a measurement are independent steps. A draft metric can
yield a reproducible value while its suitability for the question remains open for review.

OKF identifies a concept by its path within the bundle. Resolve it against the selected Lore
repository and revision. Give shared terms stable vocabulary IRIs so that a file move does not
silently change the meaning of an old result. Treat a link as a reference. Get its precise
relationship from the formal model. Preserve unfamiliar extension fields on edit.

Use [OKF §10, Attested computations](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md#10-attested-computations)
for the first executable metric. Give the computation its own concept. Specify the runtime,
typed inputs, fixed computation, executor and evidence it must return. Have a deterministic
checker independently bind the inputs and verify the displayed result against the native record.
The agent supplies parameter values. The domain selects the trusted implementation. Reading a
bundle grants no permission to execute code it references.

Review of a definition, an Axionomy receipt for a delivery and verification of a computed count
answer three different questions. A receipt for one event cannot attest to the completeness of
an aggregate. A result with missing evidence must say what could be verified.

For the first two counts, link each Metric to its own Attested Computation concept. Give the
computation a reference to the Ossie model and measure, typed report and optional point inputs,
and a unit of deliveries. Keep the counting expression in one place. Resolve the concept, model,
ontology and mapping together at one immutable Lore revision as the caller. A linked file also
needs its contributing repository, revision, path and content digest. Reject a missing dependency,
unknown runtime, unsupported expression or changed mapping before returning a count.

Sim verifies which events belong to the selected history. The approved executor binds the model
to those events and records the operation it ran, the resolved point, source identities,
evidence digests, unit and value. A separate consumer reopens the same definition and authorized
history, checks that binding and recomputes the set of event identities. Only a matching result
can be displayed as attested. A fresh check establishes reproducibility. A claim about a past
invocation also needs a retained record of that invocation.

### Model the relationship in Ossie

Use the [Apache Ossie ontology draft](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/ontology.md)
and its [JSON Schema](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/ontology.json)
from the same revision. The [delivery ontology](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/knowledge/ontology.yaml)
uses `concepts`, roles and verbalizations. This excerpt distinguishes the origin of an event
from the histories that contain it. Descriptions are omitted here.

```yaml
version: 0.3.0.dev0
name: DeliveryHistory
prefixes:
  vv: https://veoveo.ai/vocab/
concepts:
  - name: SimulationRun
    type: EntityType
    iri: vv:SimulationRun
    identify_by: [runId]
    relationships:
      - name: runId
        roles: [{concept: String}]
        multiplicity: OneToOne
        verbalizes: ["{SimulationRun} has run identifier {String}"]
  - name: Delivery
    type: EntityType
    iri: vv:Delivery
    identify_by: [eventId]
    relationships:
      - name: eventId
        roles: [{concept: String}]
        multiplicity: OneToOne
        verbalizes: ["{Delivery} has event identifier {String}"]
      - name: originatedIn
        iri: vv:originatedIn
        roles: [{concept: SimulationRun}]
        multiplicity: ManyToOne
        verbalizes: ["{Delivery} originated in {SimulationRun}"]
      - name: appearsIn
        iri: vv:appearsIn
        roles: [{concept: SimulationRun}]
        verbalizes: ["{Delivery} appears in the history of {SimulationRun}"]
```

Use fully scoped native identifiers for runs and events. The `originatedIn` relationship permits
at most one origin per delivery. The native check must establish that an origin exists. One
delivery may appear in several histories. Verify this distinction with a parent, a child, a
second-generation fork and an independent rerun.

Keep an [Ossie semantic model](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/core-spec/spec.md)
for the tabular view of permitted deliveries. Describe what each row represents, identifiers, fields,
units, joins and measures. Use a [separate mapping document](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/mapping.json)
to bind those fields to the ontology, following the [upstream example](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/examples/flights.mapping.yaml).
In the [link mapping](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/ontology.md#link-mappings),
identify the delivery by `eventId` at the root. Put `originatedIn` and `appearsIn` one level down,
each identifying a run by `runId`. Both relationships have two participants, so they belong at
depth two. A flat mapping can pass the JSON Schema while giving the wrong meaning. Check the
number of participants against the depth of every named relationship.

Distinguish one row per event from one row per event in a history. Joining the two must preserve
distinct event counts. The owning server supplies the rows through its authorized interface.
An Ossie mapping conveys no access to another server's tables.

Use existing MCP tool and resource schemas for live operations and native histories. Test which
Ossie mappings can describe their outputs faithfully. Keep exact simulation behavior with Sim,
including any operation the portable model cannot express. Record each unsupported construct and
the direction in which information would be lost. A schema check alone cannot catch a reference
to the wrong field or a join that doubles a delivery.

### Decide by use

For each format, accept the part that an independent reader can load, modify and return with its
meaning intact. Check concept identity, source attribution and lifecycle for OKF. Check role
direction, cardinality, units, references and identical answers on the same permitted rows for
Ossie. Pin the draft and its transitive schemas together. Re-run those checks before changing a
pin. If a draft feature changes, isolate that decision to the affected mapping. Keep the authoring
format usable while the mapping evolves.

## One graph, several owners

The graph is the set of descriptions and links the caller can read. Each server describes its own
records. An index can be rebuilt from those records and the selected definitions. Start without a
central graph store, a separate policy engine or a dependency on graph query infrastructure.

| Owner | Responsibility |
|---|---|
| Lore | Version the human and machine-readable source together. Use repository grants and immutable revisions for authorship and review. |
| Ontology MCP server and App | Serve shared definitions from Lore, resolve terms, collect proposals and feedback, and let the responsible domain review changes. Use the [Ontology Factory server](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md) and the publisher's ordinary Lore branches. |
| Hub SDK | Provide reusable MCP capability contracts, typed search, semantic resource descriptions, relationship paging and conformance checks. Keep domain-specific terms in the domain. |
| Hub | Continue caller-bound discovery, route selection and delegation. Select the serving branch and project its routes and capability references. |
| Shared libraries | Provide domain-independent composition, validation and Rhai host binding support for consumers to embed where needed. |
| Sim | Admit the composed world and pinned inputs, orchestrate measured steps and the ordering of effects, establish run ancestry and link accepted observations to native receipts. |
| Native Axionomy | Own economic types, laws, exchanges, state transitions, receipts, forks and experiments. |
| Physical runtime and viewers | Enforce physical capabilities, units and solver behavior in Nexus and Bevy. Use typed display projections for Sim, Earth and USD. |
| Artifact | Own content, metadata, access and product provenance. Distinguish a supplied description from a server-verified derivation. |
| Other domains | Let Time describe events, Media describe generations and outputs, Repo identify exact Lore revisions, and n8n describe workflow executions. Extend to vehicle models, USD stages and geographic anchors. |

An organizational domain can span servers. Robotics and Simulation might both use the same vehicle
definition. Distinguish the vehicle, a revision of its model, its USD representation and its
appearance in one run. Share a term when the meanings agree. Make different interpretations explicit
when teams use the same word differently.

```mermaid
flowchart LR
    S[Scenario revision] -->|defines| M[Mission]
    S -->|selects| V[Vehicle model revision]
    C[Child run] -->|used| S
    C -->|forked at a verified point| P[Parent run]
    D[Delivery] -->|originated in| P
    D -->|appears in| C
    D -->|performed by| R[Vehicle in the run]
    D -->|verified by| E[Native receipt]
    E -->|records a change to| A[Account]
    T[Report artifact] -->|was generated by| C
    B[Pose recording artifact] -->|was generated by| C
```

The ontology describes classes, properties, relationship roles, multiplicities and constraints.
The graph above illustrates *instances*. Preserve the exact parent point and fork tick. Distinguish
product derivation from physical continuation, replay from rerun, and Task status from mission
outcome. Sim already [checks these histories](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#rerun-fork-and-act).
The ontology must preserve the same distinctions.

## Composable worlds

A world is an authored composition of concept definitions, entities, rules, initial state, native
bindings and capabilities for execution. A world can reference definitions shared across several
domains and supply meanings and rules specific to one mission. Retain the interpretation admitted
for each run and bind historical evidence to it.

| Scope | Example |
|---|---|
| Platform | Common identity, units, provenance and host capability contracts. |
| Domain | Robotics entities, measured pose and speed, economic accounts and exchanges. |
| Project | Fleet model revisions, site geometry and vocabulary the project maintains. |
| World | Warehouse delivery law and route policy, or station inspection criteria and effects. |
| Experiment | A pinned world, initial point, parameters, strategy arms, seeds and measures. |
| Run | The admitted dependency closure, selected entities, execution facts and native history. |

Each scope explicitly imports its dependencies by qualified identity and immutable Lore revision
and content digest where applicable. Resolve names in the declaring scope and its admitted imports.
Require explicit qualification for ambiguous references and reject duplicate incompatible
definitions, unresolved imports, import cycles and unsupported capabilities before execution.
Distinguish a type's vocabulary IRI from an entity's identity, a model's revision and an
instance in a run. Two worlds can use the same local name for different types or entities.
Do not merge their facts based on a label.

For example, a warehouse experiment may compare standard cargo with a locally defined heavier
cargo class while keeping the vehicle, route, starting point and delivery criterion fixed. One
run may declare a more specific concept `GoldenCargo` for its own cargo class before admission.
Each physical cargo instance has its own identity and measured state. The class carries the
shared local definition. Its local name disappears from ordinary discovery when the scope ends,
yet an authorized reader of the retained run can resolve that exact definition within its scope.
Freeze definitions and bindings at admission. Changes after execution starts require a new admitted
revision and execution, keeping replay straightforward.

World and experiment scopes can be temporary. Discard active composition and execution state
after use. For a retained run, keep authorized references to the complete dependency closure,
its resolved meanings and the digests of compiled inputs and outputs. Preserve sufficient pinned
source and derived input evidence under the native source and Artifact grants for a later
authorized interpretation. Recheck those grants on reads and exports. A fork retains the
ancestor's interpretation for the inherited prefix. A change to definitions, native laws,
bindings or module revisions creates a new interpretation and must be admitted and identified
explicitly before a new execution. Never reinterpret inherited effects as if the new rule
generated them. Promote a useful local definition into a shared scope by deliberate review and
publication through Lore. A run or agent cannot implicitly promote its own definitions or claims.

### Compile native bindings

Give each semantic declaration one authoring home. Resolve the composed model and compile checked
projections at the native owners. Reuse the existing native interfaces and their validation.
An Ossie conceptual model and mapping can describe the types, roles and records. Specify behavior
in the authored executable rules and native bindings, and document the limits of cross-format export.

| Projection | What the native owner checks and uses |
|---|---|
| Axionomy | Scoped accounts, assets, roles, rate patterns, laws and initial state. Native authoring APIs install these and native exchanges apply the laws. Preserve exact quantities and receipt identities. |
| Sim | Event criteria bind to typed measurements with declared units and phase. Action effects bind to admitted physical commands and native exchanges, with an explicit ordering and admission policy. |
| Physical execution and display | Model descriptors, geometry, capabilities, frames, units, entity and link identities. Physical solvers produce measurements. Viewers represent those observations and can depict domain concepts without executing their laws. |

The host checks every projected reference against the selected world and capabilities. Validate
types, units, phase, cardinality, referenced laws, allowed effects and initial state. Fail on
ambiguity or an invalid binding before it can enter the solver or ledger. Do not infer a physical
effect from a semantic relationship. The world defines the domain meaning of a measurement,
and physical execution determines the measurement itself. Sim decides when to admit commands and
commit accepted receipts, while Axionomy applies the economic law. The host and SDK automatically
record the known Task, actor, source pins, admitted bindings, measured events, native receipts
and retained Artifact references from their authoritative owners. Each disclosed fact follows
the caller's grants. Authors supply mappings, rules and hypotheses, and agents contribute findings
with citations. The recorded execution facts establish what ran and what effects occurred.

### One physical host, two worlds

A rover comes to rest near its destination. Whether that observation counts as a delivery
or an inspection depends on the admitted world. Compare the two authored examples.

| Question | [Warehouse](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/delivery-with-moves.rhai) | [Station](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-station-inspection/inspection.rhai) |
|---|---|---|
| What does the authored predicate require? | At most 0.7 m from the destination, speed at most 0.18 m/s and at least 12 settled ticks. | At most 0.5 m away, speed at most 0.15 m/s and at least 12 settled ticks. |
| Which event can the measurement support? | [Delivery](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/warehouse-world.jsonld) | [Station inspection](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-station-inspection/station-world.jsonld) |
| Which exchange must Axionomy accept? | The [delivery law](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/warehouse-economy/laws/delivery.rhai) consumes one unit of cargo and produces one delivered unit in the rover’s account. | The [inspection law](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-station-inspection/station-economy/laws/inspection.rhai) consumes one pending inspection and records one completed inspection for the inspector. |
| What happens when a vehicle changes course? | The [dispatch policy](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-delivery/warehouse-world.rhai) binds the detour to a permit and an approved destination. | The world allows direct reroutes by the caller and script. |

[Core](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/ontology/DESIGN.md#resolution)
resolves the scoped definitions. [Sim](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#world-admission)
checks that it can supply the required measurements and operations. At each qualifying point,
compare the measured distance, speed and settling time with the authored predicate, then verify the
native exchange and its receipt. Preserve the original event identity when a fork inherits it.
A delivery metric must refuse a station history, including a selection before its first event.

A reader can inspect the same point in two histories without changing either one.
To start an experiment from that point, open [Simulation controls](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#rerun-fork-and-act)
or ask an agent to call the corresponding Sim tool.
A Task owner who can reuse the inputs and run continuations can fork either mission at its
opening. The warehouse declares native candidate sets. With the additional control grant,
the owner can ask which exchanges are on offer at the selected point. The station declares
none. Keep its unchanged fork available and omit **Choose a move**. The native assessment
determines the offers at that point. Sim rechecks the exchange when the owner applies it.

Use the same executable, vehicle implementation and physical capabilities for both missions.
Check that the world supplies the event type, accounts, rate, law and display label. Keep
sensor implementation, tick order and command admission in the physical host. A new term
cannot introduce a sensor or effect the host lacks. A question specific to delivery still
belongs to the [delivery metric](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#delivery-metrics).

Exercise caller, script and native detours against the same route policy. When a permit is
required, verify the debit and the effective tick for each accepted origin. A refused,
superseded or repeated command must cause no extra debit. Follow the receipt to the measured
result before claiming that the detour changed the journey.

Consider the decision to take a detour before scanning a label. With one route permit,
scanning immediately should leave the permit available. Taking the detour first should
spend it. A second request should be refused without another debit. Check those predictions
against Axionomy's native trials. To test whether the detour delays arrival, fork the physical
run and compare measured arrivals with all other inputs held fixed.

Use native Axionomy experiment definitions for comparisons of strategies and starting points over
seeded trials. Bind each arm to its world closure and native point, and where physics runs, its
admitted physical inputs. Keep named random draws, observed endpoints and trial failures in their
native history. Reuse the native experiment and fork interfaces for the investigation below.

## Platform Rhai

[Core’s Rhai library](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/rhai/DESIGN.md)
provides the embedded runtime profiles, common limits, interface capture, module checks and
source receipts. Each host
supplies a typed, capability-limited profile and phase-specific native interfaces. Derive its
advertised functions and types from the actual registration. Reuse common bindings where their
types and effects agree. Domain-specific functions stay with their native owners.

Rhai can expose several overloads of a function with the same name and arity. Compare
their receiver, parameter and result types within each phase. Preserve the complete
signatures for readers. When recording an admitted interface, use
[Core’s interface digest](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/rhai/src/modules.rs).
It accounts for all overloads while ignoring their listing order and the engine’s internal
dispatch hashes. A raw resource digest identifies the exact reply a client received.

The host profiles have distinct import rules. Sim uses Core to prepare admitted
modules. Earth disables imports for scene editing, camera and flight. Axionomy
authoring and strategy share an ordered scan of native library imports. The strategy engine resolves
them against the selected store generation and keeps the native rules for visibility,
seeded randomness and exchanges. A script cannot use a declaration to transfer those
capabilities to another host.

| Host profile | Phase and capabilities |
|---|---|
| Sim | Admission and setup may resolve authorized input sources and vehicle descriptors. Tick and event phases receive typed measurements and return declared requests. The host orders and admits effects. |
| Earth | Authorized scene edits and input resolution, alongside separately bounded camera and driver profiles. Keep atomic edit behavior and restrict pure per-frame functions to their inputs and outputs. |
| Axionomy | Native authoring, laws, strategies and experiment interfaces appropriate to the phase. Native state transitions and receipts remain the engine's responsibility. |

Validate bounded source, module references, signatures, entry points and declared capabilities
without evaluating effectful code. Validation cannot establish that an authorized source, native
input or physical capability will be available at admission. Admission resolves the permitted
module closure to immutable revisions and digests, evaluates the bounded setup under the selected
host profile and checks resolved values and effects. Fail unsupported imports, missing rights,
incompatible host capabilities and inconsistent world bindings.

Pin the runtime, bindings, modules, entry points, parameters and randomness inputs as applicable.
Record their identities and accepted typed results in the host's evidence. Tick, per-frame and
native deterministic phases use already-resolved modules and bounded computation without clocks,
external reads or calls to other services. Record randomness through the applicable native
interface. Recheck the caller's authority at operation admission and native effect boundaries.
An imported module or a valid signature grants no additional permission. A shared runtime
implements execution and validation plumbing, while each host enforces its native capability and
effect rules. It has no standalone service, independent store or universal tool endpoint.

## Representations and exchange

| Format | Use in the proposal |
|---|---|
| [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) and [RDF](https://www.w3.org/TR/rdf11-concepts/) | Generate `application/ld+json` descriptions through MCP resource templates on demand. An independent reader can combine statements by identity. |
| [Schema.org](https://schema.org/) | Use familiar types such as Report, Dataset and MediaObject where their definitions fit. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | Describe entities such as reports and inputs, activities such as runs and generations, and responsible agents. Use `used`, `wasGeneratedBy`, `wasDerivedFrom` and `wasAssociatedWith` only where the source establishes the relationship. |
| [RDFS](https://www.w3.org/TR/rdf-schema/) and [OWL](https://www.w3.org/TR/owl2-overview/) | Export supported classes, properties and subtype relationships from the model. Document the subset and verify conversions before relying on inferred facts. |
| [SKOS](https://www.w3.org/TR/skos-reference/) | Preferred terms, synonyms, translations, broader and narrower concepts and mappings between domain vocabularies. |
| [JSON Schema](https://json-schema.org/draft/2020-12/) and [SHACL](https://www.w3.org/TR/shacl/) | Validate wire shapes and evaluate graph constraints such as an event with contradictory origins. A caller's partial view cannot establish that an omitted fact is false. |
| [RO-Crate](https://www.researchobject.org/ro-crate/specification/1.3/introduction.html) and [Process Run Crate](https://www.researchobject.org/workflow-run-crate/profiles/process_run_crate/) | Package shareable experiments with inputs, scenario, model, software, parameters, execution, results and permitted evidence. Verify digests and state which dependencies a repeat needs. |

Use the `https://veoveo.ai/vocab/` namespace for domain terms such as `SimulationRun`,
`PoseRecording`, `forkTick`, `effectiveTick` and `nativeReceipt`. Resolve and pin contexts locally.
Keep the native resource URI for reads. Scope identities to the installation and source revision or
execution when combining graphs. Preserve that scope on export so two installations cannot accidentally
merge unrelated records. Keep temporary transfer URLs out of descriptions and citations.

For example, describe a particular recording as a dataset and a provenance entity. Its generation
links to the run activity. The run used the pinned scenario and model. Publish the link to the
owner's run resource only when the caller can see it. A shared recording may be readable without
access to the owner's Task.

### Portable run evidence

Use an attached [RO-Crate 1.3](https://www.researchobject.org/ro-crate/specification/1.3/root-data-entity.html)
with a root dataset, a metadata document and ordinary files. Describe each run as a separate
action under [Process Run Crate 0.6](https://w3id.org/ro/wfrun/process/0.6). Name the instrument,
its version, the authorized inputs and the products it actually generated. Take the reporting
software's source revision from that run's retained evidence. A parent and a child can have
different producers. A later deployment cannot establish either identity. Preserve the exact
parent point, any inherited event identities and the definition used to count them. A recording
is evidence for replay. It cannot substitute for the inputs needed to repeat a run.

For each packaged file, retain the original source reference, byte length, media type and
[SHA-256](https://schema.org/sha256) of the exported bytes. Open the package with an independent
reader, recompute the digests and follow the links from the root to both actions and their
evidence. Make missing required inputs explicit without disclosing an inaccessible identifier.
Check each source at export time and record only the rights supplied by its owner. A downloaded
copy cannot follow later grant changes. Treat permission to distribute it separately from the
permission to inspect a record.

## Retrieval and operations

Begin with the [MCP capability contracts](#mcp-capability-contracts). A client can search
a collection through `ai.veoveo/knowledge` before its owner provides a graph. Open each
hit with `resources/read`. When the provider advertises a description template, use it to
read the permitted statements about that record. Follow the provider's declared operations.
These examples use the local names from the [Ontology server](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/src/contract/calls.rs).
An aggregate client sees the corresponding server prefix.

Keep the connection that advertised a resource with its URI for the duration of the read.
For example, a client may register the aggregate as `hub` and discover a resource with a
`sim://` URI through it. A client tool that asks for a server and a URI needs that registered
connection name and the exact advertised URI. Deriving the server name from the scheme loses
the route. A different client can choose another name for the same connection. Supply the
pair from the current discovery result, keep the resource owner’s URI in the evidence, and
refresh the route when the connection or access changes.

| Question | How a client answers it |
|---|---|
| Which material is relevant now? | Discover the collection and its supported filters. Use `search_knowledge` to rank current records by the available text, semantic and media inputs. A type restricts the eligible records before ranking. |
| Which definition applies? | Use `list_domains` to find selected MCP publishers. Use `resolve_concept` with the domain, scope and qualified term. If a label has several meanings, show the choices. |
| What did a specific revision say? | Select the repository, root and revision with `review_bundle`. Open the returned concept and source addresses. Use `search_domain` for the selected scope. Explicit review can include drafts. A current search checks that the selected revision is still current. |
| What supports this assertion? | Page through `relationships` in the supported direction. Follow each citation and open the native target. A source receipt identifies the exact bytes and their contributor. A measurement requires its native observer. |
| What can I do here? | Read the applicable actions, their schemas and current eligibility. The named native tool or App checks the actual operation. |
| How can I contribute a proposal or feedback? | Use `prepare_concept` at an exact branch tip. For feedback, identify the reviewed revision separately from any evidence. Check the returned file and citations, then use ordinary Lore permissions to publish the intended branch. |
| What changed? | Use `compare_concept` to compare the same path at two readable revisions. Reopen the source records and inspect the current publisher separately. |

A qualified term identifies one publisher, root and path. Resolve it by checking that concept
and the evidence it requires. For a label, examine the documents in each selected bundle to
find every match. Only matching definitions need their supporting evidence checked. Current
lookup selects stable definitions. An explicit revision can include drafts. If a required
owner times out, report an incomplete lookup. Choosing the first answer to arrive could hide
a second meaning.

An outgoing page for a concept uses the same evidence and readable links as its description.
An incoming page must also find other statements that point to the subject. Inspect the full
bundle for those requests, for both directions together and for traversal from a supporting file.

An exact source read checks the selected concept’s dependencies. For a supporting file it
must find a readable concept that explicitly cites or describes that file and whose other
dependencies are also readable. A navigation link alone grants no access. This lets clients
open a local receipt without consulting an unrelated simulation. A subsequent request checks
access again. [The reader design](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md#reading-and-searching)
sets the bounds for a complete collection or relationship request.

Use the question to choose which kind of authority matters. Resolve a rule by domain and applicable
revision. Check a historical assertion against its record. Rank hypotheses by relevance, scope,
quality and freshness of evidence. Use feedback to find gaps. Expose unresolved disagreements with
citations. Never let popularity turn a claim into an observation.

Keep search text separate from the graph serialization. [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#knowledge)
embeds names and metadata strings. Select useful labels, explanations and media for retrieval so
namespace URLs and structural fields do not dominate embeddings. Preserve exact identifiers for
lookup. Keep the existing agent skill for searching across sources. Measure fan-out and context
cost before introducing combined ranking. Passage extraction, OCR and transcription retain their
[separate decisions](PLAN.md#23-searchable-documents).

### Make questions executable

Start by filtering `sim__list_runs` to an exact model revision. Read the selected reports with
`sim__inspect_run`, check the permitted assets with `sim__inspect_assets` and verify delivery points
and receipts with `sim__inspect_timeline`. Compare the branch and parent with
`sim__compare_nexus_fork` when the caller can read both recordings. Use `sim__run` with the selected
parent and point for an eligible fork. Replay reads existing evidence. A fork starts a new Task.

For delivery counts, request [event origins](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#native-history-and-outputs)
with the Timeline. Evaluate each point independently. A recording can show both deliveries
even when the selected point is the opening. At that point `eventOrigins.events` is empty.
Match recording cues to the selected point's native ancestors before comparing them with
the events. An inherited receipt belongs to the selected history and keeps its original
event identity. A rerun can repeat a measurement at the same tick and still commit a
different event.

For a client that understands the [metric role](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#metric-role),
follow the listed definition and evidence tools for the same provider. Use the domain's
[delivery runtime](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#delivery-metrics)
to test the first two measures. Check the pinned sources and recompute the value from fresh
evidence before presenting it as verified.

| Proposed measure | Definition to bind to a domain computation |
|---|---|
| `totalDeliveries` | Count distinct verified delivery events in the selected history up to the chosen point, including inherited events. |
| `newDeliveries` | Restrict that set to events originating in this run. Keep native identities across inherited prefixes. |
| `deliverySuccessRate` | Divide distinct required deliveries completed under the mission's deadline rule by required deliveries. An empty requirement set leaves the rate undefined. |
| `deliveryLatency` | Measure simulated time between a recorded dispatch and qualifying arrival for the same delivery. Require the time basis and both endpoints. |
| `economicCost` | Sum the selected expenditure effects from verified receipts for a specified account, unit and history interval. Declare how inherited effects and reversals are treated. |

Return the definition revision, parameters, scope, units and evidence with the value. Ask for the
intended scope or give both explicitly labeled counts when a question is ambiguous. Missing input,
incompatible units or incomplete authorization must not quietly become a zero.

## Trust, review and access

The [Unity Ontology approach](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)
suggests domain ownership, learned material beside curated definitions, executable measures and a
way for agents to contribute. The [prototype](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md)
shows how to relate formal terms to the data that answers a question. In Veoveo those bindings
lead to the domain's own resources and operations.

Follow [the platform’s division of responsibility](ARCHITECTURE.md#what-people-and-agents-do).
People inspect definitions, disagreements and evidence in the explorer. Agents prepare proposals
through MCP and carry approved changes through the publisher’s Lore workflow. Show the result
only after a fresh authorized read. The first view presents the domain and its named concepts.
Selecting a concept should reveal its meaning and its connections before the raw source.

- Give each domain a responsible team. Let agents propose additions on the team’s behalf. Review the
  changed meaning, evidence and scope before publishing a definition. Support correction, retirement,
  replacement and comparison with earlier revisions. Publication uses existing write permissions.
  A file's own `status` or `verified` field cannot grant publication rights or prove its reviewer.
- When an agent learns from an authorized document or experiment, tie each extracted claim to the
  source revision and the material that supports it. Supersede or withdraw the claim when the source
  changes. A reviewer can ask an agent to draft a finding with its citations intact. Review its
  wording and intended audience separately before publication.
- Give reviewers a queue for the selected bundle. Its filters use the admitted summaries and
  show when the listing is incomplete. A draft, an older definition and a hypothesis can all
  warrant review for different reasons. Keep authored type, lifecycle, freshness and trust
  separate. A published hypothesis can still be disputed.
- To see a correction, compare one path across two revisions. For competing claims, open two
  paths from the same revision with fresh access checks. Show their wording, sources and review
  status together. The reader judges whether the claims conflict. Keep feedback within its
  access scope. Use citations, unanswered questions, stale terms and recurring corrections
  to prioritize work. A skill explains how to use a tool. A definition explains what its result
  means.
- Recheck the caller's rights at retrieval, traversal, action and export, including delegated calls.
  Withhold a derived statement if any source needed to disclose it becomes unreadable. Apply this to
  titles, links, search previews, counts, cached answers and embeddings used for retrieval. Visible
  neighboring facts can remain available. Do not leak the identity of a hidden source by explaining
  its absence.
- Treat a refusal and an interrupted check differently. If a service is busy, unreachable
  or returns a record that fails verification, withhold the dependent claim and mark the
  view incomplete. Keep independently verified results available. Give no count or identity
  for the withheld material. A refusal alone adds no warning. A complete ranking or an
  aggregate that depends on missing evidence must decline to answer.
- On an exact read, distinguish an unavailable record from an inconclusive check of its
  supporting evidence. Both withhold the record. Only a positive proof can supply a receipt.
  An independent authorized claim can still establish the same supporting file. Refuse a
  relationship page when the requested direction cannot be checked completely.
- Bound concurrent verification by the owner's capacity. Coalesce repeated citations
  within one check. Verify them afresh when reopening a selection. An independent success
  cannot clear an earlier gap in the same view.
- Put restricted drafts only where the readers are authorized for their contents. A link check
  cannot protect private text copied into a broader Lore repository. Treat any wider publication as
  an explicit, separately authorized release of the permitted content. Revoking access controls
  future reads. It cannot recall a file someone already downloaded.
- Check action eligibility again at the owner on invocation. An ontology link grants no access
  to a report, snapshot, recording, source revision, private Task or vehicle control.

## The first experiment

1. Choose a pinned mission and vehicle revision. State the prediction, measured outcome, comparison
   point, deadline and what would count against the prediction before running the comparison.
2. Run the parent and fork at a verified delivery point. Keep inputs, executor and initial history
   fixed. Change one route decision. Check that the prefix matches and record when the change
   actually takes effect. Include an unchanged continuation as a control.
3. Compare delivery times, new and inherited deliveries and account effects. Keep aborted runs,
   missing evidence, counterexamples and any mismatches visible. A single pair supports a claim
   about that pair. Repeat across specified conditions before generalizing.
4. Contribute the finding with its sources, scope and uncertainty. Have another authorized agent
   recover the definition, reproduce the counts and propose a test that could disprove the finding.
   A reviewer can revise a rule without changing the observations.

Measure the benefit with the [paired acceptance in G11](QUALIFICATION_CHECKLIST.md#g-model-driven-acceptance-last).
Use the same questions, model, permissions, native tools and independently established answers
with and without ontology access. Isolate the two arms so a finding from one cannot supply the
other's answer. Compare correct answers, supported citations, erroneous claims, calls, tokens,
cost and latency. Check omissions after a grant changes. Keep a regression set for changes to
definitions, mappings and ranking. The [Unity Catalog evaluation](https://github.com/unitycatalog/unitycatalog/blob/ontology/examples/knowledge-demo/README.md)
is a useful example of computing expected answers independently of the agent.
