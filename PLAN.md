# Plan

What is next and what is open. The design is in [ARCHITECTURE.md](ARCHITECTURE.md)
and the `DESIGN.md` files it maps; what is proven is in the
[qualification checklist](QUALIFICATION_CHECKLIST.md); learnings, and what not to
repeat, are in [LEARNINGS.md](LEARNINGS.md).

Delivered work leaves this plan: its design is in its owner's `DESIGN.md`. Sections keep
their numbers, which the checklist cites.

## 31. Shared routing and the Logs and Audit Apps

This is the current goal. Finish the routing work first, then open the installation's
logs and audit records from the Hub with the existing sign-in.
See [checks I17–I23](QUALIFICATION_CHECKLIST.md#i-apps-and-server-surfaces).

- [ ] Have Media send providers the callback URL for the deployment that owns the
      operation. Verify signed delivery through Hub before removing the dedicated
      ingress rule. Keep status checks an explicit installation choice.
- [ ] Serve the sandbox proxy only at its own origin. Account for any registration
      still claiming the former n8n editor origin. Keep the editor in the Computer.
- [ ] Let the caller supply the aircraft model in Earth's embedded example.
- [ ] Open the native VictoriaLogs explorer as a Console App. Require a separate
      administrative permission for discovery and every read. Retain the existing
      per-instance logs tool and its narrower access.
- [ ] Give Audit its own Console App. Browse authorized Hub partitions with view
      receipts, filters and pagination. Keep the ledger in PostgreSQL. Offer a link
      to related container logs only to people with permission to read them.
- [ ] Verify both Apps on the installation, including the results for an ordinary
      member, an expired view and a session whose grant was withdrawn.

## 5. Daily use

Daily work with OpenCode, a Computer and Lore runs without interruption.

- [ ] A credential refresh keeps open connections (checklist B22): a day of supervisor
      logs from Computers, services and factory instances in which no refresh fails
      closed and no connection is closed as stale.

## 7. Comprehensive manual Hub verification

Checked contracts for the Hub's complete operations: the admitted caller, the
destination, the committed state, and recovery under concurrent updates, retries and
failures. The platform's typed MCP extension contracts, `ai.veoveo/authorization` and
`ai.veoveo/registration`, are the shared foundation. The work is paused until Rust
translation to Lean supports the Hub's code. The
[proof coverage map](https://github.com/VeoveoAI/veoveo-hub/blob/main/proofs/README.md)
holds the invariants, assumptions and remaining obligations.

When it resumes:

- [ ] Requalify the retained proofs against the current Hub and SDK source. A proof
      applies to the source it was made on.
- [ ] The SDK–Hub extension-contract chain (`HUB-CONTRACT-01`): native parsing,
      declaration generation and validation, serialization and typed dispatch.
- [ ] Sessions and tokens: exact family lookup, verified claims, caller freshness, the
      concurrent refresh lifecycle, issuer and verifier continuity, and the
      repository-grant producer.
- [ ] Registration: removal and the wider lifecycle, complete responses and their
      post-commit effects, and SQL refinement.
- [ ] Routing and discovery: server-wide cache invalidation, listener and cursor
      freshness, recipient composition and native SDK equivalence.
- [ ] Factory and Computers: first allocation, membership effects, cross-replica
      reconciliation, the outer timeout scheduler, browser and custody composition, and
      native cancellation, readiness and storage.
- [ ] Compose the contracts into broader request and lifecycle guarantees.

A model-only proof is labelled as such until its correspondence to the code is
justified. Proofs assume PostgreSQL's actual isolation and locking, and do not verify
PostgreSQL, cryptography, Lore or OpenShell. They stay manual: no CI gate, proof service
or runtime rule.

## 11. AI security controls (NIST AI RMF)

A company configures what its agents reach, which credentials they use and which tools
they call at which risk, and keeps a signed record of all of it. Most controls are native
to OpenShell and the Hub. This section qualifies them in an installation and closes the
gaps configuration cannot. Checklist section H proves each item.

OpenShell's native controls, configured by the installation:

- [ ] Supervisor middleware: a content guard on the Computer's model endpoint (H1).
- [ ] Gateway interceptors: an approved policy on every new sandbox, and provider or
      policy changes that break the installation's rules refused (H2).
- [ ] Policy prover: a boundary policy in the installation, with the Computer and
      factory policies checked against it (H3).
- [ ] Sandbox OCSF export into the destination of the Hub's audit export (H4).

Veoveo's own controls:

- [ ] Audit sealing and export qualified on the deployment: core and Hub (H5, H6).
- [ ] Audit records written in a branch's data environment are sealed and read with the
      Hub's audit: core and Hub (H7).
- [ ] A role removed in the identity provider reaches a live Hub session (H8). A refresh
      keeps the sign-in's roles for the session's seven days, because the Hub holds no
      refresh token from the provider. An administrator can end a person's sessions at
      once.
- [ ] Authentication on the local registry (H9). Network policies keep factory build
      steps away from it; any other workload the cluster admits to it can push.
- [ ] A crosswalk to NIST AI RMF 1.0, NIST AI 600-1 and NIST SP 800-53 Rev. 5, each row
      citing its checklist item.

OpenShell upstream, as the fork's smallest coherent patches:

- [ ] MCP rules that match a tool's arguments (H10).
- [ ] Response middleware on a model's streamed response, once measured whether it counts
      as partial (H11).

The decisions this section raises are under Open.

## 13. MCP Apps, server surfaces and n8n

The Hub is the installation's MCP Apps host, following MCP Apps `2026-01-26`, and routes
the HTTP a server declares besides MCP. Checklist section I.

- [ ] Connecting a service: consent in the browser, the refresh material in OpenShell's
      custody, the provider attached to the instance (I10).
- [ ] An app's direct URL opened signed out: sign-in, then the app (I1).

### Caller-scoped skill discovery

- [x] Implement a reusable caller-scoped Skills provider in the SDK. A server
      checks source grants when listing a skill, returning its manifest and
      reading its files. Separate packages can use the same authored name.
      [SDK implementation](https://github.com/VeoveoAI/veoveo-hub-sdk/commit/ed2a4f420b88c1eef89ed3b2fc7f730efcb48316)
- [x] Honor the provider's cache lifetime across Hub aggregation and pagination.
      Qualify the next request after a source-side revocation through a local Hub,
      including same-session reads, paged results and delegated calls.
      [Hub implementation](https://github.com/VeoveoAI/veoveo-hub/commit/31ecbff3f69411280ed8a769a31a5f7051726a10)
- [x] Qualify independently published vehicle guidance in an isolated installation.
      Two native repository owners published the same authored skill name. A
      signed caller lost discovery and exact reads for one package after its
      owner revoked access, and retained reads of the other package in the same
      session. A caller outside both repositories saw neither. The stock CLI
      also listed the two guides, verified their manifests and nested files, and
      repeated those checks after one grant was revoked and restored. A separate
      signed-in person verified both grants, revocation, and restoration in one
      open session. Both fixture owners removed the temporary shares and verified
      their original owner-only access. See checklist K9.
- [x] Deploy the qualified Hub to the reference installation. The running image
      matches the declared digest, the service is ready, and the native
      installer finds no outstanding Hub change. [Hub revision](https://github.com/VeoveoAI/veoveo-hub/commit/77930e53a0c87b9f29dd208a49c7c58a9b2ad4a0)
- [x] Publish the updated SDK CLI in the reference Computer template. An owner
      restarted their Computer, reached the new version, and listed installed
      skills using the mounted CLI. [SDK revision](https://github.com/VeoveoAI/veoveo-hub-sdk/commit/ed2a4f420b88c1eef89ed3b2fc7f730efcb48316)
- [x] From a signed-in Computer on the reference installation, `skills` listed
      28 entries, including one authorized private package. `skill` returned its
      matching manifest, and both `read` results matched the files at the pinned
      repository revision.
- [ ] Repeat discovery and file reads after removing a reference reader's source
      grant. Verify another guide remains readable and restore the grant.

## 14. n8n: private editing in the Computer, team workflows through Lore links

Each person edits in an n8n in their own Computer. Team workflows live in team
repositories linked into the one n8n repository, and the factory runs a runner for each
environment and link. Checklist section J.

- [ ] Preview runners for other branches, on request.

The lock-downs of n8n's node types and run permission are under Later.

## 18. USD: a viewer and agent tools from `bevy_openusd`

People open USD scenes and any other file in the Hub, and agents inspect and render the
same scenes, from one Rust codebase that runs as WASM in the browser and natively on the
GPU. Untrusted files run only on the installation's content domain. Checklist section M.

- [ ] The USD viewer: the chameleon's `Camo` camouflage, scrubbing skinned animation
      faster than 10 frames a second, and its browser memory (about 1.7 GB of WASM).
- [ ] Measure on the deployment: a real Lore token sent straight to `RevisionTree` for
      another repository is refused; an App's cookie at a real app origin never reaches
      the content domain; a share link's preview ends at its expiry.
- [ ] Previews checked in browsers other than Chrome.

## 19. Galleries: seeing what is there

The browser Apps are galleries with thumbnails, each piece in its lane: Thumb makes
pictures, Repo lists Lore, `veoveo-hub-ui` draws the browser, and each server adapts its
own items.

- [ ] Add thumbnails for DWG drawings and for loose USD stages stored as Artifacts.
- [ ] Coming back from `/view/` keeps the gallery's place.
- [x] Show USD scene metadata before pictures. Batch visible thumbnail checks, prioritize
      the open preview and measure cache reuse after reauthorizing every source (M26).
- [x] Measure and shorten the wait for the last visible cached thumbnail on scroll
      and reload. Recheck current access to every contributing repository before
      returning a picture (M31).
- [x] Give gallery previews a stable browser address and restore selection, scroll,
      focus and filters through Back and Forward (M27).
- [x] Show composed USD assets with their authored covers or rendered roots. Keep
      layers searchable by path and link to the pinned repository folder (M28).
- [x] Qualify model, image, document, video and audio previews at both sizes, including
      textured OBJ, multi-file glTF, bound robot portraits and Artifact USDZ (M29).
- [x] Generate one real 3D object with Media, commit its exact Artifact bytes to private
      Lore, read them at the committed revision and browse its two thumbnails (M30).
      Reuse the same object for subsequent checks.
- [ ] Server-to-Hub requests appear to go out by the public name, far slower than the
      gateway's service route. Confirm, and route them inside the cluster.

## 21. Simulation: missions, matches and review

[Simulation with Bevy and Nexus](#29-simulation-with-bevy-and-nexus)
covers the current run, authoring and review contracts. Future work extends those
contracts to composed scenes, team-owned robot packages and shared matches.

An authorized team runs its compatible robot and controller through ordinary Tasks.
A reviewer follows any run to its sources, recording, native history and outcome.
A deployed match with a compiled-in model proves only that model's behavior.
Game development and new training wait until the contract work is done.

### Contracts

- [ ] Check the shared reviewer in a signed-in browser. Verify the participants,
      scene, authored mission-event selection and playback. Then run the
      model-driven acceptance for that workflow.
- [ ] Find why caller-bound Lore file reads sometimes fail during admission, before a
      Task is returned, and during saved-run stage previews.
- [ ] Find why a signed OpenCode session did not register the Simulation tools.
- [ ] Find why one mixed-project scenario read returned only one participant.

### Operator checks

- [ ] In a signed-in browser, start the mission from Hub home, monitor and cancel it
      in the App, and reopen successful, failed and cancelled runs.
- [ ] Verify that a physically interrupted hosted run has a playable partial recording
      and a measured stop time.

### Execution and presentation

- [ ] The physics input reader freezes and authorizes a selected stage's contributing
      mounts, such as a private team layer, for execution as well as review. Then the
      private layer's owner completes a physical run.
- [ ] Training admission reads only the selected model's and mission's files.
- [ ] Visible in-simulation tag cues, Pillars occlusion and game-only recovery feedback.
- [ ] An MCP tool result rendered inline by an external host.

### Deferred

- King of the Hill, four robots per team in one physics world. Both teams compete for a
  visible fixed hill for 45 simulated seconds. A team alone on the hill earns control
  time. A contested or empty hill earns neither team time. The most control time wins,
  and equal totals draw. Occupancy comes from the simulated chassis positions. The
  recording needs an establishing shot, a close view of a contested play, team colors,
  a score and a clock. Team decisions and scoring intervals stay inspectable. The
  prototype fields two four-wheel Ackermann cars and two differential-drive robots per
  team, reusing an existing RC model and steering controller.
- For a new chassis, import a compatible pretrained locomotion policy with its source
  and digest, and check it in an ordinary walking simulation before a match.
- Go2W controllers drift on zero command. When a mission needs Go2W, evaluate the
  wheel-speed-penalty weights with the 15-second walk and the 12 cm paired hold.

## 23. Documents: the text inside files, searched in passages that cite their source

Proposed, not approved. Media stores OCR and transcription text, but nothing makes a
file's text searchable: Artifact indexes a file by its name and metadata only, and by
design parses no file. Retrieval belongs to a server. Generation stays with the agent
that holds the person's tools, OpenCode or n8n's Assistant: it searches, reads passages
and answers citing them. No server calls a chat model to answer.

Proposed decisions:

1. **One server owns document text.** `veoveo-mcp-document`, slug `document`, a factory
   server from the Rust template. Its records are documents, one per source artifact a
   person ingested, with each page's text and the passages cut from it, in one
   collection, `document.passages`, under the knowledge contract. It keeps no copy of the
   file and indexes no other server's records.
2. **A document is read by the person who ingested it, while they can still read the
   source.** Search asks for 20 hits, reads each distinct source through Artifact as the
   caller, eight at a time, drops hits whose source is no longer readable and keeps the
   caller's limit. Revoking, labelling or deleting the source hides its passages at once.
3. **Free text is extracted; models read the rest.** Extraction runs in a confined
   process on Thumb's pattern (Landlock, no network, one job folder): text, Markdown and
   JSON as they are, PDFs page by page with `pdftotext`, office files through LibreOffice
   to PDF. A page without a text layer is listed as needing OCR, with its picture stored
   as a derived artifact that carries the source's labels and is kept 7 days. OCR and
   transcription run as the person: through `media__run` as a child Task, under a
   Documents tool that carries the `billed` risk, or on models Documents runs itself.
   Their outputs are ingested as renditions of the source's pages or recording.
4. **Passages never cross a page.** The monorepo's `structure-v1` chunker is ported, with
   page boundaries as sections. Passages start at 1,600 characters with 200 of overlap.
   Each embedded item (name, heading path, passage) is at most 7 KiB, so eight fit one
   Embedding request. A document holds at most 2,000 pages and 8 MiB of text.
5. **Addresses.** `document://documents{?cursor}`, `document://documents/{document_id}`,
   and under it `pages/{page}` and `passages/{passage_id}`. A citation is the source's
   address with a fragment: `#page=3` ([RFC 8118](https://www.rfc-editor.org/rfc/rfc8118)),
   or `#t=12.5,30` ([Media Fragments](https://www.w3.org/TR/media-frags/)) once a
   transcript carries times.
6. **Tools.** `ingest`, a Task that extracts, writes pages and passages in one
   transaction and embeds them as the person; ingesting again replaces the pages it
   names. `delete`, and the contract's `search_knowledge`. Declared uses: Artifact's read
   and upload, and Embedding's; never Media's.
7. **Retrieval is measured before it is tuned.** A fixed corpus with judged questions.
   Recall at 10 and mean reciprocal rank for words, vectors and both fused, for passages
   of 800, 1,600 and 3,200 characters, with and without the name and heading.
8. **A skill, `read-documents`.** Ingest; when pages need OCR, state the cost and ask;
   ingest the outputs; search; read the passage and its page; cite it.

Work, each design change in its owner's `DESIGN.md` first:

- [ ] Documents' `DESIGN.md` from these decisions; the repository from the template, on
      the SDK revision its providers pin.
- [ ] Free text, the chunker, the read rule and source check, the tools and resources;
      component tests against PostgreSQL with pgvector and a fake Embedder.
- [ ] Served by the factory, with pgvector in the instance's database.
- [ ] Deployed probes: a phrase on a PDF's page 7 found as a passage citing `#page=7`; a
      second person's document hidden once the share is revoked; a deleted source's
      passages hidden; ingest and search times.
- [ ] The evaluation (decision 7), and the settings fixed from it.
- [ ] Text that costs: page pictures, renditions, the skill's OCR and transcription
      steps; probes with a two-page scan and a short recording.
- [ ] Model-driven acceptance in OpenCode, last: an invoice's due date answered from an
      ingested PDF, with its page.

Open, for the owner:

- Reading: the ingester alone, or everyone who can read the source, whose searches can
  then come back short.
- Recordings: the current transcription model returns no times, so a transcript passage
  cites the whole recording until a model that returns segments is measured, or
  Documents cuts a recording into windows.

## 26. The website moves to veoveo-website

veoveo.ai is published from [veoveo-website](https://github.com/VeoveoAI/veoveo-website).

- [ ] Make the repository public, and replace the monolith's `apps/website` with a pointer
      to it, when the owner decides.

## 27. Post-quantum: the NSA's six actions

Veoveo moves to the [cryptography profile](ARCHITECTURE.md#cryptography) through the six
actions of the NSA's advisory
[PP-26-4956](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF),
in that order. Each change is written in its owner's `DESIGN.md` first. Checklist section
P proves each item. The reference installation runs the profile.

- [x] **1. Inventory.** Every connection, signature and certificate is listed by job and
      owner. The findings:
  - TLS is X25519 only, through ring, in every Veoveo binary and in Lore, and every
    stack allows TLS 1.2.
  - Ed25519 signs Hub, Lore, Apps, forwarded and OpenShell tokens, server registrations
    and audit seals.
  - Internal certificate authorities are on P-256 and Ed25519, valid until 4096 and
    never rotated.
  - The public origin's edge certificate chains through a P-256 CA.
- [x] **2. TLS 1.3 on the profile.**
  - Veoveo's binaries (done):
    - every one installs the SDK's `tls::install()`;
    - sqlx, and Artifact's S3 client, use aws-lc-rs.
  - The forks (done):
    - Lore drops its aws-lc ban and installs the profile;
    - OpenShell's `openshell-crypto` sets the groups and TLS 1.3.
  - The installation (done, the reference installation included):
    - PostgreSQL sets `ssl_min_protocol_version`, `ssl_groups` and `ssl_tls13_ciphers`;
    - cloudflared runs `--post-quantum`;
    - K3s serves TLS 1.3 only;
    - the edge's minimum is TLS 1.3 (done for the reference installation: a per-hostname
      setting, which the zone's Advanced Certificate Manager allows, so the zone's other
      sites keep their own minimum).
- [x] **3. Certificate authorities on P-384,** with an expiry and rotation: OpenShell's
      gateway, egress and sandbox CAs, PostgreSQL, SeaweedFS, Lore and K3s, in OpenShell,
      the template's recipes and the reference installation.
- [ ] **K3s's chain drops its earlier P-256 intermediate.** The reference installation's
      K3s authorities were rotated in place, and the rotation cross-signs, so the API
      server's chain still carries the old intermediate. A rotation without
      cross-signing removes it; it invalidates K3s's tokens, so it needs a window.
- [x] **The public origin's chain passes through no P-256 CA by 1 February 2027.** Chrome
      stops trusting P-256 CA keys on 15 March 2027
      ([Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/)).
      The reference installation's names carry an advanced certificate from Let's
      Encrypt, P-384 from the leaf to ISRG Root X2, which Cloudflare renews.
- [x] **4. ML-DSA-87 signatures,** through core's `veoveo-jose`, the one ML-DSA-87 JWS
      implementation every Rust component shares:
  - Hub, Lore, Apps, forwarded and OpenShell tokens (done);
  - server registration keys (done);
  - audit seals, on a SHA-384 Merkle chain (done);
  - OpenShell's SSH host keys move to P-384 (done).
- [ ] **5. Only the profile.**
  - Hub and OpenShell accept the RSA family, ES384 and ML-DSA-87 from identity
    providers (done).
  - `/view/` tokens use HMAC-SHA-384, and refresh envelopes use AES-256-GCM (done).
  - Keycloak's realm keys are ES384 (done in the template).
  - Vendors are asked the
    [post-quantum questions](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors):
    Microsoft for Entra's RSA-2048, and the providers that detection finds below ML-KEM.
- [ ] **6. Detection.** The egress proxy logs the negotiated group of every outside
      connection (done: each connection's record carries both legs' version and group).
      On the reference installation nobody can read that record yet (checklist P8): the
      gateway's log stream carries the proxy's short form without the groups, the
      supervisor writes no OCSF JSON file even with `ocsf_json_enabled`, and VictoriaLogs
      does not collect personal workspaces. The record has to reach a store an operator
      queries. The outside endpoints below ML-KEM-1024 are listed here, each with its
      owner and path forward. Known before detection runs:
  - GitHub (`github.com`, its API, `codeload.github.com` and `ghcr.io`) accepts only
    X25519 and P-256, with no ML-KEM and no P-384. OpenShell's egress proxy and
    credential refresh offer those two after the profile, so Computers keep Git and
    Cargo access over a classical exchange. Owner: GitHub; path: the vendor questions.
  - Inside the installation, where an end cannot take the profile:
    - sqlx builds its own TLS configuration, so PostgreSQL connections negotiate
      `X25519MLKEM768` until sqlx accepts a provider;
    - Artifact's S3 client takes AWS-LC's defaults, which prefer `X25519MLKEM768`;
    - Go programs (K3s, SeaweedFS, cloudflared) keep Go's TLS defaults, which none of
      them exposes: as servers they accept X25519 or P-256 alone and choose AES-128-GCM
      when a client offers it. Owner: each project; path: a setting for groups and
      suites, or Go's;
    - K3s generates its own leaf keys on P-256 under its P-384 authorities, until K3s
      lets the key type be chosen;
    - Cloudflare's edge offers no `MLKEM1024` and still accepts X25519 alone; browsers
      and clients that offer the hybrid get `X25519MLKEM768`. Owner: Cloudflare.
    - SSH between OpenShell's gateway and a sandbox exchanges keys with
      `mlkem768x25519-sha256`, the only post-quantum exchange OpenSSH and russh share.
- [ ] **Digests Veoveo chooses move to SHA-384** wherever no protocol fixes SHA-256:
      list the remaining SHA-256 uses in Veoveo's code and OpenShell's classified
      exceptions, then move each or record the protocol that fixes it.
- [ ] **Each certificate authority moves to ML-DSA-87** once every client of it verifies
      ML-DSA. rustls-webpki keeps ML-DSA behind an unstable feature, and the egress CA is
      trusted by any program in a sandbox.
- [x] **Roll out to the reference installation.** It reset application state, so the
      factory's servers were pushed to Lore again.
- [ ] **Requalify the gallery checks M26–M30** on the new stack; they passed on the
      earlier one.

## 28. Earth: tiles from several providers

The globe draws the tiles of several providers at once, from a configuration in which
Google is one provider, and a scene adds tilesets read as each viewer. Each source's cache
headers decide how long its tiles are kept. The design is
[Earth's tile providers](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md#tile-providers),
on Earth's `tile-providers` branch until the code merges with it.

- [x] Design: providers, the ground, forwarding with conditional requests, a scene's
      tilesets, and caching by each source's headers.
- [ ] The tile crate's fork:
  - one budget of kept tiles across every tileset;
  - every file a tileset names resolved and mapped by the host;
  - its content store off for a tileset the host asks.
- [ ] The server:
  - the providers' configuration, with `google` and `static` kinds;
  - `/tiles/{provider}/…` passing conditional requests and 304;
  - `/tiles/` and `/tilesets/{url}/{name}`.
- [ ] The globe and the scene:
  - the ground from `tiles` or the default;
  - a scene entity's `tileset`, in Rhai too;
  - `open_view`'s `tiles`.
- [ ] Qualify a second provider beside Google, and a scene's tileset from a repository,
      on the reference installation.
- [ ] Cut one provider's tiles away where another's replace them.

## 29. Simulation with Bevy and Nexus

Bevy and Nexus are the implementation on public `veoveo-mcp-sim` Git
`main`, with the same `sim` service identity and `sim__run` entry point.
The existing Sim repository's native Lore `main` serves Bevy and Nexus by default.
Signed-in users managed runs through
[Axionomy's TimelineTree](#manage-simulation-runs-with-axionomys-timelinetree).
The [Sim design](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md#bevy-and-nexus-delivery-runs)
describes its run, package and observation contracts. The
[tick-hook and live playback revision](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/c98c8e29b613d88ea0fe8f9a4c5dac7897f2c4d2)
passed the repository Docker check on both builders. The subsequent
[integrated feature revision](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/4562eefdf56ae1b9b35df3ffe88bd90c8500e038)
passed both repository checks. The revision with the
[native TimelineTree, run family and move controls](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/b581acc22e47adc8ecbe626e020d58f50dbd1005)
passed the repository Docker check on macOS and Linux. The
[retained run family update](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/a0da75436fb3411e595ab7287becb3157aafb673)
also passed on both builders. On the isolated deployment, opening the parent
identified one rerun and two forks. Both fork origins reopened at their recorded
points on the parent. The [Projects inspection and delivery guide revision](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/bc6b08ff4743a9099d4b6b3070ae744a46c2988c)
passed both repository checks before promotion. A fresh native Lore readback
matched the canonical Git tree, including executable modes. Signed Factory
status verified that the default serves the published native revision.

Canonical Git `main` uses one `server` executable for normal startup and
Factory. The hosted service and contract clients use the same Nexus run schema
through the Hub SDK. The hosted catalog exposes the delivery guide and
caller-scoped package guides. The release
passed the macOS and Linux Docker checks. A fresh native checkout matched the
release files and modes, and signed Factory status confirmed the exact
revision serving on native `main`. The signed tools catalog exposed the Nexus
run contract. A new signed Task completed its pinned scenario in
29 seconds. The owner reopened the retained result and selected the first
delivery in the browser. The TimelineTree showed the west rover's native
receipt at tick 309 and the run ended at tick 348. The signed Computer
listed the delivery guide, fetched the matching manifest through
`skills/get`, and read the exact Markdown and Rhai context. The reference
Computer also listed and read an authorized private publisher package. Its
reader-revocation check remains open (K9).

The reference installation uses one shared Factory template. A sparse memory
override gives Sim `main` a 16 GiB ceiling. The default stays at 8 GiB, with a
four-CPU limit and zero CPU and memory requests for both. The installation
readback verified the live override and the shared template. A controlled cold
build in the pinned Factory image succeeded with an empty Cargo home and target
directory under the 16 GiB ceiling.

A signed owner started the pinned two-rover scenario with the installed Hub CLI on
the default service. The run retained a 106,496-byte native snapshot and deliveries at
ticks 309 and 348. The owner reopened its report and selected tick 309 in the native
TimelineTree. The view showed one cargo consumed and one delivery credited.

After the App action fix passed both repository checks and reached native `main`,
the owner launched the pinned scenario through Projects and reopened its retained
report in the browser. From that report the owner started a rerun and forked at
tick 309 with the authored east detour. The rerun reopened at tick zero. The fork's
native receipt consumed one route permit at tick 310, when the trajectories first
diverged. In the browser comparison, the east rover was 0.567 metres from the
parent's recorded pose at tick 348.

The [first-run view correction](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/d8b49b4a79bf933ca24b2cf898249bc8e7f87cf5)
is applied and serving on native Lore `main`. The component tests launched by
URL with no marked project or retained report and followed an empty filtered
page's cursor to the first report. Recent runs gives separate feedback when
earlier pages exist, when the collection is exhausted, and when a read fails.
The signed App on the default showed 13 readable reports, the URL launcher and
the selected native TimelineTree. The [Simulation qualification](#29-simulation-with-bevy-and-nexus)
also covers a signed first run and both browser replays.

The longer Live Dispatch scenario let the owner reopen the successful parent from a
fresh Recent runs view. Both rovers delivered at ticks 1918 and 2072. On a fresh view
of that parent, the signed App showed the rerun and root fork advancing over a shared
0.624-second interval. The owner opened both live links and then their distinct
completed reports. In a separate physical fork, the signed App observed ticks 64
and 142 before Apply, then acknowledged the authored east reroute at tick 163.
The owner reopened that failed Task and used **Retry report publication** to
retain its stopped evidence without starting another simulation. The Task
remained failed and its report showed completed physics. Reopening the exact
TimelineTree point showed one route permit consumed at tick 163. West delivered
at tick 1918 in both runs. East delivered at tick 2072 in the parent and tick
2434 in the acted fork.

The owner downloaded that fork's recording through signed Artifact access.
Its size and SHA-256 matched the stopped invocation. The local Bevy replay
systems rendered tick 163 and final delivery tick 2434 from those exact
bytes in an app-owned Metal target. Both vehicle poses and delivery labels
matched the recording.

The owner reopened the reference parent and acted fork and read both original
recordings through Artifact. At the shared tick 2072, stock Earth WebGPU held
both recordings at the same camera and geographic anchor over synthetic terrain.
The parent showed east delivered while the fork showed east still in transit,
0.413 metres from the parent's pose. Both frames are available from the
reference installation's signed owner-only Artifact viewer.

The signed Sim web App opened a retained delivery in Bevy at the selected tick.
The owner orbited, zoomed, sought the start, played, paused and returned to
the first delivery. The TimelineTree’s **Run again** action ran the same
scenario in the browser and retained a separate report. Both browser runs
delivered at ticks 414 and 471.
A background run of the street example completed with both delivery receipts.
In the signed Earth viewer, the two simple bodies appeared on the street at
the start and at both deliveries with ordinary terrain occlusion. Refined
map tiles, the seek control and the next delivery control worked together.

The [Husky example](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/examples/nexus-husky/README.md)
passed a separate native GPU test. Both rovers delivered and all eight
wheels rotated relative to their chassis. A signed background run on the
reference installation produced deliveries at ticks 352 and 417. The owner
opened the last delivery from the TimelineTree in both Bevy viewers. Sim
loaded the chassis and wheel meshes with their published digests. Earth
showed both Huskies on the road over real tiles at both delivery ticks with
normal terrain occlusion.

The signed owner reopened tick 414 in both Bevy viewers from a separate
retained browser rerun of the same Husky example. Both viewer responses
matched the signed recording byte for byte, with the same 729,226-byte
length and SHA-256. Each paused inspector matched all 16 sampled GLB link
poses to the recording, covering the base and front-left wheel of each
rover at ticks 120, 121, 414 and 471. Between ticks 120 and 121, the
front-left wheel rotated 9.770° on the east rover and 7.963° on the west
rover relative to each chassis. The native TimelineTree showed west
delivery at tick 414 and east at tick 471. Earth showed the rovers on the
road with normal depth testing. The lowest points of the front-left wheel
meshes were 21–218 mm above loaded tile ray hits across the samples, with
21 mm at the west rover’s delivery and 139 mm at the east rover’s
delivery.

A signed detour replay confirmed both rovers’ horizontal placement on the
street over real 3D tiles with normal occlusion at ticks 0, 414, 1087 and
1200. West delivered at 414. East came closest to its detour target at
1087 and missed the delivery. Across 32 readings from all eight tires,
the lowest mesh points ranged from 37 mm below to 282 mm above the loaded
map triangles. A separate model measurement found that the wheel mesh’s
sampled support radius exceeded its collision cylinder by 12.2–12.7 mm.

A separate signed Husky detour fork delivered west at tick 421 and east
at 570. Both Bevy viewers read the same 571-frame recording and exact
chassis and wheel meshes. Each inspector matched all 50 propagated link
poses at ticks 0, 120, 121, 421 and 570, covering both chassis and all
eight wheels. The measured rotation of each wheel relative to its chassis
agreed with the recording between ticks 120 and 121. Earth showed tread,
hubs and painted body panels on real street tiles with normal depth.
Across both deliveries, the lowest wheel mesh points were 31–150 mm above
the sampled tiles.

In Sim, **Focus** framed each rover separately at tick 421. Orbit and zoom
left the held tick unchanged. The camera kept following the east rover
as the owner sought to tick 120, played and paused at tick 132. **Reset
view** restored the full course at tick 570.

In signed Earth replay at tick 254, the owner focused each Husky on refined
street tiles at normal depth. Orbit and zoom kept the held tick. West focus
persisted through seek, play, pause and **Next delivery**. Escape released
focus to **Free camera**, and **All vehicles** restored the overview.

A signed Background street run with the detailed Husky chassis delivered east
at tick 350 and west at 421. Both Bevy web viewers loaded the same
653,909-byte recording and matching meshes. Each verified all 50 link poses at
ticks 0, 120, 121, 350 and 421 and all eight chassis-relative wheel rotations
from 120 to 121, with 49 trusted selection changes after the initial reading.
Both closeups showed deck fasteners, ribbed inserts, the sensor band, treads
and hubs. On a separate signed Earth replay, the road shadow disappeared in
through-terrain mode and returned with normal depth. Background runs before
and after the chassis update matched all 422 recorded frames, including
measured poses and linear velocities, and the delivery ticks and economic
effects matched.

At each rover’s delivery, the lowest wheel mesh points were 31–186 mm above
the loaded Earth tiles and −3.8 to +0.3 mm relative to the flat Sim floor.
Earlier normal-depth Earth samples measured 186–295 mm above the tiles at
tick zero, 52–186 mm at 350 and 31–187 mm at 421.

Earth’s signed replay inspector shows the lowest mesh and collider points
against Sim ground and loaded map tiles side by side. At held ticks 350
and 351, all six front-left wheel readings against Sim ground agreed
with the Sim viewer within 0.3 mm. The same geometry stood 52–177 mm
above the loaded tiles. Refresh and seek updated the held readings, and
playback cleared them. Geographic calibration and physical tire support remain
open.

The signed browser test reopened the 652,072-byte recording in the deployed
Earth viewer with both Huskies visible on real street tiles in normal depth
and route guides off. The test switched **Show routes** on at held tick 351.
The tick and both rounded chassis poses stayed the same. **Next delivery**
moved to tick 420 with the guides still on. The test then turned them off.
Terrain alignment remains open.

A separate isolated native solver run with the same input bytes completed
421 steps, with east delivering at tick 351 and west at 421. Each of the
eight wheels registered a positive upward normal impulse on the flat
collider during the run. At their own delivery snapshots, three east
wheels and two west wheels registered positive impulses.

The geographic Husky approach uses two lane-centre elevation profiles tapered
into an authored level apron. Signed Browser and Background roots recorded the
same 18 × 10 grid and initial chassis poses. Both delivered east at tick 360.
West delivered at 421 in Browser and 420 in Background, with native receipts
for both deliveries in each run. In the isolated Metal test, all eight wheels
registered positive upward normal impulses during the run. Each front-left
wheel registered zero positive upward impulses in the 12 final-substep samples
ending at its own delivery. The instrumented and stock runs matched all
422 recorded frames.

For each graded recording, both Bevy viewers matched all 50 sampled link poses
and all eight wheel rotation increments from tick 120 to 121. At the delivery
ticks, with ordinary depth testing, the lowest tire mesh points ranged from
−53 to +53 mm relative to the loaded Earth tiles in Browser and −54 to +49 mm
in Background. The maximum absolute gap across both runs was 54 mm.

In signed Sim replay, **Inspect vehicle** showed whole-collider vertical
clearance for every link of the held rover. At east delivery tick 360 in both
placements, the front-right wheel read +2.5 mm at its lowest point and −0.2 mm
for the whole cylinder. The front-left cylinder read +2.2 mm. All 16 displayed
wheel clearances at the east and west deliveries were within 0.046 mm of the
independent geometric bounds at 0.1 mm display precision. Seeking, changing
links, closing inspection or resuming playback cleared stale readings.
Tire load and alignment to Earth tiles and surveyed terrain remain open.

An isolated native test used an independently authored synthetic 25 × 15
elevation grid as its only ground, with 672 triangles and a 60 mm rise. All
eight wheels registered positive upward normal impulses on raised triangles.
Their peak lifts while supported ranged from 60.4 to 62.1 mm above their
respective settled flat baselines, and all eight returned to level ground.
Native receipts recorded the east delivery at tick 359 and the west delivery
at 415.

Two signed root runs in deployed Sim used the same synthetic Rhai course
with a 25 × 15 elevation grid, a 60 mm rise and a level apron. Native
receipts matched the retained deliveries. The browser run retained 418
frames and delivered east at tick 359 and west at 417. The Background
run retained 416 frames and delivered east at 361 and west at 415. Each
delivery differed by two ticks between placements. Across the eight
wheel centres, peak height over local X 3.5–4.5 m exceeded each wheel’s
median height in its final 12 samples by 60.1–62.0 mm in the browser and
59.8–64.5 mm in Background. For each run, Sim’s Bevy replay matched all
20 sampled mesh transforms, covering five links per rover at its crest and
arrival. Continuous tire support, cross-device equivalence and geographic
calibration remain open.

Earth uses the updated recording contract and requires a geographic
anchor. It returned HTTP 422 with code `local_frame` for the authorized
browser recording of the synthetic course. In a separate geographic
street replay at tick 365, Earth loaded real tiles with normal depth.
The front-left wheel meshes stood 160 mm above the loaded tile surface
for the east rover and 100 mm for the west rover.

A signed Sim browser check offered both **Replay in 3D** and **Replay in
Earth** on the historical street report at tick 350. At ticks 359 and 361,
the local Browser and Background reports offered **Replay in 3D** as their
only replay action.
All three offered **Open pose recording**. A new signed local Background
Task showed six advancing observations from tick 11 through 363 with
**Watch live in 3D** as its only live-view action. On completion, Runs
entered the new report’s loading state and then showed that report without
showing the previous street report’s actions again.

The same signed owner read both Husky revisions' recordings, admitted
chassis and shared wheels through Sim and Earth. After those reads,
both origins refused each run's request for the other run's valid chassis.
Sim returned a generic 403 and Earth an empty 404. The responses used
private `no-store`, and the admitted chassis was readable immediately
after each refusal. In a deployed replay of the browser fork at the west
delivery (tick 420), both signed Bevy viewers served the same 875,760-byte
recording and matching chassis and wheel meshes. Six signed-out requests
for those resources returned HTTP 401.

In an isolated signed Background run through Sim MCP, the Task owner read
the pinned Husky mesh before model access was withdrawn and after it was
restored. During withdrawal, new model and mesh reads failed. The owner
continued observing and rerouting the existing Task. A separate publisher
could read the model and saw the control tool in its catalog. Sim refused
that caller's stream, mesh and reroute requests. The only recorded commands
were the owner's reroutes at effective ticks 4 and 38. The delivery was at
tick 960. In a separate retained run, Sim also refused the completed Task's
mesh to a model publisher with source access and runs-read permission.

With the scenario readable and model access withdrawn, isolated signed Sim
MCP refused Background **Run again** and a native tick-zero fork before
returning a Task handle. With Browser execution enabled, Sim refused the
Browser rerun, native tick-zero fork and direct scenario URL request at model
setup before returning a Task handle. The parent, run family and checked
Recent runs stayed unchanged. The deployed replay checks below also
exercise source withdrawal for an owned recording.

Earth uses Hub's [explicit full application entry](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/src/apps/DESIGN.md).
Isolated signed Hub tests verified bookmarks at ticks 0 and 350. Withdrawing
view permission blocked cached replay and live requests before forwarding.
Restoring access let both requests through in the same sessions. Isolated
Chrome exercised replay and live return with the full Apps host and synthetic
run data and destinations.

In the signed Sim TimelineTree, **Replay in Earth** at tick 350 opened the
deployed globe directly and added one history entry with zero launcher
requests. Earth showed both Husky rovers with verified chassis and wheel
meshes on refined street tiles with ordinary depth testing. One Back restored
the selected delivery, and **Start** and selecting the delivery again worked.
One signed Catalog click likewise opened Earth directly and showed a settled
globe on real tiles in one document.

On the isolated deployment, a signed probe observed the rover at tick 8, applied an Earth MCP
reroute at tick 12 and received the same acknowledgement when it retried the
command ID. Stock Earth WebGPU on synthetic geographic tiles and local Bevy's
offscreen Metal renderer both showed ticks 12 and 214 from the same retained
recording. It retained the original route acknowledgement and the native
receipt for delivery at tick 214. A fresh native process returned that full
receipt from the retained store, refused a changed tick and pose, and left
the native head and facts unchanged. The deployed live control check below
used the full-page Earth viewer.

A physical test in the Linux factory image applied caller and script reroutes on the same tick for
different vehicles and gave the caller precedence when both addressed one vehicle.
In a signed hosted run, the first rover's committed delivery triggered a Rhai
reroute for the second rover at the next tick. The recording also identified
the final hook action that could not take effect after the run ended.

In a signed Browser run on the flat Husky course, the west delivery at
tick 253 scheduled a Rhai reroute for the east rover to X 8 m and Z −1.5 m
at tick 254. A browser **Fork and apply** at the west receipt matched all
254 frames through tick 253 and inherited that receipt. At tick 254 the native detour spent one
route permit and superseded the Rhai request, changing east's target to
X 10.25 m at the same Z. East delivered at tick 570 in the child and 351 in
the unchanged parent.

In the signed Runs App, **Compare with parent** showed both decisions at
the shared end, tick 351, and jumped to the first difference at tick 254.
Both viewers matched the child recording at 351. At 254, Bevy 3D opened
the parent and Earth opened the child with their exact recordings and
meshes. Earth showed refined tiles at normal depth. Each replay added one
entry without a launcher. One Back from each viewer restored the shared
tick 254, the child's selected west delivery at tick 253 and both native
Timeline links. Opening the child's move showed the detour receipt and
the one route permit it consumed. A copied link restored both selections.
Reload preserved a seek to tick zero, and after
**Hide comparison** it kept the child delivery selected with the panel closed.

On the graded Husky course, signed Background and Browser parents recorded
west at tick 250. Rhai rerouted east to X 8 m at tick 251, and east delivered
at 360 in both. A same-location **Fork and apply** at the west receipt in
each placement preserved all 251 frames and inherited that receipt. The
detour spent one route permit, superseded the Rhai request and applied
X 10.25 m at tick 251, when each child first diverged from its parent.
East delivered at 447 in Background and 448 in Browser. Both parents
stayed unchanged.
On this course, Browser runs using `on_delivery` matched all 361 parent and
449 fork frames from their respective `on_tick` runs. They kept up to 12 steps
in flight and waited for the measurements at ticks 250 and 251 before issuing
later steps. In one comparison, the time from click to visible result fell
from 106.874 s to 34.514 s for the parent and from 105.438 s to 37.695 s for
the fork.

On the same graded course, signed Background and Browser runs used
**Fork at this point** at the west receipt at tick 250. Each child applied its
own Rhai command once at tick 251 for the same target as its parent, X 8 m
and Z −1.5 m. Each matched all 361 frames of its same-location parent,
inherited the west receipt and recorded east at a new native point at
tick 360. Both parents stayed unchanged. The Background comparison showed
no measured separation at either tick and reopened at tick 251 with the
inherited west receipt selected.

Write each implementation change in its owner's design first.

### The contract for a run

- A caller starts a finite Veoveo Task through Hub. Accept any HTTP(S) URL for scenario
  source or data. Follow Earth's Rhai `fetch(url)` behavior for URLs read by a script.
  Only the Hub origin receives the caller's Hub credential. The origin decides access
  and OpenShell enforces network policy. A URL served by Hub can resolve to a Lore file
  transparently. Record the digest of the bytes used. Keep credentials and signed URLs
  out of reports. [Earth fetch contract](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md#editing-a-scene)
- Bevy owns the fixed clock, Nexus advances the physical state, and Rhai configures
  the scenario and reacts to events. Axionomy owns economic facts, including cargo,
  capacity and delivery. Tie each accepted exchange and receipt to its run, event and
  physics tick. Qualify an optional Rhai tick hook that can observe a particular
  entity's delivery and schedule a reroute. Exercise a simultaneous external
  command and verify the recorded effective tick for each applied change.
  Artifact retains recordings and results.
- Sim publishes live observations and controls for other MCP servers and Apps. An App
  uses its own bridge. Its server declares the Sim permissions it uses and calls
  through Hub for the person. Use MCP resource subscriptions to signal a change and
  resource reads for current state. Identify the run, entity, frame and sampled tick.
  A viewer joining late or reconnecting can resume from the latest observation.
  A recorder can account for every requested sample or identify a gap. Report when a
  command took effect or why it was refused. [SDK calls between servers](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#calls-to-other-servers)
- Viewers choose their own presentation and cadence. A local Bevy viewer draws in
  metres. A geographic scenario supplies a WGS84 anchor for Earth. Both viewers can
  follow the same live run or seek its retained recording. Moving a camera, pausing
  playback or disconnecting leaves the simulation clock under Sim's control.
  The interactive Bevy viewer in the signed web App is the primary replay.
  One action opens it at the selected tick. Desktop use and media exports are
  optional.
- Independent runs can advance concurrently. Each has its own commands, tick, model
  state, Axionomy history, Task cancellation and outputs. Measure active runs, bodies
  per run and observers per run separately. The Nexus candidate admits two GPU runs
  per process by default and can be configured for one to four. Measure throughput
  at each load before choosing an installation setting. Evaluate Nexus's batched
  rigid worlds for compatible workloads.

### Choose where the simulation runs

The [Sim implementation](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/3d5eea7393f29eb0a636413035b1cb2d00af57d4)
offers the same choice when starting from Projects, a scenario URL or the
TimelineTree. It applies to new runs, reruns, forks and forks with an action.
The [browser measurement update](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/6a85d815d587e61b1de992841e066f26d1e05536)
passed both repository builds. In the signed Projects App the owner ran
the Husky example in the browser. Sim received 472 consecutive measurements
including the initial pose and retained the completed report. West delivered
at tick 414 and east at 471. A browser rerun matched both delivery ticks.
The owner forked that rerun at the west receipt. Sim verified every retained
frame through tick 414. The child kept the west receipt and recorded a
separate east exchange at tick 471.

A second browser fork at the same point applied the east detour at tick 415.
East first diverged at that tick and was 1.13 m from its parent position at
tick 471. West followed the parent track throughout their common interval.
The detour child reached the 1,200-tick limit with only the west delivery.
The parent report and native snapshot digests stayed unchanged.

Two browser reruns from the same parent matched both rovers’ recorded
XYZ root positions across all 472 frames. The background rerun had a
different execution compatibility ID and delivered in the opposite order.
Across 418 shared frames, the largest root position differences between
browser and background were 19.9 cm for the east rover and 3.5 cm for the
west rover.

With the corrected street Husky model, a signed **Fork at this point**
continued in Background from the east delivery at tick 350. All 351
frames through that tick and the next 71 frames matched the parent with
unchanged controls. The child inherited the east receipt and recorded
its own west receipt at tick 421. The parent stayed unchanged. On a separate
street parent, a browser **Run again** kept up to 12 steps with unchanged
controls in flight. Compared with an earlier browser run of that course,
the first-to-final measurement interval fell from 70.76 to 8.92 seconds. All
421 recorded frames matched in chassis and link poses, and both runs recorded
east at 351 and west at 420 with matching economic effects. A fork of the
faster rerun stayed in the browser and
reconstructed from tick zero. All 352 frames through the east delivery
and 69 subsequent frames matched with unchanged controls. It inherited
the east receipt and recorded a new native west point and receipt at tick
420. The browser parent stayed unchanged.

Signed street Husky reruns rerouted the west rover to local X 4.5 m and
Z 1.5 m through Earth at tick 21 in the browser and through Sim MCP at
tick 34 in Background. West delivered at 254 in both. **Fork and apply**
at that receipt stayed in each parent's execution location. Each child
matched its parent's 255 complete frames through tick 254 and inherited
the west reroute and receipt. Both first differed at tick 255, when each
east detour spent one route permit. The east delivery moved from 351 to
572 in the browser and from 350 to 569 in Background. Both parents
stayed unchanged.

Independent signed street Husky reruns used the same pinned inputs with no
reroutes. With matching build and device profile within each pair, the browser
pair matched all 421 frames and the Background pair matched all 422. The
comparisons covered both root poses, their velocities and all ten link
transforms. The delivery receipts matched within each pair at distinct native
points. Across execution locations on the same source release, tick zero matched and
the first difference was at tick 1. Across shared ticks 0–420, peak position
separation was 8.19 mm for roots and 9.54 mm for links. Browser receipts
recorded east at tick 351 and west at 420. Background receipts recorded east at
350 and west at 421.

Signed reruns and plain forks on the authored elevation grid matched their
respective parents under unchanged controls. All 421 Background frames and all
422 Browser frames matched, including both chassis poses and velocities and
all ten link transforms. Each fork reconstructed through the east delivery at
tick 360, inherited its receipt and posted a distinct west receipt at tick 420
in Background or tick 421 in Browser. The ground grid and delivery effects
matched each parent, which stayed unchanged.

Opening the pinned Husky scenario while signed in showed the filename and
source host without starting a Task, opening a report or inspecting the
scenario. An optional **Inspect vehicles** click verified the authorized
steering gains of 2.7 and 2.4 per second. On a separate visit, one
**Run Nexus scenario** click with **In this browser** started an independent
run with no parent. The browser executor completed 420 measured WebGPU steps
and Sim retained 421 frames. Native receipts recorded east at tick 351 and
west at 420. Both Bevy viewers opened directly at the east delivery and one
Back from each restored the same selected exchange. The account already had
retained runs and the service was GPU-capable. The Background run with those
inputs delivered east at 350 and west at 421.

- **Run in browser** runs Bevy's fixed clock, the vehicle controllers and
  Nexus physics in WebAssembly on the person's WebGPU device. It must work with a
  GPU-free Sim service. Explain that the executing tab must stay open. A
  separate observer can disconnect without ending the run.
- **Run in background** submits the run to Sim's hosted executor. It keeps
  running after all browser tabs close. Show when that executor lacks a
  suitable device and distinguish this from a busy executor. Never switch
  the selected location silently.

Sim now serves separate **Waiting for a server GPU slot** and
**Background device unavailable** states. When no world was started, an
authorized caller can choose **Run again in browser** on the retained
failure report to start from the pinned inputs at tick zero. App component
checks covered the distinction in both Task views and the retry action.
Three signed Background reruns from one retained street parent completed
with distinct reports. While two Tasks advanced across overlapping
observation intervals, the third showed **Waiting for a server GPU slot**
in both its original and newly reopened Task views. It later showed
advancing ticks and completed.

Use the existing finite Sim Task, current caller grants, source digests,
bounded vehicle packages, Rhai rules, live observation and control, native
Axionomy history and Artifact retention for both choices. Identify the
execution location in live and retained results. Treat observations from
the browser as caller-supplied measurements. Sim owns the economic history
and its receipts. Viewing a recording confers no right to run the model.

Choose the execution location at launch and keep it fixed for that run.
A fork at the initial point can use either location if the initial frames
match exactly. After the first physics step, a fork requires the original
execution location, a matching solver build and device profile, and exact
reconstruction of the recorded prefix. Use **Run again** to start from tick
zero on a different device.

### Manage simulation runs with Axionomy's TimelineTree

The Simulation App must expose Axionomy Studio's native `TimelineTree` from a
Bevy/Nexus run and its retained report. A person can select a point, inspect
its exchange, receipt and changed accounts, and open the interactive browser
Bevy replay held at the associated physics tick with one action. A physical run
that reaches its tick limit without a
delivery still has an initial state and a recording to inspect. Sim owns the
connection between a Task, its Axionomy history and its physics recording.
Other viewers can follow that same run and tick through Hub.

For one signed Background run, `inspect_timeline` returned a `timelineUri`
for the selected west delivery at tick 250 and for the recorded east delivery
at tick 360. Both reads matched the retained snapshot and native exchanges.
The Sim web replay at tick 250 loaded the same recording byte for byte, and one
Back returned to the selected delivery.

The tree is also where a person reruns a scenario, forks at a selected point
and acts on a running simulation. A rerun starts a new Task from the original
inputs and rechecks access to their pinned bytes. A fork starts a child Task
at the selected point's physical state, preserves the parent's history and
recording, and records the parent Task, native point and physics tick. The
person can issue a control such as a reroute, see its effective tick or
refusal, and compare the original and child trajectories, exchanges and
receipts. At a selected point, a scenario that offers economic moves uses
Axionomy's native move assessment and **Apply** interaction. The child
retains the accepted exchange and its receipt. For a move that drives a
vehicle, Sim records the corresponding control and the tick when it took
effect. A physical delivery still requires the measured arrival. Viewing
history, starting a Task and controlling a run each use their existing
authority. Following a parent or child link rechecks access to that run.
From the parent, the person can find their reruns and forks again after
reopening the App, including children still running. Label each rerun and
fork before the person opens it, even when both have finished with the same
scenario name and outcome. A fork shows its starting tick and lets the person
select that point on the parent's TimelineTree or open the child. A rerun
starts at tick zero. Only show runs the caller can discover through the platform.

Controller tests show **Run again** and eligible forks for the owner of a
matching retained Task. **Choose a move** also requires control permission.
A reader with run permission can use **Run again with URL** to supply a URL
for the same inputs. Opening the form or acting on a stale selection submits
no Task. In an isolated signed test with stock services and synthetic Browser
measurements, both callers read the shared report and native TimelineTree.
Sim reported Task input reuse only to the owner. The test withdrew report,
snapshot and recording access separately. With only the parent report grant,
a reader supplied a separate URL with matching inputs and started a private
Browser rerun at tick zero. The test replayed its new native receipt. The
original owner could neither discover nor read the child. The parent stayed
unchanged, and the reader kept access to the child after the parent grant was
withdrawn. Sim refused fourteen rerun and fork requests before Task creation,
including reruns in both placements with mismatched inputs or after report
access was withdrawn. The three original Artifact ACLs returned to empty.
Signed Home and hosted App reads showed each caller’s own account label.

A separate isolated signed Background test used stock Sim and Artifact on
NVIDIA Vulkan to settle a neutral two-link assembly that started inside the
delivery radius. The owner ran it first, then a reader with only the parent
report grant supplied a matching URL for a private rerun. Each run recorded 14
frames and one native receipt at tick 13, which the test replayed. The parent
stayed unchanged and the original grants were restored.

In the deployed App, the owner ran the graded Browser course again in
Background with matching inputs and an identical initial frame. Sim and Earth
both reopened the west exchange at tick 250, and one Back from each restored
the selection. A separate signed reader could inspect a shared report in
each placement. Sim omitted Task input reuse for that reader. The reader
rerun and fork admission checks used isolated signed services.

For a first run, the Nexus Projects view can inspect a pinned scenario using
the same caller-authorized vehicle listing an agent uses. Selecting a project
does not start a run. A reader can inspect its entities, model names and
effective properties. Starting the simulation requires the run permission.

The Nexus server's MCP instructions point agents to the embedded
[`run-delivery` guide](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/skills/run-delivery/SKILL.md).
It covers starting from a scenario
URL, finding the physics tick at a selected point, applying a move to an
advancing child, and reopening the family through Hub. On the isolated
installation a signed caller listed the guide, obtained its manifest and
read the matching Markdown through Hub. Team-published model guides use
their publishers' existing grants.

Qualify physical continuation against an uninterrupted run. A native economic
point identifies the exchange history. To resume physics, Sim must also restore
or reconstruct the physical world, vehicle module state and script state at the
chosen tick. Keep recorded playback, economic exploration and physically
executed child results identifiable in the UI.

### Downstream vehicle authors and Rhai hosts

Teams own their Rust vehicle models, parameters, controllers and regression scenes.
The proposed Sim interface lets an author build a vehicle from bodies, colliders,
joints and actuators, then compute forces, torques or motor targets at a fixed step.
Specify units, coordinate frames, supported observations and when inputs take effect.
A team publishes its Rust dynamics crate as a sandboxed module implementing Sim's
versioned interface. The scenario names the published module by URL. Load separate
vehicles into the same world, isolate their module state, and measure execution cost
as the fleet grows. The team chooses its source layout and package name.

The published ground-vehicle interface lets the package set chassis dimensions
and mass and compute traction and yaw torque. The host supplies the ground,
chassis collider and fixed cargo joint. The ABI 2 interface on Sim `main`
accepts a URDF assembly and wheel-motor bindings from the package itself. In a
local physical run, an authored warehouse cart with a passive caster towed its
trailer through a turn and delivered when the measured cargo link reached the
destination. A run with idle motors produced no receipt. A signed hosted run
then used both interfaces together under independent publisher grants. An
external reroute took effect at the recorded tick. The rover and the cart's
cargo each produced one Axionomy receipt, and an outside caller was refused
the Task and its recording. A fresh native process reopened the retained Axionomy
store and recovered both original receipts. It rejected the cart chassis pose
when supplied in place of the delivered cargo link. Verify the articulated
recording in both viewers.
Earth's browser Wasm builds with the same articulated Sim contract.
Its native server tests cover the authorized Rhai context and its omission from
an ungranted caller's resource list. Earth WebGPU on synthetic geographic tiles
and local Bevy Metal rendered the same retained mixed recording at the rover
delivery on tick 299 and the cart cargo delivery on tick 551. Bevy verified all
nine articulated link transforms against the recording.

Make the published module self-describing. Its versioned descriptor supplies a
model name and version, a description, configurable properties with types, units,
defaults and bounds, supported controls and observations, and documentation and
optional skill references. Inspect the descriptor without executing vehicle code.
Rhai and MCP expose the same description. A script can inspect a model URL before
spawning it; a caller can list the models declared by a selected scenario before
running it. Register models in the caller's scenario context. Keep private model
names out of shared tool descriptions. Read referenced documentation or skills
under their own source grants. Publish team-authored vehicle skills through
[caller-scoped skill discovery](#caller-scoped-skill-discovery).

A scenario repository may link to a vehicle repository or a directory inside it.
Read each selected module through Hub as the caller, pin the bytes used for that
run and apply the same admission on a cache hit. A factory deployment of Sim serves
many scenarios. Put the vehicle links in the scenario repository so adding a
vehicle leaves the service deployment alone. A reader of the parent tree can see a
link name. Keep scenarios that name sensitive vehicles within their intended audience
and use separate target repositories when vehicle audiences differ.

Pilot an optional MCP discovery convention, provisionally `ai.veoveo/rhai`, with Earth
scene editing and Sim scenario setup. A script-taking tool's namespaced `_meta` links
to an ordinary resource describing its actual Rhai context. Generate types and
signatures from the registered engine. Describe entry points, namespaces, import
resolution, available effects such as `fetch`, and an optional validation tool.
Validation reports compilation, entry-point checks and source positions without
editing a scene or starting a run. Each server owns its bindings and permissions.
Use the pilot to decide which parts belong in the SDK. The existing
[knowledge extension](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#knowledge)
provides a precedent for discovery through Hub.

The [SDK candidate](https://github.com/VeoveoAI/veoveo-hub-sdk/commit/8c9e3dbff2a8ecc2dda53217d63cd2813480208a)
lets a server link a tool to its own fixed resource under a namespaced MCP
extension. The caller must have access to both. A routed Hub test exercised
two callers who could use the same linked tool. Both saw and read its guide.
Only the caller with the additional permission saw and read the restricted
resource. On the isolated deployment, a signed caller discovered the typed
context link on the script-taking tool of each host, read both contexts and
ran their advertised validators. Both located a syntax error. Sim also checked
hook arity. A caller with only administrative read access saw neither host's
tools or contexts, and Hub refused direct context reads and validation calls.
A signed service with write access alone discovered Sim's run tool and its
scenario URL input. Hub omitted the context link and validator from discovery
and refused a direct context read. At the time of that probe, Earth required
globe view for both scene editing and context discovery. The same service saw
neither Earth tool nor context, and Hub refused its direct context read.

Earth now requires the unbilled write permission `earth.scene.edit` for
`edit_scene`. The Rhai context and `validate_scene_script` still require
`earth.globe.view`. The edit tool's context link requires both permissions.
Signed readback confirmed the reference tenant's viewer role grants only
`earth.globe.view` as billed read access to signed-in people in that tenant.
An isolated test used the same Hub and Earth revisions as the reference
deployment with two signed OAuth service callers. The view-only caller read
the context and ran the validator. Hub refused its edit. The edit-only caller
discovered the edit tool without its context link. Hub refused direct context
reads and validation. The editor added an entity, confirmed the scene
contained one entity, then removed it.

### Requests from downstream users

Nexus is an independent Bevy physics project. Propose a Nexus change only when a
standalone Bevy program can explain, exercise and test it. Vehicle packaging, Rhai
hosts, MCP contracts and viewer cooperation are downstream responsibilities.

| Original request | Topic | Disposition |
|---|---|---|
| Nexus 1 | Tick-stamped commands | Start with the existing velocity and motor setters. Define force accumulation, duration, late commands and missing or despawned entities. Check the measured response. |
| Nexus 2 | Bulk observations | Keep exact single requests. Add opt-in pose and velocity observations for selected bodies. Benchmark 5,000 bodies per tick on native GPU and browser WebGPU, including readback bytes, throughput and latency. |
| Nexus 3 | Vehicle dynamics | Sim owns the interface. Prove it with an independently authored ground rover. Other civilian vehicle families can supply their own models and reference scenes. |
| Nexus 4 | Geographic scale | An isolated native test verified rigid contact on a synthetic elevation-derived triangle mesh. Curvature, gravity and centimetre-level local precision over 400 km remain open across region boundaries. |
| Nexus 5 | Batched scene queries | Define the workload before promising 10,000 rays per tick. Compare rays against a CPU reference and qualify swept shapes separately. |
| Nexus 6 | Repeatability and checkpoints | [Signed street Husky reruns](#choose-where-the-simulation-runs) matched every recorded frame within each pair on the same build and device profile. Unrecorded state and cross-device repeatability remain open. Prove checkpoint continuation against an uninterrupted run before offering physical resume. |
| Nexus 7 | Native headless execution | Qualify the Bevy adapter with no window or surface. Compare tick-matched observations with a windowed run. |
| Nexus 8 | Typed Rhai setup | Bind spawning and scheduled commands in Sim first. Keep dynamics in Rust. Revisit reusable bindings when another consumer demonstrates the same need. |
| Earth 1 | Rhai discovery and validation | List and validate the functions available in each context, including scene edits and cameras. |
| Earth 2 | Larger live and replay scenes | Benchmark 5,000 entities at 1–10 poses per second each. Measure frame time, memory and seek latency. The 256-entity cap applies to the shared channel. Embedded scene input already bypasses it. |
| Earth 3 | Geographic frames | Reuse Earth's anchors, conversions and floating origin. Check that a stationary physical body holds its geographic position across a camera rebase. Add shift notification only if the resource's ordering is insufficient. |
| Earth 4 | Picks for the host | Expose the picked entity and displayed time so a host can identify the run and tick, including during paused replay. |
| Axionomy 1 | External events and time | Associate a run-scoped event identity and host tick with a durable point and receipt. Recover the original receipt after retry or restart, reject conflicting reuse and allow ordered events at the same tick. |
| Axionomy 2 | Rhai interoperability | Exercise a composed engine, qualified names, generated signatures and an import from a pinned package. Remove the requesting host's conflicting `no_module` feature. A package import and a data fetch have different semantics. |
| Axionomy 3 | External trials | A request/result asset covers one outcome on a timeline. Run trials in Sim, preserve seeded random draws by named event across branches, and compare recorded endpoints with Axionomy. Native experiment arms for externally run trials remain an open requirement. |

### First qualification and cutover

- [x] On a deployment without a GPU, start a new simulation from the signed
      App. Measure actual browser Nexus dispatches, readbacks and advancing
      ticks. Observe and control the run from another App. Verify the
      retained trajectory, delivery tick, receipt and execution location.
      Test missing browser WebGPU and unavailable background execution.
      On the deployed service, a signed browser rerun matched all 471 step
      requests to their measurements. The browser trace counted 32,499
      direct and 7,536 indirect submitted rigid-body dispatch calls and
      942 completed solver readbacks totalling 1,522,272 bytes. Timing used
      the browser clock. Both the executor and a separate observer reached
      tick 471. A signed read verified the 472 retained frames and the native
      delivery receipts at ticks 414 and 471.
      A signed test hid the WebGPU API from one executor. The browser
      sent one `deviceUnavailable` message, requested no Wasm or glue and
      sent no measurements. The browser explained how to start a new
      background run. The failed report contained no physical result or
      recording, and no background run was started in its place.
      A signed CLI submitted the private Husky scenario to Background
      through an isolated Hub. Linux Sim had no GPU device or software
      GPU driver. Two signed `tasks/get` reads of the same
      Task showed it failed with `mission_failed` and `deviceUnavailable`
      and returned no result. Both named the same report and matched the
      native Sim run through observation metadata. Two signed Sim status
      reads confirmed the failure. The 1,237-byte retained report belonged
      to the caller and contained no physical outcome, recording or native
      snapshot.
      Stopped observations were empty and Timeline inspection refused the
      missing snapshot. On one release with server accelerators hidden, a
      signed Browser run completed 353 WebGPU steps and 706 readbacks. An
      Earth reroute took effect at tick 44. Both live viewers matched the
      retained terminal frames, and signed readback verified the native
      delivery receipts at ticks 321 and 353. On the corrected deployment
      with no accelerator device nodes, a separate signed Browser run
      completed 360 steps and 360 validated WebGPU readbacks. All 361
      recorded frames matched the earlier Browser run of the same scenario.
      Native delivery exchanges matched at ticks 250 and 360, with the
      east target changing at 251.
      Background returned `deviceUnavailable`, with empty observations, no
      snapshot or recording and a refused Timeline read. A separate fixture
      hid `navigator.gpu` in one executor. It sent one `deviceUnavailable`
      message before any world, Wasm load or measurements. Signed readback
      confirmed the same refusal, empty observations and no physical result,
      native snapshot or recording. The Timeline read was refused.
- [x] Start a background run, close the launching tab, then find the same
      advancing Task and its completed report. Exercise concurrent browser
      and background runs, cancellation and loss of the executing tab.
      After the background run’s launching tab closed, paired observations
      advanced from ticks 147 to 152 in the browser run and 69 to 129 in the
      background run.
      After the browser executor closed, its observer last showed tick 156.
      The signed failure report recorded a disconnect while awaiting the step
      measurement at tick 157, with no mission result or recording. The
      background run continued and completed. Its observer last showed
      tick 416. The retained report and native TimelineTree both record east
      delivery at tick 352 and west at the final tick, 417.
      In another advancing pair, one **Cancel** click in the background Task’s
      Sim App produced a signed cancelled status without an initial report
      link. Its observer last showed tick 155. A later signed listing found
      its retained report with zero deliveries and a 246,052-byte recording
      through tick 155. The browser run continued to signed completion with
      a retained report. Its observer last showed tick 470.
- [x] In each location, rerun, fork at a selected point and fork with an
      action. Compare the prefix, effective tick, receipt and unchanged
      parent. Reject an incompatible continuation without starting over.
      Refuse a second executor, unauthorized or revoked reads, and invalid
      or stale browser observations. Verify a client cannot supply receipts.
      At ticks 350 and 351, the signed App disabled forks to the other
      execution location. Both signed requests were refused before Task
      creation. A separate background fork with an incompatible continuation
      retained a **Fork refused** report with **Run again** guidance and no
      physical outcome or recording. After a build change, a signed Browser
      fork at tick 351 refused continuation before world initialization or
      measurement and retained no child physical outputs or receipts. A
      deliberate Browser rerun from zero matched all 421 original frames
      and issued new receipts at 351 and 420. The parent stayed unchanged.
      For a signed Browser fork at tick 250 on the same build and hardware,
      the test changed only the requested WebGPU workgroup storage limit.
      WebGPU granted 19,904 bytes instead of 32,768. Sim retained
      `incompatibleContinuation` before opening a world or accepting
      measurements. The child had no physical result, recording, snapshot
      or receipt. The parent stayed unchanged, and **Open parent run**
      returned to its selected native point at tick 250.
      At the initial native point of a browser run, **Fork and apply**
      started a background child. Its frame zero matched both chassis and
      all ten links exactly. The authorized
      east detour took effect at tick 1 and its receipt consumed one route
      permit. The west rover delivered at tick 421 and the east rover at 570.
      The parent report, snapshot, recording and receipts stayed unchanged.
      A signed **Fork and apply** from the street Background run into the
      browser at tick zero matched the parent’s first frame exactly and
      left the parent unchanged. Its tick-1 detour spent one route permit.
      The browser completed 570 steps with 571 measurements. West delivered
      at tick 420 and east at 570. In the child, **Compare with parent**
      showed the Background and Browser locations, labeled browser
      measurements as caller-supplied and warned that device effects can
      contribute to trajectory differences. At the last shared tick (421),
      the east rover was 2.190 m from its parent position and the west rover
      was 0.006 m from its parent position. Seeking to tick 0 showed exactly
      zero separation for both.
      A second signed tab owned by the same caller showed that another tab
      had started the run. It offered Task controls after one status read,
      without loading the viewer or opening a socket. A separate WebSocket
      attempt closed before opening or exchanging data. The browser exposed
      no HTTP status.
      The original executor advanced after the close and completed with 421
      measurements and native receipts at ticks 351 and 420. The device-absence
      test hid the WebGPU API. A separate signed test deliberately destroyed
      the executing browser’s WebGPU device after the tick 45 measurement.
      Sim reported `deviceLost` while awaiting tick 46. The failed report
      retained no physical result, recording, snapshot or delivery. A
      separately selected **Run again** in the browser from the same parent
      started at tick zero, completed 420 steps with 421 measurements and
      recorded native receipts at tick 351 east and 420 west. The parent
      stayed unchanged.
      The stock server suite also exercises one two-link vehicle through an
      offline Browser Session. It accepts synthetic samples through tick 7.
      A valid sample at tick 8 produces one replayable native receipt. A stale
      sample, missing link or extra receipt field leaves the native store
      unchanged.
      An isolated two-Husky test used a synthetic client, native Tasks in
      disposable PostgreSQL and in-memory Artifact uploads. The valid case
      completed with a report, nine frames, a snapshot and two native
      receipts at tick 8, both verified by replay. At tick 8, a stale sample
      or missing link pose produced `rejectedMeasurement`, and an added
      receipt field produced `rejectedMessage`. Each Task showed
      `mission_failed` and linked to its diagnostic report. Each report
      had no physical result, recording or snapshot, and the native ledger
      stayed at step 0. An isolated signed Hub test with a synthetic client
      verified one native receipt by replay after accepting the tick 8
      control. Sim rejected a stale sample, a missing link pose and a
      caller-supplied receipt field. Each failed Task retained only its
      diagnostic report, the native ledger stayed at step 0, and Timeline
      inspection refused the missing snapshot. A temporary first-party
      QA client exercised the same signed Browser flow on a deployed Sim.
      The control used stock measurements and matched all 361 frames and
      both native delivery receipts at ticks 250 and 360 from the earlier
      Browser run. Each refusal case used real WebGPU measurements through
      tick 7 and one synthetic input at expected tick 8. Repeating tick 7 or
      omitting a wheel pose returned `rejectedMeasurement`, and adding an empty
      receipt field returned `rejectedMessage`. Signed reads found only
      diagnostic reports, empty stopped observations and no physical result,
      recording or snapshot. Timeline inspection refused the missing snapshot.
- [x] Start a delivery rover through `sim__run` from both an external scenario URL and
      a caller-authorized Hub URL. Exercise a refused read. Change the rover's traction
      in the downstream crate and measure the trajectory change on the same course.
- [x] Run two independently published vehicles in one world. Exercise a caller who
      can read both targets, one with access to only one target, and a target grant
      removed after a previous success. Confirm that the private scenario, live data,
      retained results and module details reach only their intended audiences.
- [x] Compare model discovery from Rhai and MCP before starting physics. Change a
      declared property and observe its effect; reject an invalid value. Verify
      discovery, documentation and skill reads under allowed and removed grants.
- [x] Follow one run live in Earth and the local Bevy viewer. From a second App, send
      a permitted reroute and verify the effective tick. Check refusal for a caller
      lacking that permission. Pause, reconnect and seek a viewer while physics proceeds.
      On a signed Background street run, **Follow in Earth** opened
      directly with one history entry and zero launcher requests. Earth
      advanced from tick 346 to 361 while meshes and tiles were loading.
      One Back reopened the same working Task through a fresh authorized
      read. The completed report then opened with both replay choices.
      An independent signed read confirmed delivery receipts at 350 and 421.
      In a separate signed Browser rerun, **Follow in Earth** opened directly.
      The owner focused east, held tick 117 while the executor advanced from
      119 to 124, and resumed at tick 123 with the same focus. Independent
      readback matched the observed positions at 108 and 114 to the recording,
      confirmed deliveries at 351 and 420, and found the parent unchanged.
      In a signed Background rerun, Sim’s **Watch live in 3D** showed the
      child advancing at tick 290 while vehicle visuals were loading.
      One Back reopened the same Task at tick 375 through a fresh authorized
      read with the parent selection still in the URL. The App opened the
      child report at completion after a single submission. A separate
      signed test opened a completed child from its saved Task link. One
      Back from Bevy replay at tick 350 restored the child’s selected
      delivery, and tick 421 remained selectable.
      A signed Browser street run applied two Earth reroutes to the east
      rover. The first took effect at tick 46. Earth held tick 259 across
      a clean stream renewal, with playback and rerouting unavailable
      during reconnect. **Resume live** rejoined at 360, and the second
      acknowledgement reported effective tick 368. Both Bevy viewers
      observed both route changes, and their stopped windows matched the
      signed 568-frame recording. Native receipts marked west delivery
      at 420 and east at 567. The east rover delivered 0.388 m from its
      final target, outside both earlier arrival regions. A same-browser
      **Fork at this point** at west tick 420 preserved exactly the two
      original commands and matched all 421 frames through the fork and
      all 147 later frames. It inherited the west receipt and produced a
      matching east receipt. The parent stayed unchanged.
      A separate signed live test held and sought earlier ticks in both
      viewers while physics advanced, then rejoined at ticks 52 in Sim
      and 75 in Earth through their live controls.
      In a signed browser rerun of the street Husky scenario, Sim and Earth
      advanced independently and both showed the west delivery at 414 and
      the east delivery at the final tick, 471, with rerouting disabled.
      Sim’s GET and Earth’s SSE carried identical 186,992-byte windows
      covering all 120 measured frames from ticks 352 through 471. Fresh
      openings of the same Task returned those bytes with rerouting disabled.
      An independent authorized read verified the signed digest of the
      729,226-byte recording, which contained 472 frames from ticks 0 through
      471. Its final 120 frames matched both viewers before and after
      reopening. The native timeline recorded delivery points at 414 and
      471. After reopening, Earth showed both Huskies at stopped tick 471
      on real street tiles with normal depth testing.
      In another signed rerun, the browser executor produced its first
      measured step while covered and both independent viewers advanced.
      A single Earth reroute to local X 10.25 m and Z −1.5 m took effect at
      tick 283. Both stopped windows matched the final 120 of the retained
      574 frames, with west delivering at 420 and east at 573. The parent
      stayed unchanged.
      In a separate signed browser test of a rerun, Earth held tick 167
      across a clean SSE end. The test switched **Show routes** on during
      reconnect while playback and reroute controls were hidden, and the
      slider stayed at 167.
      The renewed observation window spanned ticks 142–261 and preserved the
      held tick and setting. **Resume live** rejoined at 261. Earth’s 120-frame
      terminal window spanned ticks 301–420, with east delivery at 351 and
      west at 420. The executor also ended at 420 with two deliveries. The
      test observer excluded two unclassified events.
      Standalone Earth stream component tests kept observation and playback
      available and rerouting closed across advancing frames after a simulated
      control refusal, both before and after a successful reroute. A deliberate
      retry required a newly accepted observation after reconnect, and late
      command results left current controls unchanged.
      In one isolated signed App-origin session through Hub and Earth with
      a synthetic Sim peer, all four visual reads succeeded. Reroutes returned
      HTTP 403, 200, 403 and 200 as control was absent, granted, withdrawn and
      restored. Refused reroutes caused no token exchange or peer command.
      Each permitted reroute received one acknowledgement.
      In one signed Browser rerun, an Earth reroute took effect at tick 260,
      the first recorded frame that differed from the parent. With Earth control
      withdrawn, reroutes from the existing viewer and a fresh Earth document
      each received HTTP 403. Earth showed the refusal and hid rerouting while
      both viewers advanced. The recording retained neither refused command.
      Both final 120-frame windows matched the recording, with native west
      and east receipts at ticks 250 and 536. The parent remained unchanged,
      and the control policy was restored.
- [x] Start a caller-owned run on the reference default through the installed Hub CLI.
      Reopen its exact retained report in the signed Sim App, select the first native
      delivery point, and inspect its displayed tick and economic effects.
- [x] Launch a pinned Nexus scenario from the signed Projects view on the reference
      default and reopen its exact report from a fresh Recent runs view.
- [x] Launch a Nexus scenario in the signed App as a person with no retained runs.
      Reopen the retained report and verify the delivery in its interactive Bevy
      browser replay at the recorded tick. Open its recording in Earth and
      verify the displayed delivery tick. A signed caller with no retained
      runs used a temporary project grant to complete one Browser run with
      native west and east receipts at ticks 250 and 360. Both viewers opened
      the west delivery at tick 250 with the vehicle meshes visible. Earth
      showed loaded street tiles at normal depth. One Back from each restored
      the selected delivery. After project access was removed, the same
      signed caller replayed byte-identical copies of their 361-frame
      recording in both viewers and returned to the selected delivery with
      one Back from each. Both showed collision shapes. The two private mesh
      requests in each viewer returned HTTP 403 in Sim and HTTP 404 in
      Earth. Earlier checks verified Sim's refusal text, empty Earth
      responses and refusal of pinned scenario inspection. Opening a
      different owner's unshared report showed it as unavailable after
      one report read. Sim omitted the Timeline and replay actions and
      made zero Timeline and artifact requests.
- [x] Open the Bevy viewer in one action from a native TimelineTree delivery.
      The signed owner saw both Husky rovers at the selected delivery tick,
      orbited and zoomed the camera, sought tick zero, played, paused and
      returned to the first delivery. One Back restored the report at its
      selected exchange with the later delivery still available.
      From a separate completed Browser Task, each direct replay opened at
      tick zero and one Back restored the Task without restarting the solver.
      In a detour run, the executor disabled the expired west delivery
      until the full recording became readable, then opened it at tick 420.
      From the independent stopped Sim observer, the same delivery lay
      outside the 451–570 window. One click opened replay at 420 and one Back
      restored the observer. The east delivery at 570 was still seekable in place.
- [x] Reopen that delivery by link and compare both rendered poses with the
      retained coordinates and the delivery with the native Axionomy receipt.
      The signed replay links reopened the west delivery at tick 414 on a
      separate browser rerun. Both viewers served identical recording bytes,
      and their propagated Bevy link transforms and delivery matched the
      retained poses and native receipt.
- [x] Repeat web replay for a run with no deliveries.
      A signed background run rerouted the west rover at tick 54 to local
      X 80 m and Z 1.5 m, and the east rover at tick 55 to X 80 m and Z −1.5 m.
      The mission failed at tick 3240. The native TimelineTree reopened at
      tick zero with no exchanges or receipts. Both deployed web viewers
      showed no deliveries at tick zero and at tick 3240. Each viewer’s
      response matched the signed 1,291,126-byte recording with 3,241
      consecutive frames. At tick 3240 Earth displayed **No deliveries
      recorded** and hid **Next delivery**.
- [x] Recheck signed web access after removing snapshot and recording grants
      separately. Verify the denied read and continued access to the other member.
      On signed Browser and Background results, withdrawing only recording
      access blocked both replay routes and left the native Timeline readable.
      Withdrawing only snapshot access blocked the Timeline while both replay
      routes still served the recording. Withdrawing only report access
      blocked Sim review while Earth still served the recording. Restoring all
      three grants restored access. The owner then verified their removal and
      the reader independently confirmed the fresh reads were denied.
- [x] From the same signed report, choose the separate Earth view and reach
      the recording at the selected tick without a second launch click.
- [x] Resolve an admitted full application directly at its registered origin.
      Verify that the catalog and Simulation open the globe without loading an
      intermediate document. Verify the destination access check and one-step
      return to the selected report through browser history.
      The signed Catalog reached a settled globe. Simulation opened Earth
      directly from a selected delivery and a live Task. One Back restored
      the selected Timeline or the same working Task, respectively. A temporary
      installation-wide Earth view denial preserved individual grants. The Earth
      origin returned HTTP 403 and the saved Hub bookmark returned HTTP 404.
      Both responses were private and no-store, with no viewer fetches. The same
      signed Sim report and its selected Timeline stayed readable. The original
      policy was restored. A fresh signed window showed the same street replay
      at tick 250.
      An owner opened each web viewer from the same selected Background
      delivery at tick 250. Both served the same 567,044-byte recording and
      matching vehicle meshes. Earth showed refined street tiles at normal
      depth. One Back from each restored the selected native delivery.
- [x] Verify a street delivery on refined Earth tiles with ordinary depth
      testing. Check the lane at start, arrival and after the detour. Return
      to the selected Simulation report with one browser Back action.
      The same 877,139-byte Background recording showed both rovers on the
      roadway at tick zero, west's delivery at 254, after the detour at 365,
      and east's delivery at 569.
      In a separate signed street replay, one Back restored the selected
      receipt. Tire clearance and geographic calibration remain open.
- [x] Run two independently driven four-wheel rovers using a team-owned
      URDF package. Inspect link-local meshes, material detail, tire contact
      and measured wheel rotation up close in both Bevy web views at matching
      ticks. Verify that a denied mesh read exposes no private assets.
      Each signed viewer matched the same graded Browser recording on all 50
      sampled link poses and all eight chassis-relative wheel rotation
      increments from tick 120 to 121. Close-ups showed chassis details,
      hubs and tread. Earth showed roadway tiles at normal depth. Across both
      deliveries, the lowest tire mesh points ranged from −2.6 to +5.8 mm
      relative to Sim ground and −25 to +71 mm relative to loaded Earth tiles.
      Sim measured whole-collider clearance separately. Three wheels on each
      delivering rover registered positive upward impulse in the sampled
      final solver substep. Across 31 recorded poses with zero upward wheel
      impulse in the final substep, at least one tire collider intersected
      Sim ground at every sampled pose. While the installation denied
      `sim.runs.read`, one signed caller could still play the recording in
      Earth. Both example mesh requests returned HTTP 404 with empty bodies
      and `Cache-Control: private, no-store`. Earth showed collision shapes.
      **Next delivery** moved from tick 536 to 250. Both meshes loaded before
      the restriction and after restoration. Continuous tire contact and load,
      Earth tile contact and geographic calibration remain open.
- [x] From the tree, rerun the pinned scenario, fork at an earlier point, and
      select and apply an authorized scenario move on the child. Inspect
      the actual exchange and receipt. Compare the state at the fork
      to the uninterrupted parent, confirm the action's effective tick and its
      subsequent physical and economic outcome, then reopen both histories.
      Verify the parent is unchanged and a read-only caller cannot fork or act.
      The signed owner workflow ran on the reference default. Physical
      reconstruction, parent evidence equality and the reader's refusals were
      checked on the isolated installation.
- [x] On the reference default, reopen the parent in a fresh App view and select
      both concurrently advancing children. Follow each to its distinct retained
      report and distinguish the rerun from the fork at the recorded parent point.
- [x] On the isolated installation, verify that a caller with access to only the
      parent sees no private child names, points or links.
- [x] Match the rover and delivery tick across both viewers, the retained recording
      and Axionomy's receipt. Retry the delivery event after restart. A run that
      misses its destination must finish without a delivery receipt.
      The stock Earth renderer used synthetic geographic tiles and local Bevy
      used an app-owned Metal target. Both displayed the same staged rover's
      delivery at tick 214. A fresh native process recovered the original
      receipt, and separate signed misses returned zero receipts.
- [x] Show several independent runs' ticks advancing over the same wall-clock interval.
      Cancel one while the others advance. Record workload, hardware, simultaneous
      active runs, ticks per second per run and observation latency as load increases.
- [x] Publish the component-tested Bevy and Nexus source to native Lore `main`
      and verify the live per-instance memory setting for the Sim Factory.
- [x] Verify the default serves the published revision.
- [x] Run the deployed Hub and signed browser probes, then final model-driven
      acceptance.
      In the signed OpenCode turn, DeepInfra's Xiaomi MiMo V2.6 Pro corrected
      the prompt's discovery syntax after Code Mode rejected it before dispatch.
      The original verifier failed on that local error. Independent review of
      the native events and session export verified the three authorized Sim
      reads and the correct answer, including both delivery ticks, the receipt
      effects and the exact selected `timelineUri`.

## 30. One Rust CLI for Hub, Lore and the factory

The existing [CLI crate](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md)
builds one `veoveo` executable for Windows, Linux and macOS. A person works
in a local directory through Lore's public library and uses Hub with the
permissions of their profile. The generic Hub SDK stays independent of Lore.

- [x] On macOS first, exercise the actual binary with an isolated home and
      no Lore executable. Check Hub commands, offline work, native push and
      fresh clone, JSON output and failures (Q1–Q3).
- [ ] Run the same checks on Linux and Windows (Q4).
- [x] From a standalone Mac using only the reference installation's Hub
      URL, sign in to native Lore and push, clone and sync through the
      authenticated transport. Compare the revision IDs and file bytes.
      Check admission, interrupted transfers and a Hub context change (Q13).
- [x] Match the owner's pushed revisions with Hub repository activity (Q5).
- [ ] Verify the published revision through the factory and verify a reader
      cannot push (Q5).
- [x] Use the mounted CLI with the owner's OpenShell credentials. Push from a
      Computer and compare the revision and files in a standalone clone (Q6).
- [x] Exercise session reuse and explicit human sign-in in component tests.
      Agents receive an actionable result without waiting for browser approval
      or terminal input (Q7).
- [x] Verify native sign-in against the reference installation from macOS.
      Check that an unattended invocation after replacing the executable can
      report the need for approval and reuse the session after approval (Q7).
- [x] Verify that a deployed Computer reuses its managed Hub and Lore
      identities. Check that an agent requesting fresh approval exits promptly
      and can still use the managed session (Q7).
- [ ] Exercise fresh human device approval inside a Computer (Q7).
- [x] Verify that a standalone client finds the saved Hub across shell sessions.
      Check the first sign-in instructions, an expired grant and profiles with
      multiple Hubs (Q8).
- [x] Make connection selection, identity and diagnostics useful to both a
      terminal user and an unattended client. Check help, completion and the
      machine-readable error contract (Q9).
- [x] Use the existing MCP tools from the terminal. Check caller identity,
      discovery, repository access and activity, Factory status and logs on
      macOS. Exercise Computer status and restart against a test server (Q10).
- [x] Compare Computer status with the MCP tool in a deployed Computer and
      explicitly request an owner restart (Q10).
- [ ] Compare permission denials for restricted callers with direct MCP
      calls in a deployed test environment (Q10).
- [x] Read installation versions through the Core component lock. Preserve
      the installer's plan outcome and pass recovery steps to its applier (Q11).
- [ ] Qualify drift, verification and recovery on an isolated installation
      with real owners and a change to reconcile (Q11).
- [ ] Check repository and branch selection from a native checkout. A CI job
      waiting on a push must succeed only for the revision it published (Q12).

## Later

- **High-end USD stress scenes,** chosen by the owner when the time comes: Disney's
  [Moana Island](https://disneyanimation.com/resources/moana-island-scene/) (read its
  license first, and whether the USD package holds the Ptex terrain textures) and
  Netflix's [ALab](https://dpel.aswf.io/alab/). Expected limits, not yet tested: the
  browser viewer's 32-bit WASM has 4 GB of memory, and a thumbnail draw reads every file
  a stage names into memory within 180 s. The current test case stays
  `nvidia/USDCraft-10K`.
- Chunking for a knowledge source with long text: a vector per chunk in a table beside
  the records, with the `structure-v1` chunker in the SDK.
- One fused knowledge search across servers: registration lets a server declare use of
  an extension instead of each provider's permissions, and the Hub's exchange grants a
  call to any server's `search_knowledge` whose permission the caller holds. Until a
  client that is not an agent needs one fused answer, clients fan out themselves.
- Time's knowledge: calendar and epoch versions, addressed by key and version.
- Groups that only the identity provider gives are read at sign-in. Re-read them at
  refresh when it matters.
- Logout revokes a session family but does not delete it, so a running Task keeps acting
  until it ends or the family expires (7 days). Decide whether logout stops Tasks.
- Faster removal: a removal reaches a Computer within 240 s, the reuse of a repository's
  token (checklist B5). Shorten the reuse or Lore's token lifetime.
- Calls between servers: require every server of a stored chain to still be registered;
  index a write another server made in a Task of its own; refuse a Task call up front
  when its child would exceed eight servers.
- Keycloak in the cluster, an installation's own identity provider
  ([guide](https://github.com/VeoveoAI/veoveo-template-installation/blob/main/identity/README.md#keycloak-in-the-cluster)):
  the inputs exist and the installer's tests check them. The first installation with it
  proves the realm import, sign-in A1–A3, the gateway's acceptance of the Hub's
  native-control token, the operator's command-line sign-in, a Computer and a factory
  push, and is the first fresh install from the template (checklist F6).
- A first installation through apply's one path. `workspace-storage` needs the workspace
  namespaces, which exist only after the `profiles` step, and images must be built and in
  the lock before `postgres`. Two more steps cannot complete before Hub runs:
  - Lore fetches its issuer's keys from Hub at startup and exits without them, and the
    `lore` step comes before `hub`. Either Lore retries in place, or the step order puts
    `hub` first.
  - `hub-claim` checks the claim it wrote by reading it through Hub's sandbox, which
    does not exist yet. Either it reads the claim another way, or a missing Hub defers
    the check to the `hub` step.

  Qualified with checklist F6.
- `veoveo-installer build`: build a component at its locked revision and record its
  digest in the lock, replacing hand-run build scripts.
- The seed Jobs other than the Hub's claim through the installer; `plan` compares them.
- Hub refuses a control-plane document whose `accessTokenKeyId` is not its signing key's
  thumbprint. Today it admits one, and then refuses every admin route, the one that
  would publish a correction included.
- Remove the installation template's historical Linux Compose launch paths, keeping the
  macOS fixtures.
- Checklist D11: after a node reboot, every instance serves again with no manual step.
- OpenShell's gateway CA, where the chart's setup job creates it, is replaced with its
  leaves each year, because its Secrets keep no CA key; command-line clients then fetch
  new certificates. Move the gateway's PKI to cert-manager, or keep its CA key.
- A supervisor whose main process has exited retries `ReportMainProcessExit` every 2 s
  without end when the gateway answers `FAILED_PRECONDITION`
  (`openshell-supervisor-process`, `delegated.rs`). Stop on a status that cannot change.
- The operator's port-forward to the OpenShell gateway ends with every gateway pod
  change, and scripts that use the `openshell` CLI fail until it restarts.
- Factory `uses`: the service instances an instance calls, pushed in the caller's branch
  and resolved per instance through OpenShell's named-service routing.
- Factory GPU placement, mounts and repository-owned sandbox sizes.
- The factory base policy's open internet, every binary to any host on ports 80 and 443,
  narrowed to the branch's toolchain.
- A runner or instance whose sandbox must be recreated is replaced without a gap: a new
  sandbox under a per-generation name, the Hub's routing moved to it, then the old one
  deleted.
- Sleep and wake of factory instances through native stop and start, never with
  unfinished Tasks except those parked on provider webhooks.
- Hard per-person caps (`caps.enforce`).
- Console tools to clean up instances.
- A shared record of browser activity on the Computer row before several Hub replicas
  serve browsers, so collection sees every replica's requests.
- Dial-in, so a server without inbound networking joins a Hub.
- Lore's QUIC storage transport, only for a measured benefit over gRPC with the same
  credential custody.
- Lore's client reports a permission denial as a missing repository.
- Lore's refusals reach its client as a reset stream, not a denial, for a reader's push
  and a refused link. Trace where the reset starts and report a denial as one.
- A Lore clone through a link its person may not read fails as a whole and leaves a
  partial tree that `lore status` and `lore sync` report as in sync. Lore's design says
  the link stays unopened and the clone goes on.
- OpenShell answers a strict-binding refusal over HTTP/2 with a reset stream, without
  its refusal status or denial event.
- OpenShell's supervisor sometimes waits out its full grace period on delete after its
  agent has exited. A shutdown race, to fix in OpenShell.
- Supervisor warnings logged at each factory action and instance restart, with no
  observed effect: explain or remove them.
- The Hub and the OpenShell crates move off `serde_yaml` 0.9, whose `unsafe-libyaml` is
  unmaintained (RUSTSEC-2024-0449). The Hub holds a reviewed exception until then.
- rmcp's streamable HTTP request handler takes about 670 KB of stack per inbound request
  in a debug build. Boxing its inner future in the fork gives every request path
  headroom.
- `veoveo-hub-sdk-cli` polls a Task again after a transport error, such as an instance
  restarting.
- Build caches in the other repositories' checks, as in the Hub's.
- Embedding's multimodal deployed acceptance: real media and options at the service
  bounds, a real Artifact ACL refusal, a composed call, restart recovery.
- Artifact: a derived artifact may carry fewer labels than its sources, since
  `create_upload` checks only that the caller can read them.
- n8n: lock down the node and credential types the parent admits. Today it admits all
  but the always-excluded nodes.
- n8n: lock down `n8n.workflows.run`. It declares no risk during early access, so any
  role that grants it runs the workflows of every team its holder reaches.
- n8n's `mcp-registry` module makes MCP client node types that `NODES_EXCLUDE` cannot
  name; decide them with the lock-down.
- n8n's loopback listener answers any process in its sandbox; isolate it from n8n's own
  nodes.
- n8n's Assistant asks to open a skill without naming the skill's server, where OpenCode
  names both. Show the origin in the fork's confirmation.
- The Veoveo Tool's list shows no `n8n__…` tools, and the editor once showed itself
  offline after a restart. Not investigated.
- The n8n fork's image is built with n8n's development release channel, and its pages
  say so.
- The Veoveo Result node shows n8n's missing-icon mark on the canvas.
- Node's `fetch` of a scoped npm path (`%2F`) over HTTP/2 fails in a Computer, where npm
  itself works over HTTP/1.1.
- Earth: a separate permission to feed a scene, when the people who watch one and the
  programs that feed it need to differ; playing a model's animations; shadows.
- Simulation: dedicated query projections, persistent project runners, resumable physics
  and an arena editor.
- Nexus Boxes in Linux Chrome: the 63 contact-coloring rounds per tick are the next cost
  to cut (checklist O.12).
- Nexus gallery follow-ups include imported robots, shadow qualification and
  large-scene culling. The hosted Veoveo simulator is planned in section 29.

## Open

- Section 11, decisions for the owner:
  - Per-action human approval, which would change the architecture's principle of no
    approval layer beside Lore's grants and OpenShell's sandbox model.
  - OpenShell's policy advisor, an operator's approval of network rules an agent
    proposes.
  - A model evaluation or red-teaming server, as a new server repository.
  - A restricted-egress profile in the installation template, for a company's
    installation.
- Section 18: whether the gateway's log may hold a share link's path. The owner decides.
- Section 23: approval, and its two questions for the owner.
- Section 26: when the website repository becomes public.
- Section 27: the go-ahead for the rollout, which resets application state and restarts
  every Computer on the reference installation.
- Six factory instances serve although their pusher holds no grant on the repository
  (`pusherHoldsGrant: false` in the Hub's factory read). Why their start still got a Lore
  credential is not examined.
- After a node reboot OpenShell left some sandboxes stopped as `fresh runtime required`
  instead of restarting them; why is not determined (checklist D11).
- Factory instances published before the bounded start keep the old start command until
  their next publish.
