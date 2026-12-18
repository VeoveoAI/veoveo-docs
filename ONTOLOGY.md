# Veoveo ontology and experiments

Veoveo is designed to help agents **accumulate knowledge, reason about it, conduct experiments, and improve their understanding through evidence.**

This proposal develops [§32 of the plan](PLAN.md#32-ontology-and-evidence-driven-learning).
The [architecture](ARCHITECTURE.md) describes the running platform.
The [qualification checklist](QUALIFICATION_CHECKLIST.md#l-knowledge) separates existing search
from the proposed ontology. Each component will specify its part in its own design before implementation.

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

### Write the definition in OKF

Use [OKF 0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md)
for a Lore bundle with one Markdown file per concept. Begin with delivery, fork, rerun and the
two delivery metrics. Use the bundle index for discovery. Include ordinary links between concepts,
source references for claims, review state, verification events, freshness and replacements.
For example, the proposed `metrics/new-deliveries.md` could start like this.

```markdown
---
type: Metric
title: New deliveries
description: Count deliveries that originated in the selected run.
status: draft
tags: [simulation, delivery]
sources:
  - id: origin
    resource: /simulation/delivery.md
---

Count distinct accepted delivery events whose originating run is the selected run.[^origin]
Keep the ancestor's identity for an inherited event. For the whole history, use
[total deliveries](total-deliveries.md).

[^origin]: Delivery event origin.
```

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

### Model the relationship in Ossie

Use the [Apache Ossie ontology draft](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/ontology.md)
and its [JSON Schema](https://github.com/apache/ossie/blob/3b324c072294e011abe5c6550325c5036ccb19d6/ontology/ontology.json)
from the same revision. The draft uses `concepts`, roles and verbalizations. This proposed fragment
distinguishes the origin of an event from the histories that contain it.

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

| Proposed owner | Responsibility |
|---|---|
| Lore | Version the human and machine-readable source together. Use repository grants and immutable revisions for authorship and review. |
| Ontology MCP server and App | Serve shared definitions from Lore, resolve terms, collect proposals and feedback, and let the responsible domain review changes. Evaluate this as a normal Factory server named `veoveo-mcp-ontology`. |
| Hub SDK | Provide reusable discovery, typed search, semantic resource descriptions, relationship paging and conformance checks. Keep domain-specific terms in the domain. |
| Hub | Continue caller-bound discovery, route selection and delegation. The selected branch determines which definitions and operations a caller can use. |
| Sim and native Axionomy | Establish run identity, inputs, measurements, actual ancestry, accepted events, accounting effects and eligibility for operations. |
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

Use the proposed `https://veoveo.ai/vocab/` namespace for domain terms such as `SimulationRun`,
`PoseRecording`, `forkTick`, `effectiveTick` and `nativeReceipt`. Resolve and pin contexts locally.
Keep the native resource URI for reads. Scope identities to the installation and source revision or
execution when combining graphs. Preserve that scope on export so two installations cannot accidentally
merge unrelated records. Keep temporary transfer URLs out of descriptions and citations.

For example, describe a particular recording as a dataset and a provenance entity. Its generation
links to the run activity. The run used the pinned scenario and model. Publish the link to the
owner's run resource only when the caller can see it. A shared recording may be readable without
access to the owner's Task.

## Retrieval and operations

Extend `ai.veoveo/knowledge` through the existing MCP mechanisms. Clients find searchable collections
through resource template metadata and follow ranked hits with `resources/read`. Keep the search
preview small. Offer the semantic description through a discoverable template, separate from the
ordinary record. The following are candidate operations for the owning designs.

| Agent need | Interface |
|---|---|
| Find relevant material | Extend each source's `search_knowledge` with type filters. Combine exact filters, full-text search and multimodal similarity. |
| Find the applicable definition | `list_domains` and `resolve_concept` return permitted definitions, scope, synonyms, revision, owner, sources and ambiguities. |
| Follow evidence | `list_relationships` pages through typed links in either supported direction. Read each target from its owner. |
| Act on a resource | Discover applicable native operations and their schemas. An action references the existing tool or App and its current eligibility. |
| Contribute | `propose_knowledge` submits a draft with sources. `submit_feedback` reports use, gaps or a correction against a particular revision. |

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

- Give each domain a responsible team. Let people and agents propose additions in Lore. Review the
  changed meaning, evidence and scope before publishing a definition. Support correction, retirement,
  replacement and comparison with earlier revisions. Publication uses existing write permissions.
  A file's own `status` or `verified` field cannot grant publication rights or prove its reviewer.
- When an agent learns from an authorized document or experiment, tie each extracted claim to the
  source revision and the material that supports it. Supersede or withdraw the claim when the source
  changes. Let reviewers promote a useful finding to a draft with its citations intact. Review its
  wording and intended audience separately before publication.
- Give the Ontology App a domain and graph browser, a way to open the underlying records and compare
  revisions, and a queue for proposals and conflicting claims. Use citations, unanswered questions,
  stale terms and frequently corrected answers to prioritize review. Keep feedback within its access
  scope. A skill explains how to use a tool. A definition explains what its result means.
- Recheck the caller's rights at retrieval, traversal, action and export, including delegated calls.
  Withhold a derived statement if any source needed to disclose it becomes unreadable. Apply this to
  titles, links, search previews, counts, cached answers and embeddings used for retrieval. Visible
  neighboring facts can remain available. Do not leak the identity of a hidden source by explaining
  its absence.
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
