# Veoveo Architecture

Veoveo is a platform on which people use services, data and artifacts through their own
agents, and build new services by pushing source. This document holds what no single
repository owns: the components and their responsibilities, the identities and trust
boundaries between them, how a request is authorized, the path from a person's Computer
to a served branch, who owns which configuration, and where each topic is designed.
Component behavior is in each component's `DESIGN.md`, which this document links to and
does not restate.

## Purpose

Every person gets a private **Computer**: a persistent OpenShell sandbox running the
OpenCode agent, the Lore command line, a connection to the Hub and the person's own n8n. The agent works
there with its ordinary file and shell tools. Two acts publish work to the platform: a
Lore push publishes source, and an Artifact upload publishes content. Nothing else on a
Computer, such as local commits, scratch files or agent history, is platform state.

A pushed branch of a server repository is built and served from its own **factory
sandbox**, beside the other servers. Each person chooses which branch of each server
they use, and the agent sees why a branch is not serving. Lore's repository permissions
decide who may push, read and serve; OpenShell's sandbox model decides what a workload
may reach. There is no approval layer beside these two.

Users call every service through the **Hub**, the one entry point of an installation,
which authenticates them, authorizes each request against the permissions the server
declared, and forwards it with a fresh token that names the caller. The Hub is not a
model proxy: the agent calls its model provider directly through OpenShell's proxy.

## Components

| Component | Responsibility | Repository | Design |
|---|---|---|---|
| Hub | Entry point: browser and MCP authentication, its authorization server (application and Lore tokens), server registration, routing and selection, the factory reconciler and its runners of linked repositories, the MCP Apps host and servers' app origins, the content domain and its `/view/` page, Computers and their programs | [veoveo-hub](https://github.com/VeoveoAI/veoveo-hub) | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md), [token and session authority](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/auth/DESIGN.md) |
| Hub SDK | MCP hosting, the registration protocol and client, forwarded-identity checks, calls between servers, the Task adapter, the knowledge contract and its ready-made PostgreSQL search, the command-line client | [veoveo-hub-sdk](https://github.com/VeoveoAI/veoveo-hub-sdk) | [server contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md), [registration protocol](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/registration/DESIGN.md), [CLI](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md) |
| Core | Protocol-independent libraries: types, the database kernel, durable Tasks, audit and usage | [veoveo-core](https://github.com/VeoveoAI/veoveo-core) | [database](https://github.com/VeoveoAI/veoveo-core/blob/main/docs/DATABASE.md), [conventions](https://github.com/VeoveoAI/veoveo-core/blob/main/docs/CONVENTIONS.md), `platform/*/DESIGN.md` |
| Console | Agent tools for the factory, status, instance logs, selection, watching, repository creation, sharing, groups and the Computer. The Overview, Actors, Tasks, Usage, Factory, Logs and Audit Apps | [veoveo-mcp-console](https://github.com/VeoveoAI/veoveo-mcp-console) | [Console](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md) |
| Artifact | Managed content: metadata, access, sharing, signed byte transfers, previews on the content domain and a library App; its artifacts are searchable by meaning and words | [veoveo-mcp-artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact) | [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md) |
| Media | Durable generation Tasks, signed provider callbacks through Hub or bounded status checks, and outputs stored through Artifact | [veoveo-mcp-media](https://github.com/VeoveoAI/veoveo-mcp-media) | [Media](https://github.com/VeoveoAI/veoveo-mcp-media/blob/main/crates/veoveo-mcp-media/DESIGN.md) |
| Embedding | The embedding contract, its permissions and usage; media as the caller's signed URLs, and the `Embedder` a knowledge source calls | [veoveo-mcp-embedding](https://github.com/VeoveoAI/veoveo-mcp-embedding) | [Embedding](https://github.com/VeoveoAI/veoveo-mcp-embedding/blob/main/crates/veoveo-mcp-embedding/DESIGN.md) |
| Embedding runtime | Private GPU inference behind the Embedding server | [veoveo-runtime-embedding](https://github.com/VeoveoAI/veoveo-runtime-embedding) | [runtime](https://github.com/VeoveoAI/veoveo-runtime-embedding/blob/main/DESIGN.md) |
| n8n | People edit n8n workflows in their own Computers and share them through Lore repositories. Each top-level link on the n8n server branch gets its own runner. | [veoveo-mcp-n8n](https://github.com/VeoveoAI/veoveo-mcp-n8n), with n8n from [VeoveoAI/n8n](https://github.com/VeoveoAI/n8n), a fork | [n8n](https://github.com/VeoveoAI/veoveo-mcp-n8n/blob/main/crates/veoveo-mcp-n8n/DESIGN.md) |
| Time | Time resolution, schedules and events, its events searchable by meaning and words; the reference server of the factory | [veoveo-mcp-time](https://github.com/VeoveoAI/veoveo-mcp-time) | [Time](https://github.com/VeoveoAI/veoveo-mcp-time/blob/main/crates/veoveo-mcp-time/DESIGN.md) |
| USD | USD stages in Lore: tools that list and inspect them, renders on the GPU stored through Artifact, a WebGPU viewer on the content domain and a small App. A factory server whose image opts in to the GPU | [veoveo-mcp-usd](https://github.com/VeoveoAI/veoveo-mcp-usd), with crates copied from [bevy_openusd](https://github.com/openusd-rs/bevy_openusd) | [USD](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md) |
| Repo | Lore repositories for agents and people, and only to view them: what people and their agents pushed, what each push changed with a picture before and after and a diff, what the factory is running, and a gallery of what repositories hold. Where Lore's API grows. A factory server | [veoveo-mcp-repo](https://github.com/VeoveoAI/veoveo-mcp-repo) | [Repo](https://github.com/VeoveoAI/veoveo-mcp-repo/blob/main/crates/veoveo-mcp-repo/DESIGN.md) |
| Ontology | A Factory server and review App for definitions, drafts, claims and cited evidence. Publishers select bundles in Lore. The service checks each source as the current reader. | [veoveo-mcp-ontology](https://github.com/VeoveoAI/veoveo-mcp-ontology) | [Ontology](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md) |
| Simulation | The default Factory instance serves Bevy and Nexus from native Lore `main`. The Sim MCP service runs finite Veoveo Tasks, admits scenarios and vehicle packages by caller-authorized URL, exposes live observations and control through Hub, and links measured event ticks to native Axionomy receipts. Artifact retains recordings for viewers. The Simulation App presents the native Axionomy TimelineTree for retained runs and their children. At [launch](PLAN.md#choose-where-the-simulation-runs), the caller selects a browser WebGPU device or the hosted executor. Sim checks browser measurements and retains authority over receipts. A viewer may observe either executor independently. | [veoveo-mcp-sim](https://github.com/VeoveoAI/veoveo-mcp-sim) | [Simulation server](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md) |
| Thumb | Makes thumbnails: a file in Lore or Artifact in, a small picture out, drawn in a confined process, for a person who may read the file. A factory server whose image opts in to the GPU | [veoveo-mcp-thumb](https://github.com/VeoveoAI/veoveo-mcp-thumb) | [Thumb](https://github.com/VeoveoAI/veoveo-mcp-thumb/blob/main/crates/veoveo-mcp-thumb/DESIGN.md) |
| Earth | The Earth for people and agents: a WebGPU globe of Google's Photorealistic 3D Tiles on the server's app origin, with CesiumJS's controls, a tool and an App that open it at a place, and a forwarder that adds the installation's Map Tiles key from OpenShell's custody. A factory server | [veoveo-mcp-earth](https://github.com/VeoveoAI/veoveo-mcp-earth), drawing with [VeoveoAI/bevy_3d_tiles](https://github.com/VeoveoAI/bevy_3d_tiles), a fork of [Arvikasoft/bevy_3d_tiles](https://github.com/Arvikasoft/bevy_3d_tiles) | [Earth](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md), the fork's [VEOVEO_FORK.md](https://github.com/VeoveoAI/bevy_3d_tiles/blob/main/VEOVEO_FORK.md) |
| Hub UI | What looks and behaves the same in every App: the look, and a files and media browser with a gallery. Plain CSS and JavaScript a server puts in its App's page | [veoveo-hub-ui](https://github.com/VeoveoAI/veoveo-hub-ui) | [Hub UI](https://github.com/VeoveoAI/veoveo-hub-ui/blob/main/DESIGN.md) |
| MCP template | The starting point of a Rust server repository, including its factory layout | [veoveo-template-mcp-rust](https://github.com/VeoveoAI/veoveo-template-mcp-rust) | [template](https://github.com/VeoveoAI/veoveo-template-mcp-rust/blob/main/crates/veoveo-template-mcp-rust/DESIGN.md) |
| Installation template | How an installation is assembled and deployed: placement, images, versions, configuration ownership, identity wiring, policies and providers | [veoveo-template-installation](https://github.com/VeoveoAI/veoveo-template-installation) | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md) |
| Bioma's installation | The reference installation, laid out as the template would produce it, with Bioma's values | [BiomaAI/veoveo-installation](https://github.com/BiomaAI/veoveo-installation) | [Bioma](https://github.com/BiomaAI/veoveo-installation/blob/main/DESIGN.md) |
| Lore | Source and immutable revisions, repository permissions, branch notifications | [VeoveoAI/lore](https://github.com/VeoveoAI/lore), a fork of [EpicGames/lore](https://github.com/EpicGames/lore) | Lore's own documentation |
| OpenShell | Sandboxes, templates, workspaces, policies, providers and credential custody, forwarding, lifecycle and diagnostics | [VeoveoAI/OpenShell](https://github.com/VeoveoAI/OpenShell), a fork of [NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell) | OpenShell's own documentation |
| OpenCode | The agent in every Computer; it does no version control | [VeoveoAI/opencode](https://github.com/VeoveoAI/opencode), a fork | its `VEOVEO_FORK.md` |
| OpenShell qualification | Scenarios that qualify an OpenShell release for Veoveo | [veoveo-qualify-openshell](https://github.com/VeoveoAI/veoveo-qualify-openshell) | its [README](https://github.com/VeoveoAI/veoveo-qualify-openshell/blob/main/README.md) |
| Website | veoveo.ai: the public site and the technical whitepaper, with its figures, their generators, the platform map and the printed PDF, published as the Cloudflare Worker `veoveo-website` | [veoveo-website](https://github.com/VeoveoAI/veoveo-website) | [website](https://github.com/VeoveoAI/veoveo-website/blob/main/DESIGN.md) |

The repositories form layers. Each depends only on the layers below it, through Git
dependencies pinned to one revision, and never in a cycle:

```text
installation     composes components
mcp              depends on veoveo-hub-sdk and on other servers' contract features
hub              depends on veoveo-hub-sdk and veoveo-core
runtime          serves one server privately; it implements no MCP and holds no Hub identity
veoveo-hub-sdk   depends on veoveo-core and rmcp
veoveo-core      depends on third-party crates only
```

Core names no MCP method, server or domain; the SDK names no server; the Hub names no
server either, and learns of servers only through registration. A server publishes its
contract through its crate's `contract` feature, and a server that calls another
depends on that feature. Each component owns its image, toolchain, checks and
acceptance suite, and keeps one name for its repository, crate, binary and image;
names and formats follow core's [conventions](https://github.com/VeoveoAI/veoveo-core/blob/main/docs/CONVENTIONS.md).

Component repositories live in Git on GitHub, and Cargo resolves Veoveo dependencies
from their pinned Git revisions. A server that a factory serves is pushed to Lore as
well; nothing synchronizes Git and Lore automatically, so each handoff copies an exact
tree in one direction.

## Identities And Trust Boundaries

| Identity | Who holds it | What it is for |
|---|---|---|
| A person's sign-in | The installation's identity provider (Microsoft Entra in the reference) | Proves who the person is to Hub; it grants nothing in Veoveo by itself |
| Hub application tokens | Issued by Hub's authorization server to a person's client | MCP and Hub routes, decided by installation roles over each server's declared permissions |
| Forwarded tokens | Signed by Hub per request, addressed to one server | The caller, client, tenant and the permissions granted in that server's namespace; a call between servers carries the calling server as actor and only the permissions it declared and the caller holds |
| Lore tokens | Issued by Hub's authorization server from explicit repository assignments, to people and to groups, in Hub's control plane; each names one repository, or none | Native Lore access, which Lore verifies with its unchanged authorization |
| A Computer's credentials | OpenShell's credential custody, refreshed from Hub with the Computer's own client, a Lore token per repository a request names | The owner's Hub token and Lore token, which the Computer sees only as placeholders |
| A factory instance's credentials | OpenShell's credential custody, refreshed from Hub with the instance's own client | Lore read access as the branch's latest pusher, and the instance's registration token; a runner also reads its linked repository as that tracked branch's latest pusher, each token for the repository its request names |
| A server's registration | Its key pair and its registration access token | The server's identity at Hub: one PostgreSQL login per registration, confined to its schema |
| Hub's OpenShell control identity | An identity-provider client whose secret stays in OpenShell's custody; only Hub's sandbox holds its placeholder | Creating, starting, stopping and deleting sandboxes and providers, and forwarding to them |
| OpenShell management sign-in | Operators, against the installation's issuer | The gateway's own administration, with an audience separate from Hub's and Lore's |

The boundaries that follow from these:

- **Separate audiences.** Hub application tokens, Lore tokens and OpenShell management
  tokens name different audiences, and each service accepts only tokens for its own,
  even where one issuer signs two kinds. The one exception is Lore's repository listing,
  creation and deletion: Lore forwards its caller's Lore token to Hub, the token's issuer,
  which answers only that person's repository assignments, makes them the owner of a
  repository they create and lets only an owner delete one. A valid Lore token gives no
  other Hub access, and Hub administration gives no repository access.
- **One Hub per standalone checkout.** The standalone `veoveo` client uses the
  selected Hub's public origin. A Hub grant admits the WebSocket that carries
  native Lore gRPC to the installation's private Lore server. Lore checks the
  person's separate native credentials for each repository. The working tree
  stays bound to its original Hub even if the user changes contexts.
- **One owner inside a Computer.** The mounted [`veoveo` CLI](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md#in-a-computer)
  uses the owner's Hub MCP profile for discovery and the installation's
  private Lore endpoint for native operations. OpenShell supplies the
  appropriate credential on each route. Both sign-in commands can verify
  the managed session without prompting the owner.
- **Credentials stay in custody.** Computers, factory instances and runners hold
  placeholders that OpenShell replaces on the request, at the endpoints their provider
  profile and policy bind; the real Lore, Hub and model credentials never enter them.
  Services keep the credentials they sign or reach their own stores with: Hub its signing
  keys, each registered server its key pair and database login, and Artifact its bucket
  key, which SigV4 needs in the signer.
- **A project is a group.** Lore repository assignments and Artifact grants name the same
  group, so joining it gives what is shared with it and leaving removes that, in Lore and
  in Artifact, while a person's own assignments and grants stay. Repository access is
  decided by Lore from Hub's tokens, artifact access by Artifact from the forwarded groups
  and its grants, a Task's by Hub's route and then its server, and tool permissions by
  Hub's roles. What a person's Task, or a server acting for them, produces belongs to that
  person, with the acting server and Task in its provenance. A project groups access; it
  is not an execution boundary: each person has one Computer across their projects, and
  revoking access does not take back what a Computer holds or a person downloaded.
- **One owner per Computer.** Each Computer has its own OpenShell workspace and only its
  owner's browser session or Hub credential reaches it, including the programs of its
  version at `/computer/c/{computer}/apps/{name}/`; a server's App may send a person to
  `/computer/apps/`, which reaches that person's own Computer only. Computers share no
  administrative identity, and never receive Hub's OpenShell control identity.
- **Hub acts in Lore only as a person.** It reads a pushed revision as its pusher,
  watches a repository as the person who turned watching on, and a factory sandbox
  fetches as the branch's latest pusher. Hub holds no repository grant of its own.
- **Branches cannot raise their own authority.** A repository supplies its environment
  image, its program and extra network rules; it cannot add providers, mounts,
  credentials or policy beyond network rules, and the installation's base policy
  withholds what a branch must not reach, such as the log store. A linked repository is
  content for the parent's program: it requests only the providers granted to it, its
  network rules name no program of its own, and a person reaches its runner only with a
  grant on it.
- **The platform never writes into a Computer's home.** `/sandbox` belongs to its
  owner; everything else in a Computer comes with its version and is read-only.
- **Agent output is not a verdict.** A test an agent wrote and ran is not independent
  verification, and agent-editable metadata is never a grant.

Identity wiring for an installation (which provider, which clients and roles) is in the
[installation design](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#identity).

## Authorization

Three decisions authorize a request. Each has one owner, and none grants another:

| Decision | Owner | Made from | Design |
|---|---|---|---|
| May the caller call this tool, or read this resource, template or prompt? | Hub, then the server again | The installation's roles over the permissions the server declares | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#authorization), [installation roles](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#identity) |
| May the caller read, push or own this repository? | Lore | The caller's repository assignments, in the Lore token Hub issues | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#native-contributed-credential-lifecycle) |
| May the caller use this object, such as an artifact? | The server | Its own grants to people and groups, and the groups Hub forwards | the server's `DESIGN.md`, such as [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#access-control) |

A server takes part through two MCP extensions, which it advertises in
`server/discover` under `capabilities.extensions` and registers with Hub as OAuth client
metadata. Hub decides by the registered copy.

- `ai.veoveo/registration` names the server: its slug, which is its namespace, its URI
  scheme, version, MCP endpoint and deployment, and the HTTP it serves besides MCP.
- `ai.veoveo/authorization` names the permissions the server defines, each with the
  resource type it acts on, its access and its risks; the permission, or plain
  authentication, that each tool, resource, template, prompt and app origin requires;
  and the permissions it uses on other servers.

A server names no role and no person, and a target it does not declare is denied.
Roles grant by access and risk, so a new server needs no change to them. The
[SDK's registration protocol](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/registration/DESIGN.md#declarations)
defines both extensions and the token a server receives, and the SDK derives the
advertisement, the registration and the server's own check from one route table.

Hub forwards each admitted request with a token addressed to that one server, naming the
caller, their groups and the permissions granted in the server's namespace, and the
server checks the route's permission again. A call to another server carries only the
permissions the calling server declares it uses and the caller holds
([calls between servers](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#calls-between-servers)).

Discovery follows the same authority as reading. A server publishing private skills
checks the caller's source grants before disclosing even a name or description, and
checks again when the caller requests a manifest or file. Hub applies the caller's
effective permissions and honors the publisher's cache lifetime across pages.
A publisher whose grants can change independently of Hub can require a fresh check
on every request. A server discovering skills on a person's behalf is subject to
that person's grants and its own declared permissions. [SDK skills](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#skills)
and [Hub skills](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#skills).

A group is one group for all three decisions: Lore assignments and a server's grants
name it, and Hub forwards a person's groups with every request
([groups and sharing](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#groups-and-sharing)).
The installation's roles name people and the identity provider's groups, so a group
shares repositories and objects, never a role. The decisions meet in a runner of a
linked repository: Hub lists it only to people with a grant on that repository, and the
token it forwards adds the caller's Lore actions, so the runner decides by the grant
Lore decides by
([linked repositories](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories)).

## MCP composition

Select a serving MCP once per operation. Its typed SDK routes declare tools,
resources, skills, knowledge collections, ontology roles and Rhai profiles.
Each provider may expose multiple directories or native implementations.
The repository layout is the author's choice. Lore metadata helps classify
repositories and has no activation authority.

Each domain owns the wire type, version, interpretation and validation of
its publications through its contract feature. The SDK handles the common
MCP resource mechanics. A new domain publication must be expressible with
unchanged Core, Hub and SDK. Shared protocols describe behavior common to
independent providers. Publishing files alone establishes no runtime
capability. Treat extension support, a visible declaration and permission
to execute as separate facts.

Hub admits the caller's MCP catalog and binds native resource declarations to
[serving provenance](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#serving-provenance-on-mcp-resources).
Consumers discover providers incrementally. A pending provider cannot establish
absence. Current views recheck selection and access. Historical review and
execution use exact authorized inputs and never activate a source.
Preserve the identity of the selected offering. Multiple authorized runners
may share a repository. Refuse ambiguous choices without suppressing
unrelated results.

Only the selected provider's admitted declaration can introduce a contribution
to a feature's discovery surface. This includes directories, search results,
suggestions and galleries offered to people or agents. A consumer cannot
reconstruct that set from readable repositories, file contents, tags, branch
tips or an auxiliary tool. Browsing files as files is a separate operation.
See the [SDK composition contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#composing-providers).

## Cryptography

Every connection, signature and certificate Veoveo controls uses one profile: the NSA's
Commercial National Security Algorithm Suite 2.0
([CNSA 2.0](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF)),
configured as the NSA's advisory
[Immediate Actions to Push Toward Post-Quantum](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
asks. One algorithm does each job. Veoveo adds no hybrid or composite construction that
the NSA does not call for, and moves certificates by standing up new authorities rather
than by composite certificates.

| Job | Veoveo uses | Where the other end cannot |
|---|---|---|
| Transport | TLS 1.3 with `TLS_AES_256_GCM_SHA384` | A Go server (K3s, SeaweedFS) prefers `TLS_AES_128_GCM_SHA256` |
| Key establishment | ML-KEM-1024 (`MLKEM1024`) | The [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024) hybrid the peer has, `X25519MLKEM768`; P-384 for a peer with no ML-KEM; X25519 or P-256 only for an outside server that has nothing else |
| Signatures: Hub, Lore, Apps, forwarded and OpenShell tokens, server registration, audit seals | ML-DSA-87; JWS `alg` `ML-DSA-87` with JWK `kty` `AKP` ([RFC 9964](https://www.rfc-editor.org/rfc/rfc9964)) | — |
| Certificate authorities and certificates | P-384, with an expiry and rotation. A CA moves to ML-DSA-87 ([RFC 9881](https://www.rfc-editor.org/info/rfc9881)) once every client of it verifies ML-DSA | K3s makes its own leaf keys on P-256, and the template's recipe keeps K3s's root and intermediate on RSA-4096 |
| Hashes and MACs Veoveo chooses | SHA-384 and HMAC-SHA-384 | SHA-256 where a protocol fixes it: S3 SigV4, OCI digests, SCRAM-SHA-256, JWK thumbprints and providers' webhook MACs |
| Symmetric encryption Veoveo chooses | AES-256-GCM | — |

Rust components sign and verify ML-DSA-87 through core's
[`veoveo-jose`](https://github.com/VeoveoAI/veoveo-core/tree/main/platform/jose), and
install the TLS profile through the SDK's `tls::install()` or, in a fork, the fork's own
copy of it.

**What is never offered or accepted:**
- X25519 or P-256 alone, except as an OpenShell client's last offer to an outside server, and
  by a Go server on Go's defaults (below);
- finite-field Diffie-Hellman;
- Ed25519 and ES256;
- TLS 1.2.

**Key-exchange groups.** Clients offer `MLKEM1024`, `X25519MLKEM768` and `secp384r1`, in
that order, and the Rust servers and PostgreSQL accept only those. ML-KEM-1024 is negotiated
wherever both ends have it. Where an end does not:

- **Browsers and the Lore CLI** reach the edge of the public origin, which negotiates
  `X25519MLKEM768`.
- **Go programs** (K3s, SeaweedFS and cloudflared) keep Go's TLS defaults, which none
  of them lets an installation change. They offer `X25519MLKEM768` and
  `SecP384r1MLKEM1024`, of which rustls has only the first. As servers they also accept
  X25519 or P-256 alone, and they choose `TLS_AES_128_GCM_SHA256` when a client offers
  it.
- **sqlx** builds its own TLS configuration, so connections to PostgreSQL negotiate
  `X25519MLKEM768`.
- **Programs in a sandbox** reach the egress proxy with their own TLS stack.
- **SSH** between OpenShell's gateway and a sandbox uses russh's ML-KEM hybrid key
  exchange, `mlkem768x25519-sha256`, the only post-quantum exchange OpenSSH shares with
  it. A person who connects to a sandbox with `ssh` needs OpenSSH 9.9 or later; older
  clients are refused rather than given a classical exchange.
- **Outside servers with only classical key exchange**, such as GitHub's, are reached
  by a client that offers X25519 and then P-256 after the profile's groups. OpenShell's
  clients do so: its egress proxy on a sandbox's behalf, its credential refresh and
  OAuth token grants, and the gateway's discovery of an identity provider and its keys.
  TLS 1.3 authenticates the offer, so an attacker cannot push a server that has ML-KEM
  below it. A server Veoveo runs still accepts only the profile. The SDK's and Lore's
  clients reach only Veoveo's servers and providers that take the profile, and offer
  the profile alone.

**Identity providers** sign with their own keys: Entra signs RS256 with RSA-2048. Hub and
OpenShell accept the RSA family, ES384 and ML-DSA-87 from an identity provider.

**Detection.** The egress proxy records the negotiated protocol and group of every
outside connection, so an endpoint that lands below ML-KEM-1024 is visible.

## From A Computer To A Served Branch

1. **Enter.** A person opens `/computer` on the installation's one public origin. Hub
   signs them in through the identity provider and creates their Computer from the
   current Computer version on first entry, keeping its home across every later
   replacement.
2. **Work.** The agent clones and edits repositories with the Lore CLI, which reaches the
   private Lore server with the owner's Lore token; Lore decides what the person may read
   and push. Whoever creates a repository owns it, through console or with
   `lore repository create`, and an owner shares it with people and with groups through
   console.
3. **Publish.** `lore push` publishes an immutable revision. A repository is built and
   served once someone with access turns watching on with `console__watch`.
4. **Build and serve.** Hub receives Lore's branch notification, reads the revision's
   `openshell/` as its pusher, builds `openshell/image/` with the installation's BuildKit
   into the local registry, and creates or restarts the branch's factory sandbox. The
   sandbox fetches the branch, runs `openshell/run`, which builds and then becomes the
   server, and the server registers with Hub as that branch's instance, in that branch
   name's data environment. A branch whose revision links other repositories at its top
   level runs one runner for each link instead: the parent's program, serving the linked
   repository's tracked branch, which its own pushes release. People choose
   the links and their names on the parent branch. For example, a project can
   share n8n workflows in one repository and reuse common automations from
   another. Each repository can grant access to a different set of people.
   An editor can publish workflow changes without changing the parent.
5. **Select and call.** Each person's selection names a branch per server; servers it
   does not name use the base branch. Every chat of that person follows the selection.
   Hub routes each call to the selected instance and nothing else: a missing or failed
   instance answers with its cause. A linked server is listed once for each link whose
   repository the person holds a grant on, as `{slug}__{link}__{tool}` and
   `{slug}://{link}/…`.
6. **Diagnose and fix.** `console__status` and `console__logs` show the serving
   revision, the last failure and the sandbox's complete output; the agent fixes the
   source and pushes again. Deleting the branch, or removing `openshell/run`, removes the
   instance.

Hub and the platform servers (console, Artifact, Media, Embedding and its runtime) run
as long-lived sandboxes the installation creates; any server repository can also be
served from a branch this way. The mechanism is in Hub's
[factory sandboxes](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#factory-sandboxes),
the repository side in the [template's factory layout](https://github.com/VeoveoAI/veoveo-template-mcp-rust/blob/main/crates/veoveo-template-mcp-rust/DESIGN.md#factory),
and the installation's part in its [factory section](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#factory).

Bulk bytes stay outside MCP and the model's context. Artifact clients transfer
content directly to and from object storage through signed URLs. Hub streams
Lore files to servers and previews and carries the standalone CLI's native
Lore transfers without storing the bytes. Lore and Artifact reference each
other by identity. Each keeps its own content.

## What people and agents do

Veoveo Apps are explorers and observability surfaces. People browse what exists,
follow relationships, compare revisions and inspect the evidence behind an outcome.
Agents change domain data by calling MCP tools under the caller’s authority. A human
decision to accept, correct or withdraw something reaches its owner through an
authorized agent action. The App shows what the owner recorded.

[Simulation controls](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#simulation-runs-app)
let a person start or steer an experiment in a separate view. The same MCP
operations and grants apply to people and agents. Opening the controls, choosing
a point or following an evidence link leaves the run unchanged.

Start with the records the caller can see. Keep navigation, search, filtering and
comparison in the view. Use the selected record or an authorized tool result to
carry context between views. Keep exact identifiers and source receipts available
for inspection. A person exploring a domain should never need to assemble a resource
URI or supply a repository ID to see the list.

Do not turn MCP request schemas into create, edit or delete forms. Even a form
that only previews a proposed change makes an explorer look like an editor.
Test what a person sees on opening the App and verify that browsing issues no writes.

## App URLs and public routing

Share an App by its Hub bookmark, `https://{host}/apps/{slug}/{page}`.
The slug identifies the server and the page identifies one of its Apps.
The browser may finish on a different origin. For example, the Console
bookmarks are `/apps/console/audit` and `/apps/console/logs`. Audit stays
in the Hub page. Logs opens VictoriaLogs on `console.apps.{host}`.
Each person opens the link with their own sign-in, permissions and branch
selection.

The installation supplies the public host, an Apps wildcard and a separate
content domain. The examples use the customary `*.apps.{host}` wildcard.
Servers declare their routes at registration. Adding an App to a server
needs no new DNS record or tunnel rule.

| What the link opens | Address and owner |
|---|---|
| A self-contained App | [Hub's App host](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#apps-host) serves the bookmark and bridge. Only `sandbox.apps.{host}` serves the sandbox proxy. |
| A full web application | [Hub's registered server origin](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#server-app-origins) is `{slug}.apps.{host}`. Home can link there directly. The shared wildcard routes unknown names to a 404. |
| A program in the person's Computer | The [Computer mount](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#computer-versions) starts at `/computer/apps/{name}/`. The n8n editor uses `/computer/apps/n8n/`. |
| A file preview | Hub's `/view/` page frames one item on the [content domain](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#content-domain). Its separate registrable domain keeps Hub and App cookies out of untrusted content. |
| A provider callback | The server uses the [public base Hub assigns to its deployment](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#public-routes) under `/instances/{deployment}/{slug}/`. Media verifies the provider's signature. |

Use the [installation's ingress design](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#public-ingress)
for DNS, TLS and the signed `/artifacts/` storage route. An application
that takes a file as input, such as Earth's embedded example, takes the
URL from its caller so the same build works across installations.

## Actors and work

A principal holds authority. An actor is a participant in an operation. A
person may initiate work through a client, a service may perform it for the
person, and a second service may handle a child Task. The initiating person
remains the owner of the work. Seeing a relationship grants no authority
to act for either party.

Start with **Actors** to find a person or service, or **Tasks** to find an
operation. Follow the links in either direction. **Overview** shows recent
work and **Usage** accounts for quantities and costs. These are independent
Console Apps on the same footing as Factory, Audit and Logs. In a link such
as `/apps/console/tasks`, the browser supplies a selection and Hub derives
the reader from the current session. Every destination checks its own
permission. Personal views follow the reader. A tenant view requires
both an administrator identity and a grant for that App that permits
administration. This leaves general control-plane access on the installation's
administration profile. Inspecting a Task's metadata does not expose its
inputs or outputs.

The evidence comes from different owners.

| Question | Evidence and limits |
|---|---|
| Who was authorized? | Hub authenticates the caller. A Task records the invocation and a server enforces its own grants. An agent's display name cannot identify a principal. |
| What ran? | A Task route links the caller to a specific deployment. The Task runtime in that deployment's data environment owns its current status. A retained observation cannot revive an expired route. |
| How was work delegated? | Hub records parent Tasks when one Task leads to another. A client-reported agent session and its parent describe client activity independently of that Task relationship. A gap in the evidence stays visible. |
| What did it cost? | The usage ledger distinguishes an estimate from a charge. Totals describe the selected dates and included data environments. The absence of data from another environment says nothing about its costs. |
| What supporting records can I read? | Audit opens a separately authorized partition. Logs searches container output around a known trace. A trace identifies a search, with no guarantee that a corresponding line exists. |

## Configuration Ownership

A value that would differ in a second installation belongs to the installation; a value
that changes together with code belongs to the repository that holds the code.

| Owner | What it holds |
|---|---|
| Component repository | Source, contract, checks, image stages and, per branch, `openshell/image/`, `openshell/run` and an optional `openshell/policy.yaml` |
| Installation repository | Kubernetes foundation inputs, OpenShell base policies, provider profiles, the Computer and factory templates (with each workload's size and mounts), the Computer image, the identity provider's clients and roles, public origins, the lock that names each image once, and the seed of Hub's control plane |
| Hub's control plane | The live installation catalog: identity providers, clients, tenants, roles and grants, repository registrations, groups and assignments, MCP request destinations, Computer settings and handbook, which factory template to use, soft caps and base branch. PostgreSQL holds the active revision; the installation's file seeds only an empty installation, and changes go through the live administrative route |
| Hub's tables | Registrations, instances, selections, watches and Computers |
| OpenShell | Runtime inventory: workspaces, sandboxes, templates, providers and their credentials, policies as admitted |
| Lore | Repositories, revisions and the server's own settings, which the installation supplies |

Secrets never enter Git or images; private installation state stays with the operator.
Bioma's installation records its selections and its differences from the template in
its own repository, and reusable fixes go to the template first.

## Principles

### One owner for each decision

Every feature preserves the authority assigned to each decision. An App, CLI,
agent, background job or integration may present the same result in different
ways. Each follows the same owner's contract for that decision, including
selection, permissions, freshness and failure. Calling an approved API for
one purpose gives it no authority over another. For example, permission to
read a file says nothing about whether its contents are active.

A cache, index, fallback or convenience view must obey the same limits. When
the owner cannot answer, expose that gap and keep independent work usable.
An explicitly supported historical read can establish what happened then.
It cannot establish what is available now. Extend a missing capability at
its owner. A component design cannot grant itself another component's role.

Apply the [feature review](AGENTS.md#feature-review) before changing a design
and the [qualification checks](QUALIFICATION_CHECKLIST.md#checks-for-every-feature)
before claiming the feature works.

### Platform conventions

- **Hub MCP comes first for daily work.** People and agents discover and use
  platform capabilities through Hub. Servers own their tools, permissions, skills
  and Apps. A terminal shortcut for a platform action calls the same tool with
  the same caller. The CLI also handles local files, native Lore working trees
  and automation. An operator can run the installation's own planner and applier
  even when Hub is unavailable. The installer decides which steps it can perform
  with the operator's credentials.
- **Native first.** OpenShell, Lore and Kubernetes keep every job they already do:
  lifecycle, restarts, credential custody, policy, scheduling and source semantics.
  Veoveo adds only the source-to-workload mapping and its application semantics, in the
  existing Hub process; there is no separate factory service, broker, scheduler, CI
  system, watchdog or startup orchestrator.
- **Forks are small and recorded.** Where a verified gap needs a change in Lore,
  OpenShell, OpenCode, rmcp or bevy_3d_tiles, the VeoveoAI fork carries the smallest coherent patch
  on top of upstream, kept up to date with it, with the upstream revision and patches
  recorded beside the pin. Nothing goes upstream by default: contributing a patch is a
  specific decision the owner makes.
  Unsupported enforcement fails closed.
- **No gate the function does not require.** Every check that can stop a person must be
  required by the function; Lore's grants and OpenShell's sandbox model are the only
  authorities over source and execution.
- **Nothing falls back silently.** A selected instance that is missing or failing is
  reported, never replaced by another branch.
- **Development data is disposable.** Breaking changes reset application state instead
  of migrating it; source and trusted installation configuration are what an
  installation is rebuilt from.
- **No Python in the build or the infrastructure.** Builds, checks, installation
  tooling and the configuration an installation is rebuilt from are Rust, or plain
  shell where a few lines suffice. Python is used only where Python is the point: a
  server written in Python, a service whose upstream is Python (the Embedding
  runtime's model stack), and throwaway scripts for testing.

## Where Each Topic Is Designed

| Topic | Design |
|---|---|
| Placement: K3s, OpenShell's Kubernetes driver, workspaces | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#placement) |
| The `veoveo` command line for Hub, native Lore working trees, the factory and installer access | [CLI](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md) |
| Operator access to OpenShell, cluster readiness and disk capacity | [installer diagnostics](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#checking-operator-access-and-capacity) |
| Authenticated transport from a standalone client to private Lore | [Hub transport](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#native-transport-through-the-public-origin), [CLI transport](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md#native-transport-through-hub) |
| Images, their pins, and how Lore and the SDK CLI reach workloads | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#images) |
| Identity providers, clients, roles and Lore server settings | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#identity) |
| PostgreSQL, object storage and Lore storage as deployed | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#storage) |
| Network policies, provider profiles and trust roots | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#policies-and-providers) |
| Public host and tunnel routes | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#public-ingress) |
| Factory infrastructure: base policy, log store, builder, registry | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#factory) |
| Computer image, template, policy and OpenCode configuration | [installation](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#computers) |
| Database kernel, schemas and roles, data-environment databases | [core database](https://github.com/VeoveoAI/veoveo-core/blob/main/docs/DATABASE.md) |
| Names, identifiers and formats | [core conventions](https://github.com/VeoveoAI/veoveo-core/blob/main/docs/CONVENTIONS.md), [MCP conventions](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/docs/CONVENTIONS.md) |
| Durable Tasks, audit and usage | [Tasks](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/task/DESIGN.md), [audit](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/audit/DESIGN.md), [usage](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/usage/DESIGN.md) |
| Hosting a server, Task work, calls to other servers | [SDK](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md) |
| Server registration protocol | [SDK registration](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/registration/DESIGN.md), [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#server-registration) |
| Authorization: roles, servers' declarations and their MCP extensions, forwarded identity, calls between servers, groups | [overview](#authorization), [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#authorization), [SDK registration](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/registration/DESIGN.md#authorization), [installation roles](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#identity), [groups](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#groups-and-sharing) |
| Browser sign-in, sessions and Hub tokens | [Hub token and session authority](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/auth/DESIGN.md) |
| Cryptography: the profile, TLS, token signing, audit seals, certificate authorities | [overview](#cryptography), [SDK](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md), [Hub tokens](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/auth/DESIGN.md), [audit](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/audit/DESIGN.md), [installation trust roots](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/DESIGN.md#policies-and-providers), [OpenShell](https://github.com/VeoveoAI/OpenShell/blob/main/crates/openshell-crypto/CRYPTO.md) |
| Lore credentials and repository creation | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#native-contributed-credential-lifecycle) |
| Selection and routing | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#execution-composition-and-deployment-identity) |
| Factory sandboxes and data environments | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#factory-sandboxes) |
| Linked repositories and their runners | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories) |
| The MCP Apps host, the bridge and servers' app origins | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#apps-host), [SDK Apps](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/apps/DESIGN.md) |
| Previews, the content domain, its tokens and viewers | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#content-domain) |
| Public routes of instances and the providers a branch requests | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#public-routes), [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#factory-sandboxes) |
| A server repository's factory layout | [MCP template](https://github.com/VeoveoAI/veoveo-template-mcp-rust/blob/main/crates/veoveo-template-mcp-rust/DESIGN.md#factory) |
| Agent tools for status, logs, selection and watching | [console](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md) |
| Actors, Tasks, Usage and Overview | [Console Apps](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md#actors-tasks-usage-and-overview), [Hub browser reads](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#browser-operational-views), [Task ownership and routing](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/state/task_routes/DESIGN.md) |
| Administrative access to the VictoriaLogs explorer | [Console Logs App](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md#installation-logs-app) |
| Audit views, reader authorization and partition receipts | [Console](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md), [Hub audit readers](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/bin/hub/admin/console/audit/DESIGN.md) |
| Computers: entry, versions, collection, keep-on, browser access, programs of a version | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#computer-versions) |
| n8n workflow repositories, execution access, the Overview App, private editing and the Assistant | [n8n](https://github.com/VeoveoAI/veoveo-mcp-n8n/blob/main/crates/veoveo-mcp-n8n/DESIGN.md) |
| Live control-plane changes | [Hub](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#live-native-destinations-and-computer-defaults) |
| Artifact storage, sharing, transfers and previews | [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md) |
| Media runs and providers | [Media](https://github.com/VeoveoAI/veoveo-mcp-media/blob/main/crates/veoveo-mcp-media/DESIGN.md) |
| Knowledge search over each participating server's records under its own read rule | [SDK](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#knowledge), [installation skill](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/computer/skills/knowledge/SKILL.md) |
| Live MCP capabilities, contracts and a record's directed relationships | [Hub catalog](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#live-catalog), [entry points in Simulation Runs](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#simulation-runs-app) |
| Metrics bound to native evidence and pinned definitions | [SDK metric role](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#metric-role), [Hub projection](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#upstream-transport), [Sim metric implementation](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#delivery-metrics) |
| Opting a domain into discovery, resolving versioned OKF concepts and reviewing proposed changes | [Publishers and evidence](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md), [Ontology App](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md#ontology-app), [shared MCP roles](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#concept-resolution-and-relationship-traversal) |
| Scope identities, pinned imports and composition of world definitions | [Core ontology](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/ontology/DESIGN.md) |
| Ontology descriptions and relationships backed by readable records | [SDK contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#ontology), [Hub projection](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#upstream-transport), [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md#ontology), [Sim](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#run-descriptions), [Time](https://github.com/VeoveoAI/veoveo-mcp-time/blob/main/crates/veoveo-mcp-time/DESIGN.md#event-meaning), [installation skill](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/computer/skills/knowledge/SKILL.md#check-what-a-record-means) |
| Rhai script contexts, validator discovery and host-specific effects | [Runtime profiles and admission](https://github.com/VeoveoAI/veoveo-core/blob/main/platform/rhai/DESIGN.md), [SDK contract](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#rhai), [Hub projection](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#upstream-transport), [Sim](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#rhai-context-discovery), [Earth](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md#rhai-context-discovery) |
| Embedding contract and runtime | [Embedding](https://github.com/VeoveoAI/veoveo-mcp-embedding/blob/main/crates/veoveo-mcp-embedding/DESIGN.md), [runtime](https://github.com/VeoveoAI/veoveo-runtime-embedding/blob/main/DESIGN.md) |
| Time | [Time](https://github.com/VeoveoAI/veoveo-mcp-time/blob/main/crates/veoveo-mcp-time/DESIGN.md) |
| USD stages, renders and the viewer | [USD](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md) |
| Simulation scenario and model inputs, tick-linked decisions, cancellation and retained results | [Simulation server](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#bevy-and-nexus-delivery-runs), [caller-bound Lore reads](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#files-from-lore) |
| Thumbnails and the confinement of what draws them | [Thumb](https://github.com/VeoveoAI/veoveo-mcp-thumb/blob/main/crates/veoveo-mcp-thumb/DESIGN.md) |
| The globe, its controls and coordinates, Map Tiles forwarding and its key | [Earth](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md) |
| The look of Apps and their gallery | [Hub UI](https://github.com/VeoveoAI/veoveo-hub-ui/blob/main/DESIGN.md) |
| Seeing what happened in Lore repositories, and their gallery | [Repo](https://github.com/VeoveoAI/veoveo-mcp-repo/blob/main/crates/veoveo-mcp-repo/DESIGN.md) |
| veoveo.ai, the whitepaper, its figures and its printing | [website](https://github.com/VeoveoAI/veoveo-website/blob/main/DESIGN.md) |

What is next is in the [plan](PLAN.md), what is proven in the
[qualification checklist](QUALIFICATION_CHECKLIST.md), and what was learned, including
what not to repeat, in the [learnings](LEARNINGS.md).
