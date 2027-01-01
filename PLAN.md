# Plan

Remove completed work from this plan. Keep design in the repositories mapped by
[Architecture](ARCHITECTURE.md) and test criteria and outcomes in the [qualification
checklist](QUALIFICATION_CHECKLIST.md).

[Immediate work](#immediate-work) · [Pending qualification](#pending-qualification) ·
[Decisions and proposals](#decisions-and-proposals) · [Planned work](#planned-work) · [Deferred work](#deferred-work)

## Immediate work

**Active goal — [one owner for every feature decision](#34-one-owner-for-every-feature-decision).**

Use the existing [Factory and Hub mechanisms](#how-repositories-participate).
First [correct publication ownership](#publication-contracts). A new domain
must be able to declare a resource without teaching shared code its meaning.
Check what an open client observes when the serving selection changes.
Check that a published contribution is discoverable with Repo browsing
unavailable and disappears on withdrawal while the source stays readable.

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
definitions, host bindings and domain-specific branches before and after each change. Keep the [ontology contracts](ONTOLOGY.md) independent of authored examples.
Write each owning design before changing its code. Record outcomes in the [qualification checklist](QUALIFICATION_CHECKLIST.md#l-knowledge).

Use one question across services. When a fork inherits an event, which run produced it? Follow the recording to its generating run, event, receipt and actual producer. Compare the
counts before and after one controlled change, then contribute a finding and let another reader
challenge it.

#### Discovery and current access

- Close L27 through [publisher discovery](#3-prove-publication-and-remove-the-ontology-bypass).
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
- Keep the connection and runner when following a workflow reference. An empty
  list of visible executions says nothing about another runner's history.

#### Paired experiment

Before repeating [paired acceptance](QUALIFICATION_CHECKLIST.md#g-model-driven-acceptance-last),
verify that each client can see its registered MCP connection and permitted tool inventory
when it needs them. Preserve the advertised connection and URI together on each read.
Prove the route works without a model and that the other connection stays refused.

For each arm, start the parent and its continuation in the MCP profile that
will inspect their Task evidence. Verify both sets of event origins in that
profile before using the model. Keep the same native permissions in both arms.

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

### 34. One owner for every feature decision

A person and an agent with the same selection and grants should get the
same answer about what is published, what is serving and what they can do.
They should also know when a provider has yet to answer. Test each decision
by taking away its proof while leaving a plausible substitute in place.
For example, leave a successful submission receipt visible after a Task fails.

Apply [one owner for each decision](ARCHITECTURE.md#one-owner-for-each-decision)
to every feature. Use the [feature review](AGENTS.md#feature-review) and
[checks for every feature](QUALIFICATION_CHECKLIST.md#checks-for-every-feature).
Track the proposed changes in [R1–R12](QUALIFICATION_CHECKLIST.md#r-decision-ownership).
Keep L27 failed until the real publishing path passes.

On the reference installation an authenticated reader discovered a
draft-only source through Ontology and followed a relationship. With
Repo unavailable, the reader could still start at Home, open the source
and find a stable definition from a separate publisher. Only the stable
definition resolved as current. Withdrawing that publisher removed it
from discovery and current search. The exact citation still worked under
the reader's native grant. After a branch switch and a fresh directory
read, neither a delayed publisher list nor a delayed domain read restored
the withdrawn source. Verify revocation in a second reader's open App
before closing L27.

In the deployed Ontology App, a controlled partial directory response
kept its warning through filtering and navigation. A complete response
cleared the warning. During a real outage, the App hid the publisher
and restored the choice on the next successful check. The same directory
can describe different readable revisions. A directory refresh left
a current search hit visible only until its original minute elapsed.
The query remained available for an explicit repeat. No automatic
search ran.

Refresh previously left the publisher list beside an exact review
unchanged. In authenticated Chrome, selecting a second MCP and then
clearing the selection changed that list from one entry to three and
back to one on two explicit refreshes. Both finished before the first
scheduled check. Each refresh made one discovery request. The same
exact address reopened its definition, relationships and evidence.
On withdrawal the two publisher choices disappeared while the
relationship read was still pending.

An exact read previously let a withdrawn definition reopen as current
before the next directory check. In authenticated Chrome the same click
and a retry now withheld the definition. Its citation still opened as
an exact review. With a relationship response held in the browser for
eleven seconds, the definition opened after its own checks. Releasing
that response after withdrawal cleared the view. On reselection, retry
restored the publisher list while the definition read was still held.
Independent grant changes remain unverified.

In a historical Simulation review, the App could reuse a model preview
or Timeline from a host result after its owner would have refused it.
In controller tests, a refused asset read now leaves the report and trial
usable without the old image, model or recording link. A refused Timeline
shows no frames. Retrying reopens the selected point. The deployed Nexus
runs exercise a separate path. They have no historical robot presentation.

Home and Catalog dropped Simulation during deployment. The open Catalog
showed a partial list before all entries returned. On the next deployment,
refreshing an open Simulation App cleared the unavailable report. Retry
reopened its selected point after service resumed.

The same reader opened each advertised scenario in Simulation. Deployed
background runs completed with retained timelines and pose recordings.
The reports matched the serving revision and the digests of the scripts,
vehicle modules and world packages in that revision. Control, withdrawal
during a read and independent access still need separate checks.

In a separate read-only model inspection, removing the pinned manifest
left the verified inputs readable. Selecting the MCP that advertised the
model directory supplied a preview. Advertising only a sibling directory
with identical geometry removed that preview. Restoring the declaration
restored the preview. In authenticated Chrome, refreshing an open definition
after withdrawal removed the alternate name, revision and viewer link.
The original pinned preview stayed available and opened in the viewer.

For the same model and Artifact, an incorrect declared digest withheld
the preview. The matching digest and the original ID-only control both
opened it. Returning to a hidden tab rechecked the pinned inspection
and removed the alternate preview after withdrawal. A visible inspection
previously kept the withdrawn link for more than four minutes. On the
deployed revision, one automatic inspection removed the link and the
replacement name while retaining the exact model source. No vehicle setup
or execution call followed. The Projects list preserved a nonfirst choice
when another provider appeared and cleared a withdrawn choice without
selecting a replacement. The run, timeline and asset responses for three
retained runs matched the earlier results. Those runs had no model
preview to withdraw.

An open Home received the withdrawal and rechecked its cards. Catalog
added a newly registered provider without a reload. Factory withheld a
serving revision during startup, and the CLI verified both linked runners
against the exact program and content revisions. When a direct push
succeeded and its wait timed out, the CLI retained the receipt. Resuming
the wait confirmed the exact serving revision. Repo recorded one push.
The two workflow links
returned their own resources. In the n8n editor fixture two links to
different branches of one repository kept separate drafts. Retargeting
blocked only the displaced save. Restoring the link released that edit to
its original checkout. Native Lore accepted two disjoint folders at one
pin and refused different pins. Its [one-pin rule](https://github.com/VeoveoAI/lore/blob/0dd05f515dca206f8b034dd3c02a8f5c1347243a/docs/developing/decisions/00043-one-pin-per-linked-repository.md)
prevents publishing the fixture's two branches in one parent revision.
Factory currently checks out the whole tracked repository for each runner.
A mounted folder does not scope that checkout. In the deployed n8n App,
a browser test failed one status request. The App showed incomplete
coverage and kept the other link usable. Refresh restored both links.
Independent revocation and deployed checkout changes remain open for R9.

On the deployed n8n runners, an independent reader followed the execution
description to the correct workflow among two with the same name. Each
applied digest matched the file at its own serving revision. Ordinary
results now carry the keys used with that link's MCP templates. Hub
refused unqualified addresses. This closes the execution check for L18.

The same rollout exposed a gap in R3 and R4. Both linked waits matched
the intended program and content while the runners were still applying
their workflows. Resource reads failed after registration. Home showed
partial coverage and recovered without a reload once the providers answered.
Repeat the waits through a delayed listener and check the first authorized
read separately from registration.

A caller switched to an unavailable branch while the original program
kept serving. Home removed the App and restored it after the caller
cleared the selection. Catalog changed its selection at both transitions.
The CLI lost and regained that program's tools, resources, templates,
skills and published ontology. Other providers' descriptors were unchanged.
Linux fixtures also held the second page through a selection change.
Home, direct entry and the bridge discarded the obsolete answer for the
affected reader and kept it for another reader's change. A separate
held App read discarded the old HTML on a switch and preserved a completed
tool result. On the installation the App read and sandbox startup now
overlap. The browser can reuse the empty sandbox under the same issuer
and security policy. Fresh App admission and resource reads still apply.

The Linux Hub suite passed on PostgreSQL 19 with three integration
checks skipped. Registration and arrival now commit together. The suite
covered removal during registration, restart and failed replacement. A
separate refusal test verified rollback. On the reference installation
Console, Repo and the CLI distinguished a serving branch from a stopped
branch that retained an applied revision. A failed build left the branch
pending with a degraded instance and no serving revision. After a successful
replacement the applied and serving revisions agreed. During another
restart the offline runner retained the old applied revision. Selecting
the replacement before it was ready exposed neither version of its tool.
One link had no watcher while its sibling built and began serving.
Console identified both states. Repo tied the failure to the parent and
confirmed service of the sibling's content. The CLI refused the failed
link, waited for the requested pair and recovered the other runner after
its watch began. An unavailable inventory left service unconfirmed.
Resuming each wait used the original receipt.

A long CLI polling interval could miss a change near the deadline.
The revised CLI leaves time for another check. In a Computer image
fixture it ignored two stale replies and accepted the matching third
reply. On the reference installation the same executable accepted
the direct and linked revisions and timed out on an older program
and a sibling's content. The Computer template now mounts this release.
The existing Computer has yet to start with it. These checks establish
revision matching. The first authorized read after registration remains
open for R3 and R4.

A deployed content push left the program and its other runner unchanged.
The branch became pending. The changed runner stopped, then became ready
with its new content applied and neither revision serving. Only its sibling
published resources during that interval. After registration, the branch
returned to served. Console, Repo and the CLI agreed on the new revision.
The open Ontology App dropped the old definition. A fresh lookup found the
new label, and an authorized exact citation still opened the old definition.
Sim refused the old project selection. USD returned no scenes for the old
revision and two for the new one.

With the Hub binary and PostgreSQL, a simulated gateway held the start
reply through registration and again through a saved client's resume.
Both direct and linked tests checked status, inventory, tool listings and
read calls on a reused MCP client. The held deployment could neither
advertise nor answer. Its sibling remained callable. The reference
installation exercised the opposite order, with application confirmed
before registration. The held reply remains an integration check for R3.

A malformed last page from a simulated OpenShell gateway previously
cleared a valid serving timestamp. The Hub now rejects that listing,
duplicate names, repeated continuations and mismatched sandbox identities.
The same test recovered across two valid pages and retired the timestamp
after confirmed removal. On the reference installation, all fifteen
instances retained their previous state across the Hub rollout. The direct
status and both linked workflow statuses agreed with inventory. These checks
leave the interval between registration and the first successful read open.

An automatic restart can begin between two Hub observations. In the
direct and linked integration checks, a simulated gateway reported a
replacement starting with the previous process's exit result. Hub
withdrew the previous registration even while the old endpoint could
answer. A ready sandbox alone did not restore the tools. Resuming the
registration restored them and the sibling stayed callable throughout.
The same starting phase without an exit result preserved the registration
and left the serving revision unknown.

In the Factory integration tests, direct status and inventory both
reported a withdrawn revision when a simulated gateway delayed a ready
reply across replacement. Both now report the new applied revisions,
unknown phase and no serving revisions for the changed process. A fresh
observation confirms its registration. A delayed absence or exit cannot
settle a wait, and an unchanged sibling stays available.
On the reference installation, direct checks matched inventory for all
fifteen instances, including five linked runners. The two linked workflow
runners kept their distinct content revisions and answered MCP reads.
This exercise covered steady state and a Hub rollout. The interval
between registration and the first successful provider read remains open.

Repo refused file requests without an explicit branch or revision, even
with a cursor. On the reference installation the only populated branch
was a nondefault one. Publishing different files on the empty default
branch left the open preview and its copied link pinned. Each cursor
worked on its original revision and requested a restart on the other.

In authenticated Chrome, a delayed folder reply left the newly selected
branch's files and previews intact. A conflicting folder and file in a
copied address triggered neither read. An initial Activity reply could
previously replace the error. The refusal now stays visible until the
reader navigates. A valid nested preview opened in its containing folder.

With only one nondefault name in a controlled browser response, Files
waited for a choice and kept it when the full list returned. The component
also exercised that case. The installation creates the default branch
with the repository, so the native single-name case remains open for R7.

The component checks exercise two linked runners for one repository.
Simulation kept equal revisions on different branches distinct and refused
a cursor from another runner. Ontology withheld the disputed address in
both orders, reported partial results and kept an independent publisher and
a second root visible. A single remaining binding restored the address.

On the reference installation, two linked repositories each supplied two
roots per kind. The program's skills appeared once. A second selected
provider claimed one of the same ontology roots at the same revision.
Discovery marked its coverage incomplete and withheld only that root.
The open App cleared the disputed definition. A scoped label in another
repository still resolved, and an authorized exact citation remained
readable. Withdrawing the second provider restored complete discovery and
both labels. Independent revocation remains open for K10.

A publisher declaring only scenario files listed both a directory and an
entry without advertising a Rhai host. The Sim host test required the
registered script link. On the reference installation the CLI found Earth
and Sim through their tool metadata. Their validator schemas matched. Both
context reads returned the advertised URI. Each validator accepted a valid
script and diagnosed an invalid one. A separate MCP client followed both
links through the Hub profile and confirmed the same schema and script
results. With Sim unavailable, Earth still answered. The same client
read two deployed workflow links and confirmed that Earth rejected an
unsupported import. Direct tests with the real handlers and synthetic
grants withheld the script link and refused both targets without read
access. In a separate Hub fixture, the client followed both runners'
links. A caller with limited access kept the open context and lost the
restricted context and validator. These checks cover L19. Independent
revocation on the reference installation remains open for L20.

On the reference installation USD Scenes and the agent listing now use
the same classification of published collections. They agreed across pages
in both gallery modes. A readable, undeclared file stayed out after inspection.
Following a gallery link opened the pinned directory in Repo. Changing the
serving revision invalidated a previous USD continuation. The signed-in
browser met the warm-load target in one of twelve series. A preliminary
visit triggered six draws that found no visible geometry. In the latest
timed series, the first page returned sixty cards and eight ready pictures
on all eleven loads. There were no new draws during that series. Five of
ten warm loads met the deadline. The median time to confirm usable cards
was 2.01 seconds. Four of the five slower visits overlapped a Hub audit
wait above 400 milliseconds. Earlier samples also found PostgreSQL waiting
for writes or syncs to its write-ahead log. Preserve admission and audit
guarantees when addressing latency.

For seven previously rendered scenes, the median time from scrolling to
the last decoded picture was 1.24 seconds in five visits before the gallery
change. With the same files, browser and viewport after deployment, three
visits took 1.44, 1.24 and 6.96 seconds. Two more missed the initial card
check. No renderer started during this new series. A readiness request
took 5.87 seconds on the slowest completed visit. After recovery, all
five visits completed with a median of 1.22 seconds and no new draws.
This does not establish a speedup. Check access loss for a separate
contributor before closing R8.

The renderer can also find no visible geometry. The component checks the
contributing files before reusing that result, just as it does for a
picture. A saved link reopened the selected scene at its exact revision.

A visible card could keep an earlier picture after a successful listing
even though the picture had other contributors. Opening the same item
again reused the large image. In signed-in Chrome, a controlled picture
failure on the deployed USD App left the same sixty records and navigation
available. The open picture disappeared on refusal. The scheduled check
removed the card images as well. Retry and a later automatic check restored
pictures through the provider. A delayed success from the first request
could not replace a more recent refusal. In Artifact and Repo the same
controlled failure on reopening cleared the dialog picture until Retry
succeeded. Verify this separately with a real grant change.

Artifact and USD assemble their galleries in memory and recheck saved
previews through their own MCP interfaces. In authenticated Chrome, Forward
read the exact Artifact resource even when its card was visible. A failed
preview read kept the preview closed and the listing usable. A link from
the second page reopened after reload.

A service interruption left an open USD gallery empty after service returned.
With the fix deployed, we simulated a failed first listing and a failed
refresh in each App. Both cleared unverified cards and automatically
retried the first page after a minute. The Artifact resource and USD tool
each returned current results without a click. Independent grant revocation
remains open.

The shared client reuses connections and requests fresh catalog pages.
On the reference installation a reused SDK client without a listener
and a fresh CLI returned identical input schemas across branch switches.
Catalog cleared the old input and displayed the new one without a reload.
With the selection cleared, Hub rejected calls matching each schema.
Both branches retained their original data.
The installed CLI surfaced a pending provider and later reported full
coverage. The maintained OpenCode source preserves partial coverage across
pages and withdraws superseded declarations when refresh fails. Verify the
running Computer separately, including same-name schema changes and dispatch
after withdrawal.

Repo, USD and Simulation use MCP tools for filtered collections. Their
deployed clients followed opaque continuations. Simulation refused a
continuation issued for the previous serving revision. Retained reviews
still resolved the recorded assets. Verify competing sources and access
loss separately.

On the reference installation, a change to one skill reached a subscribed
client after registration. Its sibling and the tool schema stayed unchanged.
While the publisher was stopped and after withdrawal, the client lost the
listing. Both skill and resource reads failed. The CLI showed the same
changes in the skill list.

Hub component tests reproduced two stale discovery replies. One list
included a withdrawn tool while a slower provider was answering. Another
used the previous branch after the caller switched during the audit
commit. Both checks now pass. On the deployed Hub, a subscribed MCP
client, a fresh CLI and an open Catalog agreed when the same tool
changed its required input and then disappeared. The running Computer
still uses an earlier OpenCode build.

A running provider also changed a tool description twice and restored
it without a new registration. The open Catalog, a subscribed client,
a reused client without a listener and a new CLI agreed on each version.
Repeating the same description sent no change notification. Clearing
selection removed the tool and its open detail.

In the deployed Catalog, an open tool detail stayed visible through
two scheduled watch renewals. Switching the selected branch replaced
the required field in the same tab. Clearing selection removed the entry
and the open detail. The CLI agreed at each step. The same withdrawal
removed the publisher's domains, search result, scenarios and scenes
while an independent project stayed visible. Repeat with separate
readers and grant changes.

Visible Ontology and USD views rechecked their own MCPs and removed withdrawn
choices without input. These periodic reads are separate from live
Hub notifications. Verify independent revocation in open views.

A generated provider published two ontology roots, two scenario entries,
two scene collections and two skills through the deployed Hub. All six
resource declarations carried the serving branch and revision. Selecting
the nondefault branch admitted those contributions. The running,
unselected branch contributed none. A replacement removed one publication
of each kind while retaining every source file. The omitted contributions
disappeared and the surviving ones carried the new revision. An unrelated
provider stayed visible.

The deployed CLI followed a working Task to failure. In the running
Computer, one submission failed and a control succeeded. The Tasks App
showed one record per submission before and after repeated reads. The
mounted CLI read both records by ID and agreed with both outcomes.

The running OpenCode client listed resources and templates under the
configured connection. One request returned an unqualified empty catalog
and the next recovered. The cause of that empty response is unknown.
A packaged client distinguished a failed list from an empty one, but a
test provider could refuse the connection credential and still appear
connected. With the revised client, the same refusal removed both lists
and a successful reconnect restored them. An ordinary list failure kept
the other list usable with an incomplete result. Component tests also
withdrew tools, instructions and cached skills after credential refusal.
In an isolated Computer image, scripted Code Mode calls read the same URI
from two connections and expanded a template without changing its encoding.
Guessing the connection from the URI scheme sent no read. After a list
change the client sent no call for a withdrawn tool or for its old inputs
after it returned. A second connection remained usable throughout.
When several changes arrived together, the revised client shared queued
list reads. A change during a read still triggered a fresh request.

A separate reconnect test exposed a gap before the first notification.
The replacement connection listed no tools, yet the client sent a call
for one from the previous list. With the fix, OpenCode refused that call.
A new call succeeded after the provider offered the tool again.
The Computer template includes the fix. Its packaged client passed
isolated discovery and routing checks. The existing Computer still runs
an earlier version. Verify
recovery, dispatch and resource reads there before the paired experiment.

For a deployed parent and two continuations, all twelve metric values
at the fork and final points matched independent counts from native
receipts. The verifier reopened each definition and history. In a scripted
check, the packaged client preserved the native point in an event URI
and rejected a guessed connection. Model acceptance remains open.

On the reference installation the same person opened a report and Timeline
from two MCP profiles. Only the profile that started the Task could verify
the event origins. Reversing which profile started the Task reversed the
result. This leaves independent reader access and revocation untested.

#### How repositories participate

Use the existing [MCP composition](ARCHITECTURE.md#mcp-composition).
There is no independent set of active repositories to maintain. Determine
which program serves the caller, which source it serves and which contributions
it actually declares. Treat file browsing and historical references separately.

| Input | What the platform can do today | Cost or constraint |
|---|---|---|
| An MCP and authored files in one repository | Select the server branch. The provider can declare multiple roots beside its normal tools. Hub binds the serving repository and revision. | Use the consuming domain’s typed declaration. Qualify a third kind with shared revisions fixed. |
| Authored files in a separate repository | Commit a [top-level Lore link](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#linked-repositories) on a compatible program branch. Watch both repositories. The parent declares the roots. The runner serves the linked content under its grants. | Factory runs one sandbox and data environment per link. A linked branch replaces its standalone instance with runners. Adding a link to a live standalone branch changes its topology. |
| Files with no suitable program | Browse under native grants or open an exact authorized citation. | There is no automatic publisher. Publication requires a willing domain owner and provider code. If that needs a new deployment, make the cost explicit before proceeding. |

Use `veoveo factory list` to see the caller's routes and `veoveo factory status`
with `--link` to inspect a runner. The operator can see the program and linked
revision separately. The author adds, retargets or removes a link by changing
the parent branch. Check the actual tracked branch. A link can follow the
parent's branch identity or track the branch recorded by the linked revision.
An applied update of that branch can advance the content independently of
the parent. An old pin is insufficient proof of current content.

The caller can override the server branch with `veoveo factory select`.
Otherwise Hub uses the installation's configured base branch. A missing
selected branch is unavailable. The caller does not separately activate each
link. The selected parent and the caller's grants determine the visible runners.
Two links can refer to the same repository. Preserve the selected runner
and tracked branch throughout a request. A repository ID alone cannot
select a deployment, authorize a preview or identify a working checkout.

#### Verify the existing Hub change mechanism

| Change | Existing mechanism | Limit to address |
|---|---|---|
| Registration, resume or routing change | The [registration watcher](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/registration/watch.rs) reloads a named registration or reconciles the set. It compares the routed output before publishing a new catalog generation. | Factory pairs admission and apply in either order. Check native process replacement during a build and measure withdrawal through the existing registration notification. |
| A caller changes branches | [Hub subscriptions](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/mcp/subscriptions.rs) notify that caller and end the listen. Home and Catalog recheck admission on the same selection signal. | Reopen the listen and refresh on the same connection. An explicit refresh on a client without a listener must also reach current tool descriptors. |
| A running provider changes its catalog | The [discovery watch](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/mcp/discovery_watch.rs) listens for advertised tool, resource and prompt list changes. Resource changes also invalidate templates. | A provider must actually advertise and signal changes. The watch has no separate skill-list event. |
| Linked files change | A fresh [resource listing](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/src/mcp/resources.rs) projects the serving identity and repository grant onto cached declarations. | Confirm a fresh binding after a linked restart even when the program, declarations and paths are unchanged. Check the same connection after a missed signal. |
| Skills change | Registration or resume invalidates discovery. [Scoped skills](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#skills) require fresh caller checks. | Runners share a skill namespace. The first reachable runner handles the service's skills. Independent folders from arbitrary links are never automatically combined. |

Use the existing [live Catalog](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#live-catalog)
as a reference for progressive results. The checked-out OpenCode client
[refreshes skills on resource changes](https://github.com/VeoveoAI/opencode/blob/main/packages/core/src/mcp/connection.ts).
The [CLI model client](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/src/agent.rs)
refreshes the tools it offers and checks the selected declaration again
before dispatch. Home listens for resource invalidations and selection
changes through Catalog admission, retries partial discovery and rechecks
on return.
Verify recovery and withdrawal in an open session, including a failed
refresh and a previously complete Home view.

Compare the signal, the next authorized request and the visible result on the
same connection. Exercise skill-only changes, switches with identical tool
names but different schemas, grants, missed signals and replies from an old
selection. Measure build time, propagation time and upstream fetch counts
separately. Compare caller selection with registration, which can cause an
unchanged branch to fetch its lists again. Keep the existing cache scope
unless the cost warrants a change that preserves isolation and revocation.

#### Decisions to settle before the affected change

- **Publication.** Identify the MCP responsible for each contribution. The
  publisher uses the consuming domain's contract to describe its files.
  Keep the directory empty without a publisher. Remove any alternate
  discovery route independently.
- **Skills.** Keep build-time directories on the program and use the scoped
  contract for private packages. Independent per-link skill catalogs would
  need an explicit decision on identity, dispatch, conflicts and revocation.
  Leave that extension out of the proposed fix.
- **USD Scenes.** Only collection resources from active MCP providers can
  populate the gallery. Providers can scan repositories or curate earlier
  revisions. Hub identifies the serving publisher. USD resolves the exact
  content revision chosen by that publisher and checks the reader's access.
  Explicit file inspection is separate.
- **API shape.** Preserve partial discovery through supported metadata or
  an additive operation if a strict response cannot carry coverage.

The narrow fix uses the existing Factory, Hub and SDK. It needs domain-owned
declarations, a coherent serving decision and client refresh. It adds no global registry,
eligibility flag, generic publishing server, new file format or polling
loop per App. The wider work below is independently releasable.

#### 1. Reproduce each failure at the decision point

- Refresh origin, preserve concurrent work and record the starting pins.
  Refresh the installation inventory. Identify the selected
  deployment, profile, grants, direct or linked route, serving revision and
  declared roots for each case. Keep report details outside these documents.
  Compare a real App request with its equivalent MCP operation.
- For every affected path, name the deciding contract, the evidence it
  returns and the shortcut to rule out. Review the owner’s design before
  writing tests. Update that design before implementing a change.
- Build a reusable test case in the existing SDK fixtures and Hub integration
  tests. Give two callers different visibility. Include two roots on one
  provider, a second provider with the same display name, a nondefault branch,
  a linked runner and an unselected readable repository with matching files.
  Include one healthy provider and one whose reply can be held and released.
- Reproduce the Repo branch mismatch and contradictory Factory labels with
  deterministic component tests. Add checks at the service boundary as well
  as the rendering layer. Observe which owner received each request.
- Repeat with two links to the same repository, a third independent provider,
  an unsupported declaration and a valid declaration outside one reader's
  limits. Check the domain directory and native selection separately. Retarget
  an n8n link while its previous checkout exists. In Sim, remove a pinned
  preview and provide a plausible replacement from a different root. Keep
  the proof and skip a change if a contract already prevents the failure.

Pair each reproduced defect with a successful control. Keep both as regression
tests. For each suspected issue, record a reproduction, a verified constraint
or the specific blocker. Continue with independent fixes.

#### 2. Preserve decisions through the SDK and Hub

The following changes can advance independently after step 1.

##### Publication contracts

Use the existing typed MCP resource and Hub serving provenance contract.
Keep the common SDK responsible for attaching typed metadata, requesting
the serving identity and verifying its shape on discovery. Extend the
ordinary fixed resource builder just enough for a domain to supply its
own declaration. Keep wire types usable with the owner's `contract` feature.
Keep transport and hosting dependencies on the server side.

- Remove the SDK's closed `publication::Profile` list and the
  `rhai_scenarios` and `ontology_provider` shortcuts. Move the scenario
  declaration, parsing, entry rules and schema version to Sim's contract.
  Move the OKF directory profile and path constraints to Ontology's contract.
  Other publishers import only the owning contract they need. Check the
  dependency graph before choosing the first publishers.
- Keep shared ontology roles and the shared Rhai script, context and validator
  links. Only a registered script link establishes a provider's Rhai host
  capability. A directory may describe scripts without hosting any. Derive
  ontology roles from typed declarations. Keep the aggregate's supported
  protocols separate from the caller's current providers.
- Distinguish an unrelated resource from an invalid or unsupported declaration
  of the expected kind. Withhold the affected contribution and preserve
  partial status. Never interpret a newer schema as the current version.
- Introduce a third, unrelated publication in an external test provider.
  Require it to publish and consume two roots through the public API with
  Core, SDK and Hub pinned and unmodified. Verify direct and delegated
  reads, withdrawal and grant changes. Refuse a provider-supplied serving
  identity. A new kind must require no shared enum, dispatch case, dependency
  or special Catalog code. Keep the test in the ordinary contract suites.

Switch producers, readers, fixtures, instructions and pins together. Remove
the old profile paths. Do not introduce a parallel registry, service or
second discovery protocol.

##### Discovery coverage

Start with the [SDK](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk/DESIGN.md#composing-providers)
and [Hub Apps host](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#apps-host).
Keep the failures from every page of a list alongside its successful items.
Preserve the caller, profile, selection and request generation. Distinguish a
complete empty answer from a pending or unavailable one. Do not expose the
identities of providers the caller cannot see.

- Home renders usable cards immediately and updates when providers respond.
  Direct entry with unresolved discovery offers a bounded retry without
  granting entry. The App bridge preserves coverage within the App's scope.
  Reuse the live Catalog's handling of partial results and invalidation.
- In the [CLI](https://github.com/VeoveoAI/veoveo-hub-sdk/blob/main/crates/veoveo-hub-sdk-cli/DESIGN.md),
  give automation a machine-readable way to detect partial output. Preserve
  established JSON shapes where required. Ensure the model client can refresh
  its tools when the list changes and knows when discovery is incomplete.
- Use the shared client to reopen a completed listen and reconcile the
  inventory after it opens, including after reconnect. Refresh skills on
  composition changes even when tool names and skill addresses stay the same.
  An explicit request for current tools must bypass a stale local page
  even if the client missed the signal. Keep Hub's upstream caches.
- Recheck access and selection on refresh. Exercise both change notifications
  and reconciliation after a missed update. Discard superseded replies,
  cached choices and protected details on withdrawal. Retry only missing work
  with bounded concurrency. Measure first usable result separately from completion.

##### Serving state

[Factory inventory](https://github.com/VeoveoAI/veoveo-hub/blob/main/crates/veoveo-hub/DESIGN.md#factory-inventory)
must distinguish a known instance, requested tip, applied program, linked
content, readiness and actual serving revision. Have Factory derive the
answer once. Keep a previous revision visible as serving only while the
owner confirms it. A branch with some healthy runners needs per-link results.

On replacement, retire the previous serving claim. Match registration or
resume to the same restart as the applied program and any linked revision.
A deployment ID can survive a restart. Until the facts agree, keep the
source unavailable and the wait unresolved unless the owner reports failure.
Publish the agreed state through the existing change mechanism whichever
fact arrives last. A later notification alone cannot prevent an incorrect
first read. Check withdrawal, failed starts and delayed messages from the
previous process. Keep unchanged runners available.

Use the same evidence in [Console](https://github.com/VeoveoAI/veoveo-mcp-console/blob/main/crates/veoveo-mcp-console/DESIGN.md#the-factory-app),
Repo activity and CLI status. Remove unconditional serving labels and
inferences from applied or linked revisions. Preserve exact standalone waits.
For a linked rollout, check both program and content on the intended runner.
Retain acknowledged push receipts across a failed wait. Never republish just
to check the outcome.

Verify R1–R4 across the owner, App and CLI. Exercise both restart orders
in R6 before relying on a source binding for domain qualification.

#### 3. Prove publication and remove the Ontology bypass

After the [publication contract correction](#publication-contracts), demonstrate
the entire path with real publishers using the Ontology and Sim contracts.
In [K10](QUALIFICATION_CHECKLIST.md#k-skills-and-groups), exercise
multiple roots per extension, including skills and knowledge collections on
one provider. Directory names carry no activation authority. Run the following
sequence on a candidate deployment before marking the reference App qualified.

| State | Expected observation |
|---|---|
| Files readable, no declaration | Repo can inspect the files. No contribution appears in the domain directory, suggestions or current search. |
| Declaration pushed, build pending or failed | The push alone cannot make a new contribution appear. Show only a still-serving prior binding, if one exists. |
| Selected MCP serving, Repo browsing unavailable | With native access intact, both a person starting at Home and an agent using MCP find the named source. Neither needs a repository list or a saved URL. |
| Published root contains only drafts | Review opens the applied revision. Current search excludes all drafts. Also test a separate stable term to prove search works. |
| Branch changes or declaration is withdrawn, files still readable | Discovery follows the new selection. Remove stale choices. An exact historical citation remains subject to fresh native checks. |
| Native grant revoked and restored | Recheck open views, bookmarked records, derived evidence and exports. Restore only what becomes readable again. |

Verify the repository, selected branch, serving revision and declared root.
Check the publisher's OKF declaration in the Hub resource list,
then `ontology://domains`, then the App. Trace the scenario declaration to Sim's
`list_projects` in the same way. Keep the existing `ai.veoveo/knowledge`
search and retrieval contract. A copy or a historical pin cannot qualify
the original serving identity.

Keep each offering's provider, deployment, repository, branch, revision
and root through selection and revalidation. Respect existing stable domain
addresses. When an address is ambiguous, withhold that choice and surface
incomplete discovery. Let unrelated publishers remain usable. Where the
operation requires an exact choice, carry the selected offering through
the UI and MCP request. Never resolve a tie by list order. Require complete
coverage for a claim that depends on the entire collection.

In [Ontology](https://github.com/VeoveoAI/veoveo-mcp-ontology/blob/main/crates/veoveo-mcp-ontology/DESIGN.md#finding-a-domain),
carry coverage through the domain directory and every page. Render available
publishers as they arrive and allow navigation while another loads. Remove
the repository picker, the `browse_review` tool and its declarations, folder
hints and guidance that teaches agents to enumerate repositories. Remove only
the dependencies and delegated permissions made redundant by this change.
Replace tests that require the bypass with the sequence above.
Preserve exact review, search within a revision, the graph, claims, evidence,
worlds, keyboard navigation, deep links and browser history. Keep the Catalog
class map distinct from authored domain discovery.

Require R5, R6, K10 and L27 for both callers. Separately verify that
Sim's existing project discovery lists only declared scenario roots. Keep
explicit scenario execution and retained run inspection independent of browsing.

#### 4. Align Repo and USD with the source the caller chose

[Repo](https://github.com/VeoveoAI/veoveo-mcp-repo/blob/main/crates/veoveo-mcp-repo/DESIGN.md#the-gallery)
can fix branch selection after step 1. Resolve the file browser's branch or
immutable revision once. Use it in the selector, gallery, history links,
previews, pagination and MCP requests. Make a missing choice explicit. Remove
silent `main` defaults in browser and server. Discard results for an earlier
selection and leave exact historical links pinned. Browsing a branch cannot
change which deployment a caller uses.

Change [USD Scenes](https://github.com/VeoveoAI/veoveo-mcp-usd/blob/main/crates/veoveo-mcp-usd/DESIGN.md#the-scene-browser)
and Repo together. Apply the publication rule in both gallery modes.

- Define the scene collection in USD's typed contract using existing MCP
  resources and serving provenance. Exercise two published roots and an
  unpublished file in the same repository. Check native access to contributors
  before delivering a preview.
- Replace both gallery modes' repository sweep. Review all `list_scenes`
  callers and retire the global `all` shortcut together with their guidance.
  A file selected in Repo can open in the viewer without adding it to
  discovery. An empty publication list leaves the gallery empty. Mark
  incomplete discovery and never substitute a branch tip.
- Remove Repo's independent rules for singleton and folder-named stages.
  Repo displays ordinary files and directories. USD alone interprets
  scene composition and supporting layers.

Verify R7 and R8. Retest M26–M28 and M31 for navigation, layers,
access and performance. Measure first cards independently of preview rendering.
Keep the M26 target of usable cards within two seconds on nine of ten warm loads.

#### 5. Check linked workflows and presentation data

- [n8n](https://github.com/VeoveoAI/veoveo-mcp-n8n/blob/main/crates/veoveo-mcp-n8n/DESIGN.md#the-overview-app)
  carries step 2's coverage through the overview, Computer and tool picker.
  Check link statuses independently with bounded concurrency. Keep healthy
  workflows usable during a failure. Carry the selected link, repository
  and tracked branch to the editor. Revalidate the selection and the local
  checkout before applying drafts or writing back. A changed selection
  requires a fresh choice. Protect existing work on a mismatch.
- [Sim](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/main/crates/veoveo-mcp-sim/DESIGN.md)
  checks whether the selected model authorizes a newer presentation manifest.
  Trace the exact model, provider, root, revision and asset identity. If
  `presentation_head` can select a different source by repository alone,
  require the owner's binding or omit that preview. Preserve pinned execution
  inputs, retained results and separate execution controls.

Use R9 and R10 to rule out a wrong checkout, an unintended write or a
change to execution. A verified constraint that already prevents a failure
satisfies that case. A test that could not run stays open.

#### Extension · Provider-owned previews

Plan this after the current corrections. Keep R1–R12 and their release
sequence intact. R8 still removes duplicate scene interpretation and R10
still protects historical inputs.

A consumer should be able to show a new provider's preview without
learning its file layout or conversion process. Start with standard MCP
resources and resource links. Use icons for simple identification. When
clients need to tell a thumbnail from a cover or a richer view, agree on
the smallest optional resource metadata extension that describes this
relationship. Check existing types before adding fields. Keep it usable
by providers that render their own previews.

- The selected MCP decides which object the preview represents, how to
  convert it and when it is valid. It may return an existing authorized
  resource, use its own renderer or delegate file rendering to
  [Thumb](https://github.com/VeoveoAI/veoveo-mcp-thumb/blob/main/crates/veoveo-mcp-thumb/DESIGN.md#domain-contract).
  Use [Artifact](https://github.com/VeoveoAI/veoveo-mcp-artifact/blob/main/crates/veoveo-mcp-artifact/DESIGN.md)
  for retained output when appropriate. Use the existing Task lifecycle
  for explicit, expensive generation. Listing resources never starts a job.
- Factory and Hub continue to select the serving deployment. Providers
  advertise through the ordinary MCP surfaces. Keep the selected object,
  revision and rendering inputs bound to the result. Recheck access to
  sources and output on each read, including cache hits. A preview link
  conveys no grant. Keep private payloads out of public descriptors.
- Repo and other Apps render authorized references through their existing
  bridge. Remove domain-specific package parsing from generic consumers.
  Keep package verification and execution evidence with the domain.
  Do not add a filename convention, repository scan, default branch,
  service registry or renderer dispatch table to Hub.
- Show the object immediately. Fetch visible previews in bounded batches
  and distinguish ready, pending and unavailable results. Drop late replies
  on selection change, withdrawal or revocation. A missing preview leaves
  the permitted file or resource usable.

**Acceptance for the extension.** Exercise an external provider with its
own conversion and a second provider using Thumb. Keep Hub and Repo fixed
when adding the external provider. Compare App and MCP reads with two
readers, a cached result, a changed selection, a withdrawn provider and a
revoked source grant. Confirm that no hidden object is revealed, no stale
image returns and navigation works while rendering is delayed. Check that
execution pins and retained evidence are unchanged.

#### 6. Make the checks durable and qualify the release

Start the review and test work with step 1. Exercise the SDK fixtures in
parallel with step 2, then qualify it against the common discovery and serving
contracts. The Repo selector and the two investigations can proceed independently.
Apply the following release sequence to each affected group of components.

1. Put each failure case in the owner's normal test suite and exercise
   its client through the public contract. Run the checks
   in existing CI. Verify the review is discoverable from standalone checkouts,
   the SDK and generated MCP and installation templates. Check the diff for
   clients, caches, retries and recovery paths that can bypass the owner.
   Exercise Task completion in R12. Remove obsolete examples and agent advice.
   Update the architecture diagram when an approved boundary changes.
2. Run formatting, lint, contract-only builds,
   component tests and direct and linked integration tests. Run the full Hub
   suite on Linux with PostgreSQL 19. Check both the positive and negative
   paths without a model. Publish reviewed SDK and owner contracts first,
   then update dependent pins and rebuild affected callers, CLI and providers.
   Check the actual dependency graph before each release, including downstream
   users of Repo, USD and Sim. Test the resulting set together.
3. Use the Veoveo CLI to preflight and inspect the installation plan,
   including locks, grants and unrelated changes.
   Apply only the reviewed scope. Exercise an isolated Factory selection
   first. Verify exact serving revisions, declarations and readiness before
   switching a reference profile. Remove obsolete routes and grants in the
   same cutover. Never retain repository enumeration as an outage fallback.
4. Use separate authenticated Chrome profiles and reuse a single
   debugging connection. Compare actual navigation with
   direct and delegated MCP requests and CLI output. Include a reader with
   fewer grants. Run R11 with a view open, then restore the test grants and
   selections. Measure time to first usable content and complete discovery.
   Exercise navigation during a held response, withdrawal and recovery.
5. Halt promotion if the serving binding differs from the approved one,
   an unavailable owner appears to have answered, protected content
   survives a fresh access check or a write targets the wrong source. Withdraw
   the affected selection or restore a verified compliant revision via the
   same installation and Factory process. Reconcile acknowledged operations
   before retrying. Verify the resulting state with both readers. Keep a
   feature unavailable if the only previous version reintroduces the bypass.

Keep synthetic results, component tests, integration runs and deployed checks
separate in the report. Record the command, selected and served identities,
authorized scope, coverage, timings, expected and observed effects and recovery.
Keep private installation evidence outside the public documents.

Close the wider rollout when R1–R12, K10, L19, L27 and affected domain regressions pass.
A pending publisher keeps its part open.
The wider ontology goal also requires the [paired experiment](#paired-experiment).
After all deployed prerequisites pass, verify registered connection names
and original resource URIs deterministically. Only then run G11 in OpenCode
with `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro` and record model results separately.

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
[§32](#32-ontology-and-evidence-driven-learning), using distinct authored rules with a shared runtime.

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
