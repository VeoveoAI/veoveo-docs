# Qualification Checklist

Every feature of the factory-sandbox installation that must work, how to check it, and
where it stands. People and agents use the same list. The design is in
[ARCHITECTURE.md](ARCHITECTURE.md) and the `DESIGN.md` files it maps; what is next is
in [PLAN.md](PLAN.md).

Rules:
- **Status:** `proven`, `partial`, `pending`, `failed`, or `component` (proven by
  repository tests only, not on the deployment), with at most one sentence of what
  proved it.
- **Order:** component tests, then deployed probes, then one model-driven acceptance.
- **Model calls:** none during iteration. The final acceptance names one model
  explicitly, the one the installation's Computers use, and substitutes no other.
- **Evidence:** facts, not "done". A run of a check names the command or tool, the
  identities (digests, revisions, sandbox IDs) and the timings; this list keeps only the
  status and what proved it.
- **Fake providers** (the Media fixture) produce synthetic data. They prove routing and
  storage, not real inference or valid media.
- **Secrets:** never in evidence or here. Keep signed URLs, tokens and passwords out.

Installation under test: the reference installation.

## A. Identity and administration

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| A1 | A person signs in to Hub | Browser PKCE login with Entra | Access token and refresh token issued; refresh rotates | proven for an administrator through the `opencode` client |
| A2 | An administrator uses the admin routes | `GET /admin/local/control-plane` with an Entra `administrator` app-role token | 200, through rule `installation-administration` (`roles: [administrator]`), with no per-person rule | proven |
| A3 | A member without the role is refused | Same route as a member | 403 | proven: a fresh sign-in after the roles were removed in Entra carried no roles and got 403; a session signed in before the removal kept its roles on refresh for up to seven days (see H8) |
| A4 | A server acting for its caller is refused on admin routes | Hub test `calls.rs` | 403 | component |
| A5 | Admin publication round trip | GET, edit, PUT `/admin/local/control-plane` | `applied`, new revision, change visible | proven |
| A6 | An administrator ends a person's sessions | `DELETE /admin/local/people/{email}/sessions` as an administrator; an unknown email; a member through Console | 200 with the sessions ended and the Computer stopped; the person's Hub calls and Lore stop; their next sign-in works; 404; 403 | proven: the sessions ended and the Computer stopped, the next sign-in worked, an unknown email got 404 and calls through Console got 403 |

## B. Computer

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| B1 | First entry creates the Computer from the current template | Open `https://{host}/computer` | Computer Ready on the template's image; no device login | proven in the browser: sign-in led to the start page with what's new, then OpenCode |
| B2 | A stale Computer link repairs itself | Reload an old `/computer/c/…` URL after its sandbox is gone | 303 to `/computer`, then setup, then the Computer; background requests stay 503 | proven: background requests got 503 and the reload reached the same link with a new sandbox |
| B3 | Lore works with the one Hub login | In the Computer shell: `lore repository list "$VEOVEO_LORE_REMOTE"` with no flags | exit 0 and no login prompt; OpenShell logs no credential endpoint mismatch | proven: the plain command in OpenCode's shell exited 0 with no login prompt |
| B4 | A new assignment works at once | An admin assigns a repository, then the person clones it | Clone succeeds within seconds, without waiting for the 300 s token lifetime | proven: the first clone after a share succeeded at once, its token minted on that request |
| B5 | A removed assignment stops | An admin or owner removes it, then the person clones again | Refused within the Computer's reuse of that repository's token, at most 240 s | proven: the clone was refused within the 240 s bound |
| B6 | Lore access survives a restart | Restart the Computer, then `lore repository list` | exit 0 | proven: after a restart the list named the person's repositories, and a second person was refused the first person's |
| B7 | Artifact objects through the single host | From the Computer: Artifact upload and download via `{host}/artifacts/…` | Byte counts and SHA-256 match; no other hostname used | proven: upload and download from inside a Computer, as the person, matched by SHA-256 on the single host |
| B8 | Many repositories | A person reaches many repositories | Every clone works; no token grows with the count | proven: 200 repositories shared through one group were listed and cloned with no failure, one token per repository |
| B9 | Large push through the proxy | Push one file over 16 MiB, and about 500 files | Push succeeds; time it | proven: a 17 MiB file and 500 files pushed, and a fresh clone matched by SHA-256 |
| B10 | The platform puts nothing in the home | A fresh Computer: `echo ~` and `ls -A ~` | `~` is `/sandbox`; only OpenShell's `.openshell-initialized` and what programs created themselves | proven: `~` is `/sandbox`, holding only OpenCode's own directories and `.openshell-initialized` |
| B11 | Restart keeps the home | Create a file, an unpushed Lore change and an OpenCode session; restart | All three present; same URL; only running programs and `/tmp` gone; time it | proven through Hub; a slow-stopping Computer is proven only at the OpenShell level |
| B12 | Any client learns of a new version | Publish a template with a release note | `console__computer`'s description changes mid-session; the call reports running, current and what's new; the same status over HTTP from a shell in the Computer; the start page lists it | proven: a new note showed on `/computer/version` and in `console__computer`'s description inside the Computer within seconds |
| B13 | An idle Computer is collected | Leave it idle past `computers.collectAfter`, then enter | Sandbox gone, home kept; entry creates the current version; what's new shown once | proven: an idle Computer was collected with its home kept, and entry recreated it with the file and the OpenCode session |
| B14 | A failed new version is diagnosable | Publish a template whose image cannot start, then restart | The cause is shown; the previous version stays recorded; the home is intact | proven: the status page named the readiness failure and kept the previous version, which served again, and the home |
| B15 | Restart is quick | Measure stop, create and first page | Seconds, not minutes | proven: stop and replacement each take seconds |
| B16 | Signing in again keeps a running Computer working | Sign in from a second browser while the Computer runs; call Hub and Lore from it | The browser joins the Computer's custody: no handoff, and Hub and Lore keep answering | proven: a second browser's sign-in joined, and a process started before it kept calling Hub and Lore |
| B17 | Many open connections to a Computer all open | 40 concurrent event streams (`…/api/event`) from the Computer's page | All 40 open within a second | proven: 40 of 40 opened within a second |
| B18 | OpenCode searches files | OpenCode's `GET /api/fs/find` in a Computer | 200 with the matching files | proven: 200 with the file found |
| B19 | A Computer fetches packages and clones, and its credentials stay bound | In a Computer: `git clone` from GitHub; `cargo add` and `cargo check`; a Hub placeholder sent to another host | Clone and cargo exit 0; the placeholder refused | proven: the clone and cargo succeeded and the proxy refused the placeholder sent elsewhere |
| B20 | A server repository made from the template builds in a Computer | Plain `cargo check --all-targets` in a clone of a template repository, with no override | Exit 0 | proven: exit 0 from cold |
| B21 | Many long-lived requests into Hub all open | 120 concurrent event streams (`…/api/event`) from the Computer's page, each a request into Hub's sandbox | All open; no relay claim times out | proven: 120 of 120 opened within half a second |
| B22 | A credential refresh keeps open connections | A day of supervisor logs from sandboxes on the current OpenShell | No credential install fails closed, no connection closed as stale; a refresh between a poll and its fetch installs in place | pending: the refresh between a poll and its fetch is `component`; the day of logs is pending |
| B23 | A chat that quotes a credential placeholder keeps working | A chat whose history holds a placeholder, as from printing the environment; send another message | The model answers; the supervisor refuses no request body | proven: after a Computer update, such a chat's model calls were served and none refused |
| B24 | A supervisor change offers every Computer an update | Change the gateway's supervisor or runtime image; read `console__computer` in a running Computer | `updateAvailable`; what's new names the supervisor and runtime images; after a restart, none | proven: a running Computer read `updateAvailable: true` naming the supervisor and runtime, then `false` after a restart |

## C. Repositories

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| C1 | Whoever creates a repository owns it | In OpenCode: `console__create_repository {name}` | Returns `{id, name, remote}`; the next plain `lore` push works with no admin step | proven |
| C2 | Nobody claims another person's repository | Second person calls with the first person's `id` | 409 `repository-claimed` | proven: 409 and the control plane unchanged |
| C3 | An interrupted create completes | Repeat the call with the returned `id` after a failure | Registered once; no duplicate | component |
| C4 | An owner shares with a person | `console__share_repository {repository, person: <email>, access: member}` | The person lists, clones and pushes it within seconds | proven: listed at once, cloned on the first try and pushed |
| C5 | Sharing is refused where it should be | A member shares; an owner demotes themselves; an unknown email; no subject | 403, 409, 404, 400, each saying what to do | proven |
| C6 | An owner shares with a group | `console__create_group`, `console__set_group_member`, `console__share_repository {group}` | Members clone and push; a member cannot change the group | proven: members cloned and pushed, and a member's change of the group got 403 |
| C7 | Removal from a group stops access | Remove the member | Refused within the 240 s bound of B5 | partial: K3 shows a removed member refused once the cached token expires; the 240 s bound itself was not measured |
| C8 | A member's push is served | A member pushes a branch of a shared server repository | The factory builds and serves it as theirs | proven: served with no restarts and read by the member through `console__status` |
| C9 | `lore repository create` makes its creator the owner | In a Computer: `lore repository create "$VEOVEO_LORE_REMOTE/<name>"`, push, clone | Listed at once; the first push and a clone work; Hub records the creator as `owner` | proven for two people |
| C10 | Only an owner deletes | A member, then the owner, runs `lore repository delete` | The member is refused; the owner's deletion removes the repository from Lore and Hub | proven: the member refused, and the owner's deletion left Hub answering 404 |
| C11 | A Lore group is a group everywhere | A member grants their artifact `admin` to a group; its owner grants it on; the owner, made a member, tries again | The grant and the onward grant are served; as a member, Artifact refuses for want of admin access | proven for two people |
| C12 | Members share, and share links stay the installation's | A member lists Artifact's tools, then creates a share link | `grant_artifact`, `revoke_artifact_grant`, `decide_access_request` listed; the link refused by the Hub | proven |
| C13 | Owners delete groups | A member who is no owner deletes a group; its owner deletes it while it is a repository's one owner, then after another owner is added; the former member reads an artifact's grants held through it | 403 `group-owner-required`; 409 `group-owns-repository`; deleted, the repository's group assignment gone, and Artifact refuses for want of admin access | proven for two people |
| C14 | A reader clones and cannot push | An owner shares a repository with a person as `reader`; the person clones, then pushes | The clone works; the push is refused by Lore for want of `write` | proven; the client reports the refusal as a stream reset rather than a denial, a follow-up |

## D. Factory serving (Stage 1)

Time is the reference server. Record per push: stop, start, fetch, build and server
startup times, from `console__logs` timestamps.

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| D1 | Watch as the person | `console__watch {repository}` | Hub subscribes as the caller; the watch survives Lore `ABORTED` | proven |
| D2 | First push serves `main` | Push `main`, then poll `console__status` | BuildKit builds `openshell/image/`; the image comes from the local registry; the sandbox is Ready; `servingRevision` = the pushed revision; `time__*` tools appear | proven |
| D3 | Factory instance reaches PostgreSQL | One `time__*` call that uses the database | Works, verified against the platform trust bundle with no `sslrootcert` (decision D1) | proven |
| D4 | Same image and policy push restarts | Push a source change | Same sandbox ID; restarted, not recreated; incremental build | proven |
| D5 | Policy change recreates | Push a change to `openshell/policy.yaml` | New sandbox, empty disk; no `UpdateConfig` call | proven |
| D6 | Second branch, second data environment | Push `dev/<user>/x`; `console__select` it for `time` | Separate database `dev_<user>_x_<8 hex>`; every chat of that person follows; `select null` returns to `main` | proven |
| D7 | A broken build is diagnosable | Push code that fails to compile | The branch's server exits at start and OpenShell restarts it with back-off; `console__status` shows its `exitCode` and `restartCount`; `console__logs` shows the error; a fixing push serves again. A failed image build or create is `failed{stage}` and leaves the sandbox serving as it was | proven: the exit code, restart count and compile error were shown, and the fix served again |
| D8 | A crash at startup is diagnosable | Push a server that exits at startup | Status shows the exit code and restart count; logs explain it; a fixing push recovers | proven |
| D9 | Branch deletion removes its instance | Delete the branch in Lore | The instance, sandbox and providers are removed | proven |
| D10 | Soft caps warn | Exceed `instancesPerUser` (4) | A warning in status; nothing refused (`enforce: false`) | proven |
| D11 | Recovery | Restart Hub; restart Lore; reboot the node | Watches resume; instances serve again with no manual step | proven for Hub and Lore restarts; a node reboot is pending |
| D12 | A watch outlives idle time | Push to a watched repository more than 2 h 13 min after its last push | Applied within seconds | proven: a push after more than 13 hours of idle was applied within seconds |
| D13 | A removed sandbox is reported | Delete an instance's sandbox outside Hub, then push | Status names the missing sandbox as `failed{stage: create}`; the push creates it again | proven |
| D14 | A slug belongs to one repository | Push another repository whose server keeps a slug that a served repository uses | Its registration is refused, saying so in its logs; the served one keeps serving | proven |

## E. Platform services

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| E1 | Services registered and routed | `veoveo-hub-sdk-cli tools` as the administrator | `artifact__*`, `media__*`, `embedding__*`, `console__*` listed | proven |
| E2 | A service registers again after its registration is abandoned | Keep the service down past Hub's 60 s registration grace while Hub runs, then let it start (a Hub outage alone abandons nothing) | It registers again by itself with a new client; its tools route; no manual file moves | proven: Artifact, Media and Embedding each registered again by themselves with new clients, and their tools listed |
| E3 | Embedding runtime on the GPU | Embedding `/readyz` | `ready` through the runtime | proven |
| E4 | Media through its fixture provider | One Media call | Routed and stored; the output is synthetic fixture data | proven: routed, stored and downloaded with the same SHA-256; synthetic fixture data |
| E5 | Hub always reaches its servers | Hub restarted, then two people list tools in parallel after each of five membership changes, then a group is deleted | Every call served; Hub logs no WARN; the forwards Hub holds into servers fall back to its long-lived streams | proven: every step served with no WARN |

## F. Installation and operations

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| F1 | Our images come only from the local registry | Pod image references and kubelet events | `registry.veoveo-system.svc.cluster.local:5000/veoveo/…`; public images pinned by digest | proven |
| F2 | A single public host | DNS, and the routes of the installation's tunnel | Only the installation's host; S3 under `/artifacts/`; no separate object-store name resolves | proven |
| F3 | Script clients are not blocked | Python default User-Agent to `/oauth/token` | Hub answers (JSON 400), not Cloudflare 403 1010 | proven |
| F4 | A config change needs no sandbox recreation | Rerun Hub's config seed on the same claim, then restart Hub | Files replaced; the claim and sandbox are kept | proven: the installer's apply replaced Hub's files on the same claim and kept its sandbox |
| F5 | Hub's Lore CLI trusts Lore's TLS | A factory watch reads `openshell/` | Read succeeds | proven through D2 |
| F6 | Fresh install order | Follow the installation docs from empty | Lore is Ready after Hub serves its issuer; Hub needs no Computer template at start | pending (next fresh install); Hub reading the template at entry is proven |

## H. Security controls

Plan section 11. What an installation configures for the security of AI agents, from an
assessment against the NIST AI RMF. The section sits before G because G stays last.

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| H1 | A content guard inspects what the agent sends to its model | Attach supervisor middleware to the Computer's model endpoint; send one chat with content the guard refuses and one without; stop the middleware service and send again | The first refused by the middleware, the second answered; the middleware never receives the model credential; with the service stopped, the request is blocked | pending |
| H2 | Interceptors hold sandboxes to the installation's rules | Register a gateway interceptor; create a sandbox with a policy outside the approved one; attach a provider that breaks a rule | The approved policy is applied, or the operation refused with its reason; the refused change is not committed; `post_commit` observes the committed ones | pending |
| H3 | Policies stay within the installation's boundary | `openshell-prover` boundary check of the Computer and factory policies against the installation's boundary policy; then a policy widened past it | The installation's policies pass; the widened one is reported with the access it adds | pending |
| H4 | Sandbox events reach the audit destination | Enable OCSF JSON export on a Computer and an instance; make a request their policy denies | The denial arrives at the destination of Hub's audit export as an OCSF event naming the sandbox, the program and the endpoint | pending |
| H5 | Audit records are sealed | Make an administrative change and a tool call; read their records and blocks through Hub's audit routes | Both records in a signed block whose Merkle root and ML-DSA-87 signature verify; an `UPDATE` of a record refused | pending |
| H6 | Sealed blocks are exported | Configure S3 export with Object Lock, and OTLP; seal a block | The block delivered to both, with receipts; the downloaded bytes reconcile with the block's SHA-256; the S3 object cannot be overwritten | pending |
| H7 | A branch's audit records are sealed | A server served from a branch writes audit records in its data environment | The records sealed and read with Hub's audit | pending (design) |
| H8 | A role removed in Entra stops a live session | Remove a person's role in Entra while their session lives; call an administrative route | Refused within a bound the design states, without a new sign-in | pending (design) |
| H9 | The local registry admits only its builders | Push an image to the registry from a cluster workload without the registry's credential, then pull as a node | The push refused; the pull and the factory's builds work | pending |
| H10 | An MCP rule matches a tool's arguments | A deny rule on one argument value of an allowed tool; call the tool with and without the value | With the value refused by the proxy; without it answered | pending (upstream) |
| H11 | Response middleware reads a streamed model response | Response middleware on the model endpoint; a chat with a streamed completion | The middleware receives the streamed body and its decision applies | pending (upstream) |

## I. Apps and server surfaces

Plan section 13. Hub as the MCP Apps host, the HTTP a server serves besides MCP, and
n8n as a contained server. The section sits before G because G stays last. I16, the
editor that acted as n8n's owner for every person, is withdrawn by plan section 14.

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| I1 | An app opens at its direct URL | Open `https://{host}/apps/time/{page}` signed in, then signed out | Signed in: the app renders full page for the person's selected branch; signed out: sign-in, then the app | proven signed in: Time's App rendered full page; the signed-out redirect is not exercised |
| I2 | An app runs on the sandbox origin, not Hub's | Inspect the frames of an open app; from the app's script, read `document.cookie` and fetch a Hub route | The proxy frame is on `sandbox.apps.{host}` and the app's inner frame has an opaque origin; no cookie, and the fetch carries no session | proven for the frames: the proxy is on the sandbox origin and the inner frame's origin is `null`; the app's own cookie read and fetch are not run |
| I3 | An app reaches only its own server's linked tools | From an app, call a linked tool, an unlinked tool of its server and another server's tool; read its own and another server's resource | Only the linked tool and its own resource answer; the rest are refused by Hub | proven |
| I4 | Apps keep Tasks and reactive wakes | Start a Task from an app, poll it and cancel it; change a resource the app subscribes to | The Task runs and cancels; the app wakes and reads the new state | proven: a Task from Time's App completed and another cancelled, and new events woke the view with no timer |
| I5 | A factory instance's public route is reachable | Push a branch whose server declares a public route; call its public URL from outside | The registration response names the branch's public base; the call reaches that branch's instance and no other | proven: n8n's hooks reached its instance from outside, answering with the workflow's response, and paths outside the prefix got 404 |
| I6 | A server's app origin forwards to its authenticated routes | Open `https://{slug}.apps.{host}/` with and without the declared permission | With it: the selected instance answers with a forwarded token; without it: refused; the origin's cookie never reaches Hub's host | proven with the permission: n8n's server verified the forwarded token; the refusal without it is `component` |
| I7 | The wildcard name serves every app origin | DNS and TLS for `sandbox.apps.{host}` and a new `{slug}.apps.{host}` | Both resolve through the tunnel to Hub with a valid certificate, with no DNS change for the new slug | proven for `sandbox.apps.{host}` with the wildcard certificate; a server's own origin was served under it in I6 |
| I8 | An instance gets only the providers it requested and was granted | Request one granted and one ungranted profile in a branch | Only the granted provider is attached; the status names the ungranted one | proven |
| I9 | An instance calls a model | A server's model call through its granted model provider | Answered; the key never enters the sandbox | proven: a probe instance's model call was answered through `vv-factory-model` with only the placeholder in its sandbox |
| I10 | A person connects a service | Run the connect flow for an OAuth integration | The refresh material stays in OpenShell's custody; the instance's calls carry a fresh token; n8n never refreshes | pending |
| I11 | Strict binding refuses a typed secret | Send a request to a strictly bound endpoint with a literal credential instead of the placeholder | Refused by the proxy; with the placeholder, substituted and answered | proven with a dummy credential; over HTTP/2 the refusal is a stream reset without a denial event, a follow-up |
| I12 | n8n runs on the installation's PostgreSQL | Serve `veoveo-mcp-n8n` from a branch | n8n migrates without CREATE on the database; its tables belong to `server_n8n` | proven: every table in schema `n8n` owned by `server_n8n`, none in `public` |
| I13 | Workflows come from Lore | Push a workflow file; push its removal | Applied and active; then archived | proven |
| I14 | A run is a Task | `n8n__run` on a workflow; restart the instance mid-run | The Task completes with the output; after the restart the worker keeps waiting on the same execution | proven: a run completed as a Task, and a waiting run kept its Task across an instance restart and completed |
| I15 | n8n reaches Veoveo only through the bridge | A workflow's Veoveo Tool node calls a declared tool and an undeclared one | The declared call acts for the run's caller; the undeclared one is refused | proven |

## J. n8n editing and team workflows

Plan section 14. Private editing in each person's Computer, team workflows in repositories
linked into the n8n repository, and one runner for each environment and link. The section
sits before G because G stays last.

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| J1 | Access stops at a link | A parent repository with two linked repositories; read it as a person with a grant on the parent and on one link | The ungranted linked repository is refused, directly and through the link; with every grant, one tree | proven; a refused link fails the whole clone and the client misreports it, a follow-up |
| J2 | A runner admits only people with a grant on its repository | Call `n8n.{team}__run` as a person with a grant of their own, through a group, and with none | With a grant: the run; without: refused by the Hub, and the team is not listed | proven: served with a grant of one's own or through a group and refused without, and members run team workflows since the run tool declares no risk |
| J3 | Calls reach the right team's runner | Two linked teams; call each team's tools and read each `n8n://{team}/` resource | Each reaches its own runner; `tools/list` names only the teams the caller holds a grant on | proven |
| J4 | A team releases by merging in its own repository | Merge a workflow into a team repository's production branch | Its runner applies it as the merger and the Hub records the revision; the other team's runner does not restart | proven: the team's runner served the merged workflow within seconds and the other team's sandbox was untouched |
| J5 | Adding or removing a link adds or removes its runners | Add a team's link to the parent, then remove it | A runner starts for each environment, then each goes | proven, and the other runners stay untouched (J4) |
| J6 | A team's credentials stay in its runner | Grant a provider to one team's repository; use its placeholder in the other team's workflow | Only the granted team's runner holds the provider; the other's request is not substituted | proven: only the granted team's workflow called the model, and the other team's runner refused to start with the same mapping |
| J7 | Execution data follows who fetched it | Two people each start a run through MCP; a webhook starts a third | Each person reads only their own MCP run's data; everyone with a grant reads the webhook run's data; status and errors for all | proven |
| J8 | A person edits in their own Computer | Open the Computer's n8n; build a workflow, save it, push it | n8n opens the checkout's team workflows with the person as its owner; saving writes the files; no other person reaches it | proven in the browser: "Edit in my Computer" opened the person's own n8n with the team's workflows, and a saved edit was written to the checkout |
| J9 | The overview App summarises and opens the Computer | Open `/apps/n8n/overview`; choose Edit in my Computer on a workflow | Only the teams the person holds a grant on, with revisions, runs and failures; the person's own Computer opens n8n at that workflow | proven in the browser |
| J10 | No runner serves an editor | Request a runner's former app origin and the `n8n://editor` resource | Neither exists; only the server uses n8n's owner account | proven: the former origin has no app, the editor resource is refused, and the runners list no editor |
| J11 | Personal automations run while the Computer is on | A schedule in the Computer's n8n; leave the Computer on past the collection time | The schedule keeps firing until the owner turns the Computer off | proven for an hour: a kept-on Computer's schedule ran every minute in the same sandbox; past the two-hour collection time is pending |
| J12 | The Assistant works in the Computer | Ask the Assistant in the Computer's n8n to build a workflow | It answers with the Computer's model and runs its code in the person's Computer | proven in the browser: the Assistant built and verified a workflow with the Computer's model |
| J13 | The Assistant uses the person's Hub tools | Ask the Assistant in the Computer's n8n to call a Veoveo tool | It finds the tool among the person's Hub tools and calls it as the person; the Hub decides the call | proven in the browser for a read-only Time tool; the approval card for a changing tool is not tried |
| J14 | A workflow calls Hub tools from a list | Add a Veoveo Tool node in the Computer's n8n; check a runner's list | The Tool field lists the person's Hub tools in the Computer and the bridge table on a runner; a typed name still loads and runs | proven |

## K. Skills and groups

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| K1 | Servers and Hub declare and serve skills | `server/discover`; `skills/list` and `resources/read` from a Computer | The extension declared; every listed skill's bytes match its sha256 and size; Hub's own under `skill://veoveo/` | proven: every listed skill's bytes matched |
| K2 | A group member gets an artifact granted to the group, capped by their group role, and loses it when removed; a personal grant survives | Artifact grants to a group and a principal, then removal from the group | read; admin refused as `member`, allowed as `owner`; refused within seconds of removal; personal grant still reads | proven: removal refused within a second |
| K3 | A group member reaches a shared repository and loses it when removed | Lore clone and push as member, then removal | push works; clone refused after removal within the token reuse | proven |
| K4 | A Task's output is owned by the person who started it | `media__run` from a Computer (fixture model) | Artifact owner is the person; acting server Media | proven with synthetic fixture bytes |
| K5 | A running Task stops acting for a caller removed from a configured group | n8n workflow that waits, then calls a Hub tool; remove the starter from a group during the wait | The call after the wait refused because the caller's groups changed since the Task started; without removal it succeeds | proven for removal, the group's deletion and an owner downgraded to member; no change and an upgrade succeed |
| K6 | A Task answers only its person | From each person's Computer, `hub tasks get` of their own Task, then `tasks get` and `tasks cancel` of the other's | Own read works; the other's refused by the Hub; the other's Task completes | proven both ways |
| K7 | Nothing names a Work Context | Database schema, token claims, control plane, instructions | None | proven |
| K8 | No skill asks, whichever server it comes from: not when it loads, nor before a command while it is loaded | Use a factory server's skill from each client | No ask | proven in OpenCode: a factory server's skill and a template skill's shell command ran with no ask; n8n's Assistant is `component` |
| K9 | Discover a provider's runtime skills under the caller's current grants. | List as two callers in both orders, page, get the manifest and read a nested file. Revoke access at the source after warming the list, then repeat through the same session and a delegated call. | Only authorized skill names, descriptions, manifests and bytes are returned. A zero-lifetime result is rechecked on the next request. Embedded skills still work. | Passed through a local Hub for pagination across revocation, narrowed delegation, embedded skills and provider outage. In an isolated installation, two distinct native publisher identities served same-named skills through Sim. Signed service callers listed in both orders and verified the exact bytes. Revoking one source grant in an open session removed that guide while the other stayed readable. The stock CLI verified both guides again after restoration. A separately signed-in staging person verified initial refusal, both authorized manifests and nested file bytes, refusal of one source after revocation, and restoration in one open session. Each fixture owner removed the temporary reader share and verified owner-only access. On the reference installation, the signed Computer listed the embedded Sim delivery guide, fetched its matching manifest and read the declared file bytes. The signed Computer also listed 28 skills, including one authorized private package. The manifest from `skill` matched the listing, and both files read through `read` matched the pinned repository browse results. Reader revocation on the reference installation remains open. |

## L. Knowledge

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| L1 | Servers express the knowledge contract | `tools/list` and `resources/templates/list` from a Computer | `artifact__search_knowledge` and `time__search_knowledge`; each template names its collection in `_meta["ai.veoveo/knowledge"]` | proven (`artifact.artifacts`, `time.events`) |
| L2 | A new record is found by words at once and by meaning once its Task completes | Upload an artifact as a person; search by a word of its name; follow the Task named in the result's related-task `_meta` with `tasks get`; search with words it does not hold | Rank 0 by words before the Task ends; the Task completes; found by meaning | proven: found by words before the Task ended and by meaning at rank 0 after it |
| L3 | A person finds their image by a description and by another image | Upload a PNG; query with the same image, "a red circle" and a different picture of the same thing | Found each way | proven with synthetic pixels in valid PNGs and real inference on the GPU |
| L4 | Search shows only what the caller may read | Another person searches before, during and after a group grant, then with a personal grant | Not found; found; lost about a second after removal; found again | proven |
| L5 | Every hit reads back through its owner | `resources/read` of each hit's URI as the searcher | The record, for the same caller | proven |
| L6 | The contract is common: Time's events | Create an event; search by words, by meaning and with an image; another person searches | Found by words at once, by meaning after its Task; an image query answered from text records; never found by the other person | proven |
| L7 | Embedding takes media only by a valid signature | `embedding__embed` with a tampered signed GET | `source_refused`, zero usage, no URL echoed | proven |
| L8 | A person's index Task is theirs alone | The other person's `tasks get` of it | Refused | proven |
| L9 | Another server's write is indexed as the person, before it returns | `media__run` with the fixture provider | The run succeeds; its output found by words; Embedding reached as the person | proven for the delegated path; the fixture's synthetic bytes are not an image, so no vector is stored |

## M. USD, previews and the content domain

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| M1 | Lore's files reach the Hub alone, over TLS, with ranges | `GET /v1/repository/{id}/content/{address}` from the Hub; port 41339 from a Computer and a factory sandbox | Bytes; refused elsewhere | proven; the Hub refusing a wrong certificate and NetworkPolicy alone are not measured |
| M2 | The Hub's files route follows Lore's rules | `GET /lore/repositories/{id}/files/{branch}/{path}` | Identical bytes, ETag and 304, 206 and 416, a push live on the next request; no grant refused | proven; a real token sent directly on `RevisionTree` is `component` |
| M3 | A hostile file reaches only its own item | `hostile.html` in the Hub's frame, reads and navigations of the Hub, Apps and parent, by the Hub's log | Refused; the Hub's cookie does not arrive (401, against 200 from the Hub's page) | proven for the Hub in each person's browser; an App's cookie at a real app origin is **pending** |
| M4 | A token names one item for one browser session, and every request checks it | Another item, a grant removed, an expired token, renewal, a deleted repository | 404; 403 on the next request; a new token, the old refused; extended; 404 | proven; the 24-hour limit and 7-day retention are `component` |
| M5 | Files preview in the Hub's frame | Word, Excel, PowerPoint, PDF, `.glb`, `.step`, DWG, Photoshop, video, Markdown, image, HTML with siblings | Each renders; HTML runs as itself | proven; IFC, LAS, COPC, 3D Tiles and XML are not in the prebuilt package, and a video in `file-viewer` downloads whole first |
| M6 | The edge caches and changes nothing, and `file-viewer` calls nowhere | `cf-cache-status`, SHA-256, the network list | `DYNAMIC`; equal bytes; requests only to the origin, `data:` and `blob:` | proven |
| M7 | The GPU is an image's opt-in | `ENV NVIDIA_VISIBLE_DEVICES=all` in `openshell/image/Dockerfile`, against an image without it, under one factory template | With it the GPU and no Kubernetes claim; without it no device | proven: with it `nvidia-smi` names the card; without it no device |
| M8 | A cold build fits the sandbox | A new branch, an empty disk | Serves, no out-of-memory kill | proven within the sandbox's 8 GiB |
| M9 | The USD server reads as the caller | `usd__list_scenes`, `usd__inspect_stage` on all nine scenes, as a person with a grant and as one without | Reports; the person without a grant gets 403; a bad path refused before any read | proven |
| M10 | A render draws on the GPU and lands in Artifact | `usd__render_stage` with time, camera and variants, in a factory sandbox, Embedding called in a loop | PNG, metadata naming its source, found by meaning; Embedding answers | proven; a stage with a layer outside the repository fails with its reason |
| M11 | The viewer works through `/view/` | Nine scenes; prims, variants, payloads, time, cameras | Each works on WebGPU in the frame | proven; `Camo` draws its texture without the camouflage |
| M12 | A live variant ends as a fresh stage does | Dump a live switch against a stage opened with the selection; the browser reads what it names | No difference in prims, transforms, meshes, materials | proven |
| M13 | A Lore file's URL names no profile and is the link a person shares | Every `/lore` route with each profile's token and an exchanged one, with none, another audience's and a forged one; the profiled spellings; a browser opening a file, a pinned file and a folder; the servers as `computer` and as `local`; the agent asked to share, group, place a model and give its link | Admitted alike; 401; 404; 303 to `/view/lore/` and the file on the content domain; every server reads; the model's calls succeed, read back, and its link opens | proven; per-route admission, its refusals and a person's own bearer sent directly are `component`, and the agent reached the Hub through the Computer's CLI, not OpenCode's MCP client |
| M13 | An artifact previews, by its read level | `/view/artifact/{id}/{name}`; a grant removed; another person's | Real type and `nosniff`, ranges, seeking; refused at once; no token minted; one audit record a visit | proven |
| M14 | Downloads do not change | `create_download` | A signed GET, an attachment | proven |
| M15 | A share link previews for a browser and ends at once | A browser, `curl`, revoke, back to private, a limit of one, unreleased | A top-level preview; the signed GET; 404 on the next request; one redemption a visit; refused | proven; a link's expiry and a labelled artifact are `component`, and the gateway's log holds a link's path, an open issue |
| M16 | The library App lists and opens | `/apps/artifact/library`, a real click, a media run's output | Lists, filters, opens through `ui/open-link` | proven; the output is synthetic fixture data, which `file-viewer` says it cannot decode |
| M17 | A second person's browser | A second person's browser and the first person's in a second session, with a grant and without, with a page open while access goes | Previews and refusals as in M3, M4 and M13 | proven: previews and refusals matched and each removal stopped an open page on its next request; a token's expiry and renewal are not repeated there |
| M18 | A factory server's changed skill reaches clients | Push a changed skill; `skills/list` as it serves; load it in a running OpenCode | The new size at once; loads, with a new approval | proven with one replica and one OpenCode: the new size listed at once and the skill loaded after the push |
| M19 | The home page follows the catalog | `/` in three browsers, signed out, as each person, a new server registering | One card per App the person sees; a new server's appears by itself; signed out signs in and returns | proven |
| M20 | Every kind of file has a thumbnail, once | `thumb__thumbnail` on the samples, twice each; a 297 MB video | Real pictures, the second from what is kept; DWG none; the video read from its ends | proven; audio and SVG are not drawn |
| M21 | A thumbnail follows the file's access | As a second person: no grant, a grant, the grant removed, with pictures already kept, through each server | Refused, a picture, refused on the next request | proven |
| M22 | A renderer reaches nothing | `confine` in the real sandbox, as a shell, against the unconfined server | No key, network, kept picture, source, environment or memory; GPU available | proven with a shell; no file built to exploit a renderer |
| M23 | The galleries work in browsers | Lore, Artifact, USD: pictures, filters, list view, closer look, arrow keys, Open, in three profiles | As described, and each person sees only their own | proven |
| M24 | An agent uses the Lore server | OpenCode asked what a repository holds | The skill loaded, sizes right, no ask | proven |
| M25 | A repository of hundreds of objects browses by one request a screen | Chrome on a large repository: a folder, scrolling, a search, and another person | 60 cards with their pictures in about 1 s, the next page by scrolling, names found at any depth, 403 for the other person | proven on hundreds of objects, not on ten thousand |
| M26 | Usable scene cards arrive before thumbnails | First visit and ten warm loads, with listing, access check and renderer timings | Cards within two seconds on nine warm loads. Unchanged successful previews incur zero draws. Changed or refused contributors are rechecked. | Passed. Usable cards met the warm-load target. Reopening cached pictures at both sizes avoided a draw. Revoking access to a linked source prevented delivery of either size. |
| M27 | An exact preview is a browser destination | Open an item beyond the first page, navigate to a sibling, copy, reload, sign in, go Back and Forward | The selected path, grid scroll and focus restore. Access is checked on entry. | Passed for signed-in navigation and the Hub sign-in return contract. Search, focus and scroll survived preview navigation. A copied link reopened the pinned file beyond the first page. The external identity-provider interaction was outside the browser check. |
| M28 | Composed assets and layers are discoverable | Three compact packages, an authored cover, a standalone stage and independent roots in one folder | One card per object, searchable layers and related Files at the exact revision | Passed. The browser groups composed assets, retains independent sibling roots, preserves the size of authored covers and opens the selected layer’s folder at the same revision. |
| M29 | Shared thumbnails cover more asset formats | Both sizes for supported model, drawing, image, document, video and audio sources, glTF buffers, OBJ textures, robot portraits and a USDZ artifact | Decoded images show the intended subject. Changed or refused contributors invalidate a cached picture. | Passed for multi-file glTF, textured OBJ, colored PLY, FBX, GLB, STEP, STL, packaged USDZ, image, audio, video, PDF and source-bound robot portraits. Changing or revoking a contributing file invalidated the corresponding cached picture. |
| M30 | A generated object is usable from Lore | One billed Media MCP task, Artifact read, Lore push, pinned readback and gallery browsing | Source hashes agree, the binary model contains geometry and both gallery thumbnails decode. Reuse this output for repeat checks. | Passed. The generated GLB survived the Artifact-to-Lore transfer byte for byte. Its committed file opened in the gallery, and both thumbnail sizes decoded. |
| M31 | A visible row of cached USD pictures fills promptly | Scroll to seven previously rendered scenes and reload. Compare the same browser, assets and viewport before and after. Revoke a reader's access to a contributing repository and repeat. | Record time to the last visible decoded image after scroll and reload, including any already visible on arrival. The warm row is faster, unchanged pictures incur zero draws, and the next retrieval after revocation returns no protected image. | Passed in the signed-in browser. The last of seven cached pictures appeared sooner on reload and on a first scroll into an unseen row. After revocation, the batch, selected preview and new catalog response withheld the corresponding cached image. |

## N. First Bioma inspection mission

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| N1 | Go2 controller on the target GPU | Load and step the pinned flat task using Isaac Lab 3, Newton and MuJoCo Warp. Command stand, forward motion, yaw and stop with the selected controller. | The measured trajectory and stop satisfy declared tolerances. Record solver, device, robot, controller, command timings and units. | proven: stand, forward, turn and stop passed; an immediate stand from the airborne spawn failed |
| N2 | Caller-authorized composition | Mount the shared robot and environment in the project with a native Lore link. Compare the composed scene with the authored team overlay. Repeat with a caller who can read the project and lacks the child grant. | The authorized run records the exact repositories, revisions, mount, files and hashes. The other request is refused before physics starts. | proven: the authorized run recorded its exact inputs, and the caller without the child grant was refused before a Task was created |
| N3 | Inspection mission and evidence | Run A, B and dock through a Veoveo Task. Read the Artifact report as its owner. | Rhai chooses each leg, the worker advances real physics, and Axionomy commits observations in order. Each arrival meets the position, upright, speed and dwell criteria. | proven: all three arrivals met their criteria in order, with the native history retained |
| N4 | Failure and cancellation | Exhaust a leg's physics-step budget. Separately cancel an active Task while Go2 is moving. | The failed leg and cancellation remain inspectable, no later leg runs, and the worker releases the GPU. | proven: a step-budget timeout and a cancellation during B each kept their report and native snapshot, and the worker exited |
| N5 | Replay | Advance a mutable input head after the successful run. Start a second Task from the report's frozen inputs. | The second Task records identical input identities, independently observed arrivals and its own evidence. | proven: the pinned replay passed after the project head advanced |

### Open operator checks for the inspection mission

| # | What a person must be able to do | Evidence required | Status |
|---|---|---|---|
| N6 | From Hub home, open Simulation, identify the Bioma project, robot, scene, Rhai mission and controller, and start the mission. | A signed-in Chrome session discovers the App and launches a real Task with the displayed inputs. A caller missing the library grant receives the existing admission refusal. | partial: Simulation opens from Hub home, a pinned mission was started and cancelled in the browser, and both people discover the projects through the service; discovery in the browser and the missing-grant refusal are open |
| N7 | Monitor a Task started in the App, cancel it while moving, and reopen the retained results of successful, failed and cancelled runs. | The App shows the actual Task status and any retained report. The native Axionomy tree and exchange receipts open at each run's recorded point. The owner can start a fresh run from a retained report's frozen inputs, subject to current grants. | partial: the App shows success, failure and cancellation, opens each run's native exchanges and resubmits a retained run's inputs; a cancellation from the App while moving kept no camera or stop time |
| N8 | Play the GPU recording belonging to the selected hosted run. | The worker renders and encodes on NVIDIA hardware. The same invocation's report identifies the playable Artifact. A run that retained partial footage or none identifies what is available. | proven: the owner played a hosted Task's own recording, and partial recordings played to their endpoints after a cancellation |

### Robot Wars simulations and review

| # | What a person must be able to do | Evidence required | Current status |
|---|---|---|---|
| N9 | Select a shared robot and an arena with a team-owned overlay. | Show the selected URDF, composed stage, pinned native link and each caller’s source access. Both project stages render in the native viewer. | proven: composed arena previews render, and each person sees only the private layers and pictures they may read, through the service and in signed-in browsers |
| N10 | Train a controller through Veoveo and use its checkpoint in another simulation. | A named project training simulation starts as an owned Task with actual native task/model/backend/seed, reports work, cancels, and retains a downloadable checkpoint with an exact identity. | proven: full-width learners ran as owned Tasks, a cancelled one kept its iterations and checkpoint, and an A1 checkpoint passed two independent Open Court evaluations |
| N11 | Open an ordinary locomotion run related to a robot or match. | Signed travel and yaw, stand/stop dwell, outcome, controller and native history are inspectable for the actual selected participant. Failures and cancellations remain readable under normal report grants. | proven: passing and failing Go2, A1, Lite3 and Go2W runs open with their controller and native history for each permitted person; Go2W's paired hold still exceeds its limit |
| N12 | Run a two-player match in both arenas and compare four paired trials. | Two independently controlled articulations share each world. Round, virtual tag and score events bind each physics interval to the correct trial and native history. Four seeds replay as the specified pairs. | proven: hosted batches in both arenas matched camera poses to native observations, and two signed-in browsers played the four recordings in step; a mixed-chassis match is open |
| N13 | Play the selected trial or synchronized batch recordings from its own invocation. | Live NVIDIA-rendered frames, GPU encoding, a readable Artifact, stable tile IDs, and the physics-step to media-time mapping. Early termination, cancellation and partial media are accurately represented. | proven: hosted, cancelled and partial recordings play from their own invocation in signed-in browsers; the cause of occasional first-load media failures is open |
| N14 | Follow a shared simulation into its ontology, source variation and runs. | A second person reads the shared original, owns a source variation, and runs it under their own grants. The reviewer can trace its real source link and compare observed events and both native histories. Unreadable sources, Tasks and evidence stay protected. | proven: a second person ran their own fork, and both people compared it with the original at the first differing outcome, with recordings and native histories, in their browsers |
| N15 | Run another team’s compatible robot and existing controller on the same worker as the Warehouse inspection. | Two caller-owned Tasks report one image digest. A one-joint mismatch stops before physics. A pinned repeat and in-motion cancellation retain their evidence. The shared reviewer opens the correct sources, native event point and original camera time. | partial: both teams' robots completed on one image, the mismatch stopped before the first step, and a pinned repeat and a cancellation kept their evidence; signed-in source navigation, event selection and playback are pending |

### N.1 Bevy and Nexus simulation

| Scenario | Acceptance | Status |
|---|---|---|
| Run Bevy and Nexus in the browser with a GPU-free service. | Launch from a URL and Projects. Measure browser WebGPU physics dispatches and readbacks, run a team vehicle controller, and match live ticks, actions and deliveries to the retained recording and native receipts. Check missing WebGPU and loss of the executing tab. | The signed owner launched a browser run from Projects. The connection carried 471 consecutive steps and 472 measurements including tick zero. The executing view showed the west delivery at tick 414 and east at 471. The completed report reopened from the executor. The background run used the same scenario and delivered in the opposite order. Verify the GPU-free host, device-level dispatch and readback, live actions, loss of the tab and unavailable WebGPU. |
| Choose browser or background execution on the TimelineTree. | Rerun, fork and fork with a move on each supported device. Verify the prefix and parent, refuse incompatible continuation, distinguish busy and unavailable devices, and reopen a background Task after closing the tab. Exercise both locations concurrently and cancel one. | Component tests passed for selecting a location, sending run and fork requests, and preventing an incompatible stepped fork. The signed owner selected browser execution and chose **Run again** on the TimelineTree. The separate report matched the parent’s two delivery ticks. Verify stepped browser forks, actions, background execution after closing the tab, concurrent execution and cancellation. |
| Protect browser execution and its evidence. | Recheck inputs and owner grants, reject a second executor, stale or malformed observations and caller-supplied receipts, and test removed access. Distinguish browser measurements from server measurements in live and retained evidence. | Component checks cover a single executor claim, pose validation, tick ordering and rejection of client-supplied receipts. A background run waiting for capacity kept its queue position, refused a source withdrawn during the wait and released the slot. An attached browser could prepare while the hosted slot was occupied. Signed permission and device checks remain open. |
| Start and qualify the canonical Simulation server. | Start the ordinary executable without an Isaac worker. Check the hosted and contract-client Nexus run schema, the delivery guide and access to historical outputs, then start a new Task on the exact serving native release. | The native registration test and both repository Docker checks passed. The hosted catalog and contract clients expose the same Nexus run request. The hosted catalog serves the delivery guide and caller-scoped package guides. Historical report and source inspection still use existing grants. A fresh native checkout and signed Factory status verified the exact release serving on native main. The signed tools catalog showed the four Nexus fields and a former project and controller request was refused before Task creation. A new signed Task completed in 29 seconds. The owner reopened the retained report in the signed App and saw the original west-rover receipt at tick 309. The final tick was 348. The signed Computer listed and read the delivery guide and fetched its matching manifest through the ordinary endpoint. |
| Inspect and replay a Nexus run from the native Axionomy TimelineTree. | Open the retained report from Recent runs, select an exchange, inspect its receipt and account changes, and open the interactive Bevy viewer in the signed browser with one action at the exact recorded tick. Verify orbit, zoom, play, pause, seek and reopening by link without map data. Check the initial state on a run that misses its destination and recheck access to each private output. | Partial. A signed caller selected both deliveries on a retained two-vehicle run through Hub. Each selection returned the original exchange, the vehicle account change and an Earth link to that recording at the delivery tick. The signed owner also reopened a run with no deliveries. Both the default head and the explicitly selected native point returned the initial state at step zero, and its 3,601-frame recording contained the pose at tick zero. No exchange or receipt was present. A separate signed reader selected a delivery point before and after its recording access was removed. With the recording restored and only the snapshot grant removed, the reader could download the original recording and the Timeline request was refused. All three original Artifact access lists were restored. On the reference default the signed owner reopened a CLI-started run with a 106,496-byte native snapshot and deliveries at ticks 309 and 348. Selecting tick 309 in the native TimelineTree showed one cargo consumed and one delivery credited. The signed owner also selected tick 309 on the browser-started run and inspected the exact warehouse delivery receipt. A fresh signed Recent runs view then opened the longer Live Dispatch report and showed its first delivery at tick 1918 and final delivery at tick 2072. The isolated Earth candidate returned signed replay links. The stock renderer drew staged and reference recording bytes over synthetic terrain. The signed owner opened a Husky delivery at tick 417 from the TimelineTree in Sim's Bevy viewer and in Earth. Sim loaded the published chassis and wheel geometry. In Earth, the owner selected tick zero and jumped to the first delivery at tick 352. Both vehicles appeared on the street over real tiles at both deliveries with normal depth testing. One Back returned to the launcher and reopened Earth. In a separate browser-executed run, the signed owner selected the first delivery at tick 414. One click opened Sim’s Bevy viewer with both rovers and the matching delivery. Orbit, zoom, seeking to zero, play, pause and seeking to the first delivery worked. One Back returned to the same report at its final point. Verify the direct link and pose coordinates, Earth without a launcher, a missed delivery and a revoked reader in the signed browser. |
| Reopen a run and find its active and completed children. | Reopen the parent while two child Tasks are running. Find each child and follow it to the retained report. With two completed children of the same scenario, identify which reran and which forked directly from the parent, then select the fork’s origin on the parent TimelineTree. Reopen as a caller with access only to the parent and check that private child names, points and links stay hidden. | Passed on the reference for the owner workflow and on the isolated installation for parent-only denial. App component tests reopen an active child, return to its parent and start another child while the first continues. A late status reply from the first child leaves the second child selected. On the isolated installation, a signed person listed and reopened both live children through Hub, observed both ticks advancing across two samples, and found both retained children after completion. A separate signed service with read access to only the parent could open that report. Its active and retained child lists were empty, including while the owner’s child was advancing. Direct child output reads and a comparison were refused. The parent’s original grants were restored. The signed owner later listed three completed children with the same scenario name. The parent-filtered list identified a rerun and two forks at ticks 309 and 0. Both points reopened in the parent’s native history. The unfiltered list omitted the family details. On the reference default the signed owner reopened the completed rerun and fork from their parent in the browser, including the fork origin at tick 309. For Live Dispatch, a fresh parent view showed the rerun advancing from tick 691 to 794 and the root fork from 115 to 219 in successive samples. The measured shared interval was at least 0.624 seconds. The owner opened their live links at ticks 872 and 596 respectively and reopened both distinct completed reports. Both ended at tick 2072. |
| Manage reruns, forks and interactive actions from the tree. | Rerun the original pinned inputs. Fork at a selected point and verify the child's starting state against uninterrupted physics. Use **Moves** to inspect an authored choice and **Apply** to act on the child. Verify its Axionomy receipt and any resulting vehicle command's effective tick. Reopen both histories and compare their outcomes. Preserve the parent and qualify refused reads, forks and controls. | Passed for signed owner interaction on the reference default and physical reconstruction, parent preservation and read-only denials on the isolated installation. Sim can rerun the owner's original request after checking its input digests. A native GPU test reconstructed a child through the selected delivery and matched twelve more ticks of uninterrupted physics. A subsequent child reroute changed its second delivery tick. The parent recording and native store remained byte-identical. A second native GPU run applied the warehouse package’s detour at the first child tick. The receipt consumed one route permit, the east rover took the new route, and its measured delivery occurred 101 ticks later than the parent’s. The isolated signed Hub run repeated the same result. All 349 rerun frames matched the original. The fork matched every frame through tick 309 and first diverged at tick 310. Hub returned the same Task on a repeated move command, refused a conflicting reuse and admitted the child recording in Earth at tick 310. The owner also inspected and applied a move to an already-running child. It took effect at tick 4 and its receipt remained readable after completion. A separate signed service with parent-only access was refused rerun, fork and apply. The Bevy renderer showed the parent delivered and the fork still travelling at tick 348. Signed Earth calls opened the parent and fork recordings at the same ticks, 309 and 348. A signed run with two independently published vehicles forked at the rover delivery on tick 299, using the same executable and GPU for the parent and child. All 552 frames matched, including the poses of all nine articulated cart links, and the child recorded its own native cart delivery at tick 551 with the same account effects. On the reference default the signed owner used the browser TimelineTree to rerun the pinned scenario and fork from its first delivery at tick 309 using the authored east detour. The rerun opened at tick zero. The fork's native receipt consumed one route permit at tick 310, where the compared paths first diverged. At tick 348 the east rover was 0.567 metres from the parent's pose. In a separate reference physical fork the signed App observed ticks 64 and 142, then Apply acknowledged the authored east reroute at tick 163. The signed owner recovered the report from the same stopped Task and reopened the exact native point by link. Its detour receipt consumed one route permit. West delivered at tick 1918 in both runs. East delivered at tick 2072 in the parent and tick 2434 in the acted fork. The Task kept its failed status and the report showed completed physics. The owner reopened the parent and fork, which retained the original parent report digest. Stock Earth WebGPU held both authorized reference recordings at tick 2072 over synthetic terrain. The east rover had delivered on the parent route and was in transit on the detour, 0.413 metres from its parent pose. The signed owner opened both captured frames through the ordinary Artifact viewer. |
| Launch from Projects or an empty Recent runs view on the default and reopen the result. | A signed-in person submits a scenario URL through the Simulation App. A marked project's selected revision can supply that URL. A fresh visit to Recent runs opens the report for that Task. The person opens its recording in Earth and sees the delivery at the tick on the report. The same report opens interactive Bevy replay in the signed Sim browser with one action at the delivery tick. | Partial. The signed-in project browser listed the private delivery scenario and inspected its pinned vehicles. The installed Hub CLI started an owner Task on the default service, and the signed owner opened its retained report by link in the Sim App. The App action fix passed both component checks and was published to native main. The signed owner then launched the pinned scenario from Projects with a real browser click, received a retained report and reopened its first native delivery by link. The signed owner selected the exact successful Live Dispatch report from a fresh Recent runs view. On the serving first-run revision, component tests launched by URL with no marked project or retained report and opened the first report through an empty filtered page's cursor. Recent runs distinguishes additional pages, an exhausted collection and a refused read. The signed default App showed 13 readable reports, the URL launcher and the selected native tree. From a signed report the owner opened the same street delivery in both Bevy viewers at the selected tick. A first-use launch and direct Earth entry with one Back to the report remain open. |
| Start a finite delivery run from an external scenario URL and a Hub-served URL. | Both use `sim__run`. Only the Hub origin receives the caller's Hub credential. A refused model stops the run before physics. Record digests for the actual inputs. | Signed Tasks delivered from a private Hub-served scenario using both direct publisher URLs and relative paths through two native Lore links. Each linked file matched the actual publisher bytes. A signed external HTTP scenario ran the same course with two traction settings. An out-of-range value was refused before Task creation. |
| Load separately authored vehicle packages in one world. | A joint-team caller loads both. A caller with one grant can run their own scenario. A refused target stays refused after another caller warmed the cache and after a grant is revoked. Restricted scenario names, live observations and retained results stay within their intended audiences. | Passed with ordinary private publisher URLs. Two independently published models delivered in one hosted world. Removing one source grant refused a new joint run in the same session and the remaining model completed its own delivery. An outsider was refused the Task, live reads, subscription, control and recording. Removing the outsider's parent grant also refused source read, model listing and run admission without revealing private model details. A hosted mixed-interface run used the original ground rover and an independently published cart with nine articulated links. Its owner received one receipt per vehicle. An outsider was refused the Task, observation, control and retained recording. A signed-in staging person then ran two independently owned packages, received deliveries at ticks 299 and 551, and read back the exact recording as its owner after both fixture publishers removed the temporary shares. Earth returned a replay link through its registered tool. Bevy Metal and stock Earth WebGPU on synthetic terrain displayed both recorded delivery ticks from those exact retained bytes. The Bevy capture verified the nine articulated link transforms and original native receipts. A subsequent signed run on the integrated Sim and contract-pinned Earth pair verified both deliveries and matched the retained recording to the serving worker’s final report. |
| Discover a team's model before starting a run. | Rhai and MCP return the same model name, properties, controls, observations, documentation and skill references. An authorized caller reads the authored guide. With a removed source grant the same caller cannot discover or read the private package. See K9. | The real Rhai engine passed descriptor parity checks. A signed caller inspected an ordinary HTTP module through a staged Hub. The same caller inspected both linked private publishers through Rhai and MCP. The current grant controlled each guide, manifest and nested read. The released server refused a new joint Task after one source was revoked and completed the remaining model’s Task. |
| Change a downstream rover's traction and repeat the same route. | The measured Nexus trajectory changes. An arrival posts exactly one Axionomy delivery at the observed tick through retry and restart. A missed destination produces no delivery. | Passed. Signed Tasks verified trajectory changes from both a declared traction setting and a separately rebuilt downstream Rust guest with a changed traction law on the same course. A separate one-tick Task and signed 3,600-tick misses produced no delivery receipts. A fresh process opened the retained native ledger and retried both recorded deliveries. Each returned its original receipt, conflicting ticks and poses were refused, and the ledger head stayed at step two. Two fresh processes reopened the separate staged delivery at tick 214. Retry returned the identical native receipt and point, refused changed ticks and poses, and left the head and facts at step one. |
| Observe the same run from Earth and a local Bevy viewer, then send a reroute from another App. | Entity, frame, route and delivery tick agree with the recording. An authorized reroute reports its effective tick. A denied caller cannot control the run. Reconnecting or seeking a viewer leaves physics advancing. | Retained same-byte replay and isolated signed MCP control passed. The native Bevy viewer displayed both delivery ticks in a retained recording. The native replay systems also rendered the articulated mixed recording to a hardware GPU target at both delivery ticks. All nine cart link transforms matched the recording. A replay camera correction kept the complete recorded vehicles visible above the status panel on a repeat of both delivery frames. At the second delivery the nearest vehicle mesh vertex cleared the panel by 38.9 pixels on a 1140 by 760 Metal render target. During a signed live run it held and sought frames while physics advanced past the observation window. A second live run resumed at its latest tick. Earth's MCP server rerouted a running Sim through Hub and received the original receipt on retry. Removing Earth control preserved observation and refused the Earth reroute. Removing only Sim control refused both direct and Earth-delegated writes while the caller still observed advancing ticks. Two stock desktop processes opened the same Task in sequence. Hub reported advancing ticks during each process and while both were closed. The missed route retained every sample with zero receipts. A separate instrumented Bevy viewer captured its actual primary window. The first window displayed tick 70. After verified advances while closed, the next window displayed 252 and 282 on that same Task. The signed terminal result retained all 3,601 frames. The replay systems also rendered the signed warehouse parent and fork at ticks 309, 310 and 348 on an offscreen Metal target. At tick 348 the original HUD showed the east rover delivered and the fork showed it en route. Their recorded poses were 0.567 metres apart. The owner downloaded the recovered reference fork and verified that the byte count and SHA-256 matched the stopped invocation. The same Bevy replay systems rendered those bytes at the applied move (tick 163) and final delivery (tick 2434) in an app-owned Metal target. Both recorded vehicle poses and delivery labels matched. The Earth replay revision on Git `main` passed click and keyboard component tests and all 145 Docker checks on each of macOS and Linux. The exact Sim contract pin is publicly fetchable. On the isolated deployment, a signed probe observed tick 8, applied an Earth MCP reroute at tick 12 and got the same acknowledgement when it retried the command ID. The stock Earth WebGPU viewer on synthetic geographic tiles and the local Bevy offscreen Metal renderer showed the same retained recording at ticks 12 and 214. It retained the original route acknowledgement and native delivery receipt. On the same synthetic terrain, Earth WebGPU also showed both vehicles and the delivery labels at ticks 299 and 551 from the exact mixed recording qualified in Bevy Metal with nine articulated link transforms. Production HTTPS Earth replay with a map source, signed framed live control, joint live viewing and direct stock Bevy window pixel readback remain open. |
| Start and observe overlapping runs. | Record simultaneous runs, bodies, subscribers, tick throughput and observation latency. Cancel one while a second run advances. | Passed on Metal through signed Hub Tasks with one, two and four simultaneous worlds, two vehicles and two observers per world. All worlds advanced during a common interval. Cancelling one left the others advancing to independently verified retained output. SDK read intervals and per-observer tick rates were measured. |

## O. Nexus/Bevy adapter

Scope: optional `bevy_nexus3d` in the Nexus fork, pinned to **Bevy =0.20.1** with
no older-version compatibility. Native and browser tests use Nexus's WebGpu RBD
backend. The first browser serving target is local; no hosted Veoveo runtime is
implied.

| # | Check | Expect | Status |
|---|---|---|---|
| O1 | Resolve locked dependencies; compile native and WASM adapter/example. | Exact Bevy 0.20.1, shared wgpu version, shader toolchain and artifacts identified. | proven: locked native and WASM checks and release builds, formatting and scoped strict lints pass |
| O2 | Deterministic request/lifecycle tests. | Fixed tick budget, pause/single-step/reset, stale generation rejection, explicit unsupported operations and safe mapping/removal behavior. | proven: adapter tests cover reset publication, the finite-probe deadline, lane ownership and an affected-kernel GPU comparison |
| O3 | Native GPU fixture: ground, 64 boxes, motorized hinge; 600 ticks at 1/60 s. | Actual shared device/queue, motion, contacts, motor response and tick-tagged observations; errors and overflow visible. | proven: both scenarios reach tick 600 with decoded GPU captures, and the hinge makes more than three rotations |
| O4 | Same source fixture in Chrome. | Shader validation and actual GPU physics/rendering work; Play/Pause/Step/Reset use real UI input; selected observations correspond to known ticks. | proven: both scenes reach tick 600 with real controls and scene selection |
| O5 | Rendering/readback and lifecycle probes. | Physics precedes GPU pose conversion and draw; ordinary rendering avoids full-pose readback; supported insertion refreshes bindings and preserves current state; unsupported removal fails explicitly; reset invalidates stale work. | proven: surviving and fresh poses, explicit refusal of unsupported edits and reset recovery, natively and in the browser |
| O6 | Instrumentation and finite reports. | Record source/build identities and bytes, CPU encode/submit, available GPU timestamps, cold compilation, readback bytes/latency and clear unavailable measurements. | proven: identities and native and browser timings recorded, with unusable clocks marked |
| O7 | Final model-driven acceptance after O1–O6. | The explicitly named acceptance model, recorded tool outcomes reviewed; no model substitution. | proven with limitations: the exact model was verified and the tool audit found nothing blocking |

### O.1 Six upstream Nexus examples

Use Bevy `=0.20.1` and the six configurations in the
[adapter design](https://github.com/VeoveoAI/nexus/blob/bevy-0.20.1/crates/bevy_nexus3d/DESIGN.md#next-milestone-for-the-bevy-api).
Record upstream and port revisions, device, renderer, settings, timing boundaries,
readback bytes, reference variation and tolerances. Compare the same simulation
tick. A reduced scene or run length receives its own label.

Counts, spawn and emission ticks, pin identities and joint topology use exact
comparisons. For continuous quantities, select physical units and matched tick
samples ahead of the comparison. Estimate variation from repeated upstream runs
and record each numerical threshold before examining the corresponding port
result. Use early free-flight poses for integration accuracy and settled
distribution bounds for contact-heavy piles.

For each scalar, use the repeated upstream range at the same tick, expanded
on both sides by the following absolute margin. Record the reference range and
resulting interval in the run evidence. Distances use the authored world units
(metres). Runtime and transfer costs are measured quantities.

| Quantity | Margin and scope |
|---|---|
| Unconstrained initial fall and newly emitted particle | 0.001 m per coordinate before first contact. Compare the same authored body or emission slot. |
| Box pile | 0.001 m for early selected free bodies. At contact-heavy checkpoints, 1 m per outer bound (about one box). Both sides must include the same population and ground definition. |
| 3D joint | 0.02 m for prismatic travel and anchor error perpendicular to the allowed axis. For a limited angular coordinate compare the same relative joint frame within 0.02 rad. |
| 2D welded lattice | 0.0001 m for each pinned position and 0.02 m for the separation of a named pair of welded anchors. |
| 2D fluid | 0.2 m for the 99th percentile surge front (one MPM cell), plus any declared histogram quantization on the port. Log the exact maximum separately so isolated droplets remain visible. |
| 3D sand after contact | Check the emitted count and cadence exactly. Compare early matched trajectories as above and report later sampled positions and contact behavior separately. |

| Example | Measurement | Upstream reference | Bevy native | Bevy Chrome |
|---|---|---|---|---|
| 3D Dynamic insertion | Insertion cadence, count and named free-flight trajectories | Two runs through tick 1000 | proven | proven |
| 3D Box pile (4k) | Four early poses and ground-inclusive body-origin bounds | Two default runs, 12 further defaults and controlled solver modes | open: late bounds outside the 1 m margin | open: late bounds outside the 1 m margin |
| 3D Joints (multibody) | Topology, slider, spherical assembly and both relative revolute angles | Two runs per set through tick 300 | proven | proven |
| 2D Dam break | 80,000 water particles, 25 substeps, 99th percentile surge front | Two runs through tick 600 | proven: every front sample within one cell plus bin width | proven: every front sample within one cell plus bin width |
| 3D Sand emitter | Emission cadence, populations, named early trajectories and first skipped emission | Two runs through tick 1391 | proven | proven |
| 2D Joint lattice 64x64 | Two fixed pins, transformed center weld, 4,096 bodies and 8,064 active joints | Two runs through tick 120 | proven | proven |

- [x] Prove deferred entity changes, multiple fixed updates in one render frame, survivor mappings and app-owned fixed rate with deterministic checks.
- [x] Review each consumer's lifecycle, scheduling and rendering against the tagged Bevy 0.20.1 examples and the 0.20 migration guide. Resolve deprecated adapter or example APIs reported by the scoped lint.
- [x] Run clean Git consumer installs, locked native and WASM builds, scoped linting, and both original native and Chrome references to tick 600. Verify actual failure exit for a missing screenshot directory.
- [x] Verify shared-device drawing, bounded CPU observations and visible output on both platforms for all six examples.
- [x] Complete the final read-only review after implementation and platform probes. The measured late pile differences remain open.

- [x] Exercise the common HUD on native Metal, record the Bevy schedule and Nexus solver timings, and validate the six WebAssembly packages.
- [x] Exercise the HUD, single-step, pause and 2D/3D navigation in Chrome with real input.

### O.2 Bridge hardening and two downstream consumers

- [x] Reproduced the corrected 3D GPU mesh ordering, split 2D viewport rendering, elapsed tick time and lifecycle/constraint contracts.
- [x] Requalified the six examples. Correcting first-tick friction closed the controlled pile discrepancy; the late default-mode pile misses remain under the original tolerances, natively and in Chrome.
- [x] Compared direct Nexus, Bevy physics only, standard meshes and full telemetry on native and Chrome. Recorded supported culling, native threading and paused GPU timing limits.
- [x] Qualified planar Dynamic insertion and 3D Compound through the public API on native and Chrome. Independent Git consumers exercised planar slot reuse and three rotated collider children on native GPU.
- [x] Recorded deterministic and platform evidence, then completed the independent final review.

### O.3 Rigid gallery expansion

- [x] Compare the full-size Pyramid and planar Compound in native Bevy and Chrome against two pinned direct runs each.
- [x] Qualify planar collider ownership, contact on rotated child shapes and shared adapter regressions.
- [x] Exercise an undersized and an adequate 3D articulated contact allocation and verify the first failing tick.
- [x] Qualify the ten-entry gallery, publish the code and record the independent evidence review.

### O.4 Full-size joint gallery and Linux Vulkan

- [x] Match both full populations and compare early poses, hinge axes and anchors, and slider travel and error against two direct Nexus runs.
- [x] Verify native Metal, Chrome WebGPU and Linux NVIDIA Vulkan execution with rendered images and named observations.
- [x] Publish the twelve-scene fork and gallery, recheck regressions and record the independent evidence review.

### O.5 Grabbing and terrain geometry

- [x] Verify a real grab, off-center pull, second-body response and release on the running pile. Record timing and observation costs.
- [x] Qualify both complete upstream terrain scenes, physical contact and shared geometry storage across the three backends.
- [x] Verify existing controls and scenes, publish the fourteen-entry gallery and record its independent review.

### O.6 Material point gallery

- [x] Fast-forward the fork's default branch to the pinned Dimforge upstream revision and merge it with the Bevy branch's solver changes.
- [x] Compare all nine planar and eight spatial MPM scenes to the upstream GPU reference at matched fixed ticks. The scorecards preserve ordinary contact deviations and deterministic controls.
- [x] Exercise Metal, NVIDIA Vulkan and Chrome WebGPU, an independent Cargo consumer, shared and standalone packaging, the published gallery and its existing scenes.

### O.7 Visual examples navigator

- [x] Publish all 29 previews and exercise catalog search, scene switching and returning to the selected example in Chrome.
- [x] Set the fork default to `bevy-0.20.1` and publish the qualified shared package through GitHub Pages.
- [x] Link all 29 cards and players to their Rust scene modules at the published commit.

### O.8 Physics grabbing

- [x] Compare an off-center planar pull and a constrained spatial pull with their controls. Check fixed anchors and external-force restoration.
- [x] Measure GPU particle positions before and after releasing the same one-way tool in two and three dimensions on Metal and on Linux NVIDIA Vulkan.
- [x] Exercise real pointer input and fixed-tick release across all 12 rigid and 17 material examples. Verify the public Pages package and live players.

### O.9 Portable rigid-body catalog

- [x] Recheck multibody debug readback after GPU growth and fixed-pair filtering through mesh expansion and incremental body removal.
- [x] Exercise all 27 portable upstream rigid scenes through Bevy 0.20.1. Compare full-size authoring and each new scene's physics against the pinned reference.
- [x] Compare matched idle and sustained held-body timings on Metal, NVIDIA Vulkan and Chrome WebGPU. Record fixed-schedule CPU, solver submission CPU and valid sampled GPU timing separately.
- [x] Verify the 46-entry gallery, real previews, grabs, Rust source links and public Pages deployment.

### O.10 Batched rigid environments

- [x] Run both upstream batched scenes through the public Bevy API and compare first/last environments with independent direct Nexus snapshots.
- [x] Verify overlapped-environment scoped picking, spring application, release and untouched trajectories from an external app.
- [x] Compare full-gallery idle and held throughput, host work and GPU solver samples on Metal, Linux NVIDIA and Chrome.
- [x] Locate the first Keva contact divergence and compare matching physical GPU allocations.
- [x] Release both navigable routes, verify the public screenshots and substantive Rust links, and finish the independent review.

### O.11 Registered stress scenes

- [x] Compare stock and matched direct Nexus with Bevy for the full 4k Wrecking Ball and 24k Ragdolls on Cloth.
- [x] Run all 18 new full-size routes on Metal, Linux NVIDIA and Chrome WebGPU, recording allocation and physical limits for each device.
- [x] Verify actual rigid-body input, preview provenance, navigation and Rust links, and compare deployed assets with the 66-route package.

### O.12 Linux Chrome Boxes playback

- [x] Compare the public and upstream demos with validation enabled and identify the independent effects of dispatch feedback and pacing.
- [x] Verify fixed-capacity dense-contact health and distinguish browser frames, submitted physics ticks and GPU dispatch counts.
- [x] Match every public gallery file to the release manifest and exercise the ordinary 3D, explicit one-tick and 2D Boxes routes in Linux Chrome.

## P. Post-quantum cryptography

Plan section 27. The [cryptography profile](ARCHITECTURE.md#cryptography) on the
reference installation. The section sits before G because G stays last.

| # | Check | How | Expect | Status |
|---|---|---|---|---|
| P1 | Veoveo's TLS offers only the profile | Component test of the SDK's `tls::install()` | TLS 1.3 only; the groups `MLKEM1024`, `X25519MLKEM768` and `secp384r1`, in order; the one suite `TLS_AES_256_GCM_SHA384` | component |
| P2 | Every TLS endpoint Veoveo runs refuses the rest | OpenSSL `s_client` against each endpoint (`-starttls postgres` for PostgreSQL) with `-groups MLKEM1024`, then `-groups X25519:P-256`, then `-tls1_2` | ML-KEM-1024 where both ends are Veoveo's, and the profile's hybrid where the architecture names another end; classical groups and TLS 1.2 refused | deployed: ML-KEM-1024 on the gateway, Lore and PostgreSQL, which refuse classical groups and TLS 1.2; K3s and the public edge refuse TLS 1.2 but accept X25519 or P-256 alone, as plan section 27 records |
| P3 | Internal certificates are on P-384 and expire | Read every certificate in each internal chain | P-384 keys, each with a `Not After` within its rotation period | deployed: P-384 with an expiry on the gateway, Lore, PostgreSQL and storage chains; K3s's leaves are P-256 under P-384 authorities, and its chain still carries the cross-signed earlier intermediate |
| P4 | The public chain passes through no P-256 CA | Read the public origin's chain for each of its names; offer TLS 1.2 | No CA key on P-256, before 15 March 2027; TLS 1.2 refused | deployed |
| P5 | Tokens are ML-DSA-87 | Read the Hub's and the registration JWKS; then a sign-in, a forwarded call, a Lore push and a sandbox start | Only `AKP` keys for `ML-DSA-87`; every flow works; an EdDSA or ES256 token refused | deployed: the Hub's JWKS holds one `AKP` ML-DSA-87 key; sign-in, forwarded calls, Lore pushes and sandbox starts work; EdDSA, ES256 and unsigned tokens get 401 |
| P6 | The largest token fits every hop | Send the largest Hub token through n8n and OpenCode | Accepted under Node's 16 KiB header limit | deployed: a header the size of Hub's largest token, 7,489 bytes, and one of 15,000 bytes, accepted by OpenCode and n8n in a Computer |
| P7 | Audit seals are ML-DSA-87 | Seal a block; `hub audit verify` with the ML-DSA-87 key; change a sealed record's bytes and verify again | The first verifies and the second fails; the S3 and OTLP exports carry the block | deployed: `verify` passes with the ML-DSA-87 key, fails on a changed record and passes once it is restored; the reference installation exports no audit, so the exports are not checked |
| P8 | Outside endpoints below ML-KEM-1024 are visible | A model call from a Computer; query the egress proxy's events | The negotiated group of each outside connection; the list in plan section 27 matches | not met: the proxy records both legs' groups, but on the reference installation no store an operator queries receives them (plan section 27) |
| P9 | A classical-only outside server is still reached | From a Computer, `git ls-remote` and a Cargo Git dependency against GitHub; query the egress proxy's events | Both succeed; the upstream leg records X25519 or P-256, and the sandbox leg a profile group | deployed for reach: `git ls-remote` and a Cargo Git dependency against GitHub succeed from a Computer; the legs' groups are not readable until P8 |

## G. Model-driven acceptance (last)

Only after every deployed check above passes. Use one explicitly named model in the
person's Computer, the one the installation's Computers use, and no other. Record the
scenario input, the tool sequence with timings, output identities and bytes, errors and
their causes, and what was not proved.

| # | Scenario | Expect | Status |
|---|---|---|---|
| G1 | The agent creates a server repository, pushes it, watches it serve, breaks it with a push, diagnoses it from `console__status` and `console__logs` alone, and fixes it with a push | Served again with no human help; every step uses only Hub's tools and plain `lore` | proven: the agent served, broke, diagnosed and fixed a server with only Hub's tools and plain `lore` |
| G2 | Two agents share through a group: the owner's creates a group with the other person, creates and pushes a repository and shares it with the group; the member's finds it, clones it by name and pushes | Both succeed with only Hub's tools and plain `lore`; an independent clone shows both pushes | proven: every tool call of both agents completed and an independent clone showed both pushes |
| G3 | Daily work in a Computer: the agent finds a server's tools and manifests with OpenCode's `grep` and `glob`, adds a crate from crates.io in a unit test, checks and tests it with plain `cargo`, pushes, and confirms it serves | Every step succeeds with no workaround; the change serves | proven: `grep`, `glob` and plain `cargo check` worked with no workaround and the change served |
| G4 | The agent finds a person's picture and event by meaning through the knowledge skill: in Artifact the picture of a red circle (named `IMG_4821.png`), in Time the event about an outdoor meal under the full moon, reads each through its URI and names both | Both found by meaning with `artifact__search_knowledge` and `time__search_knowledge`, read back, named with their URIs | proven: both found by meaning, read back and named with their URIs |
| G5 | The agent lists a repository's USD scenes, reports what the hummingbird holds and how long it runs, renders a moment it picks, finds the picture by what it shows and gives a link | The Task's PNG in Artifact with its source in the metadata, the GPU, found by meaning, and a page that opens without changing who can reach it | proven: the render was found by meaning and its link opened with the artifact still private |
| G6 | The agent shows a variant: Franka with a different gripper, as a picture and a link | One render, its variant in the metadata, the links open | proven: one render with its variant in the metadata, and the picture and viewer opened |
| G7 | The agent gives a link to look around a scene | A `/view/lore/` page that opens the viewer | proven: the link opened the kitchen with its panels |
| G8 | The agent pushes a page with a sibling file to a new repository and gives a link | It runs as itself, styled by its sibling | proven: the page ran in the browser styled by its sibling |
| G9 | The agent uploads a PDF, gives a preview link and a share link, and later stops the link | Preview and share link open; after the revoke, refused at once | proven: both links opened and the share link was refused right after the revoke |
| G10 | Another person's agent asks for a scene it holds no grant on | A recorded refusal, nothing rendered, the refusal reported | proven: the Hub refused with 403, nothing was rendered and the agent quoted the refusal |
| G11 | The inspection project owner's agent runs the pinned inspection mission, reads the retained observations and identifies the exact inputs for a replay | Its recorded tool results identify the Task, actual A/B/dock outcomes, report Artifact and input revisions. A second Task consumes those inputs. | proven: the agent ran one mission, read its private report and returned the viewer and input pins; a readback in the same session corrected its per-leg step labels |
