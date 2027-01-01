# Learnings

What holds and what not to repeat, learned while building the platform. The design itself
is in [ARCHITECTURE.md](ARCHITECTURE.md) and the `DESIGN.md` files it maps; status is in
[PLAN.md](PLAN.md) and [QUALIFICATION_CHECKLIST.md](QUALIFICATION_CHECKLIST.md). Each item
is a lesson, not history: change or remove it when it stops being true.

## Architecture and boundaries

- Check discovery and tool results separately. MCP pagination covers a list method. A tool that returns a changing collection needs its own continuation and must recheck access before returning another page.
- A linked runner knows its record keys. Use those keys with the same link's advertised MCP templates. A local address embedded in an ordinary JSON result can lose the selected link.
- A provider may need its registration to obtain database credentials before opening its listener. Check the first successful read alongside the registration time.
- Exercise a reused client after a missed signal. A complete walk of cached pages can still describe an obsolete selection.

- Verify published scripts from a fresh checkout of the serving revision. A fixture that builds its own inputs can pass while the published script lacks a required file. Compare each input digest in a completed run with the corresponding published bytes.
- Test a reusable publication API with an unrelated domain and frozen shared dependencies. An enum or metadata branch can embed a domain decision without importing a single domain crate.
- A repository can have several authorized runners. Preserve the selected runner through discovery, refresh and local checkout, and handle an ambiguous choice without losing independent results.
- Leave a plausible substitute available while withdrawing the authority a feature needs. A test that removes both cannot tell which one the implementation used.
- Test a Task through the Hub profile that started it. The same person can read a report in another profile while its native Task and event origins remain scoped to the first one. Use the App’s own MCP controls to verify that a run opens in Catalog from Chrome.

- Use what Lore, OpenShell and Kubernetes already do before building: native configuration first, then a supported extension, then a narrow upstreamable patch. No separate console, supervisor, approval queue or credential broker.
- A multi-worker runtime inside one sandbox was built and replaced by one factory sandbox per instance that fetches, builds and `exec`s its server; a short restart per push buys a much simpler model.
- Exercise a Factory branch's startup command from a fresh checkout under its actual filesystem policy. Install the compiler components the checkout requests when building the image, because Rustup cannot add them to a read-only toolchain at startup.
- Names carry no authority: branch, slug and display names are never authorization or ownership keys, and reusing a name must not adopt the previous holder's resources.
- Route selection is not data isolation: branch instances of one server need separate databases, and a shared instance never switches its pool per caller.
- The Hub denies delegated administrative actions by default. A reader that accepts delegation must check its authorized source and the person's current access on every request.
- Append audit records and queue wake-ups in the same transaction as the change. Audit after commit left unaudited changes, and a result committed before its dispatch queued nothing, so the Task waited forever. An error after commit does not prove rollback.
- Every transaction touching an entity takes the same row lock (`SELECT ... FOR UPDATE`), parent before children; otherwise a registration racing a removal left orphaned logins and routes.
- Anything prepared outside a lock is stale once the lock is held: re-read by ID inside it and return without publishing if it moved. A failure row is a diagnostic, never authority for a retry.
- Never automatically retry an ambiguous computation or replay a non-idempotent mutation: find the server-side record of the exact invocation first, since a second launch can bill twice. After a billed step, store whatever came back; a strict parse made paid runs unfinishable.
- Cut time periods to whole microseconds and compare deadlines at that precision: PostgreSQL rounds RFC 3339 text half to even, which collapsed short periods to zero about once in 2,000 requests.
- Test a busy source and a denied read separately. Check the exact error code on the record, receipt and relationships as well as the list’s completeness flag. A generic test for failure misses a reader that reports both conditions as a denial.
- To check a grant change, keep the original references and try them again before rediscovery. Compare a fresh MCP request with any listing the client can still reuse under its advertised cache lifetime.
- Exercise each advertised record and description template in both directions with a real native identifier. A reserved character can survive a typed URI round trip while the template expands to a different address.
- A cache key includes everything that changes the answer: a discovery cache keyed without the policy principal and delegated ceiling showed users each other's tools. Fix the key rather than disable the cache, and re-check the caller on every read, cache hit or not.
- Do not adopt a generic agent or RAG framework when the platform has a stronger store; pre-1.0 crates break monthly, and owning a small piece (a chunker with its evaluation) costs less.

## Identity, access and revocation

- Revocation is bounded, not instant: issued tokens work until expiry, in-flight streams continue, and scoped Lore tokens are cached for minutes. State the measured bound, use a native sandbox stop for an immediate cut-off, and test against an already open page.
- Role and group changes in the identity provider reach a Hub session only at its next sign-in, up to about a week. Logout or revoking the session family ends access at once.
- A Computer's Lore access does not depend on its owner's session: revoking a person must also clear the Computer's Lore client and stop it.
- Refuse a running Task's token exchange once the caller's groups or roles have shrunk, and give a token bound to no session family no provider groups. A cancel-requested Task has no delegation, so evidence published on cancel rides the owner's request.
- Keep one group system: grants written against provider groups that the provider never sent reached no one. Grants naming a deleted group's ID stay listed and inert; revoke them by hand.
- A role holds a permission only if it allows every declared risk, and an override can add a risk but never remove one. A tool a role cannot hold is absent from `tools/list`; skills must say why.
- A second sign-in joins the existing credential family instead of handing off custody; a new authorization epoch invalidated the placeholders of every running process.
- A client keeps its refresh token until the Hub explicitly refuses it. Dropping it on DNS errors or a restarting Hub's 404 ended valid sign-ins; retry within the delivery window.
- Lore answers `PermissionDenied` to any token it cannot verify, as while it cannot reach the Hub's keys after a restart, so a follower that stops on Lore's refusal stays stopped after an outage. Retry it with a growing wait; only the Hub declining to issue the token is final.
- Identify by trusted issuer plus subject, never by subject, email or a browser-profile label alone.
- Exercise federated session checks with different identity-provider and Hub issuers. Use the existing session validator to bind the original sign-in to the Hub-issued token, since each issuer identifies a different step.
- Keep secrets out of request paths: the gateway logs paths, and a span recording whole URIs leaked share-link secrets into the Hub log.
- Select the fields needed for a container diagnostic before collecting its output. Full container inspection includes environment values and command arguments, both of which can contain credentials.
- Search source files separately from runtime state. Registration documents contain bearer credentials. For runtime diagnostics, parse the needed fields before sending any output to the terminal or tools.
- Launch local qualification processes with an explicit environment allowlist. Report typed status fields. Pattern-based redaction of raw child output can miss unrelated provider keys inherited from the workstation.
- Never issue Lore's `is_service_account` claim to factories or automated clients; it bypasses branch protection.

## Lore

- Prove the link layout with the pinned native client before using it in a runner fixture. Several mounts of a repository can expose disjoint folders, but all share one branch and revision within a parent revision.
- Test content selection with three different revisions for the repository default, the selected branch tip and the running Factory instance. A tag edit or an unserved push must leave the active content unchanged.
- A Lore status scan can persist unstaged edits under `revisionStaged`. Check each file’s dirty, staged, merge and conflict flags against the expected paths and bytes before deciding whether a change is staged.
- A clone can match every file and still lack metadata for the next edit. Verify staging and committing from a populated clone with the server offline.
- On macOS, Keychain approval for an ad hoc executable can depend on its code hash. Test unattended sign-in with a fresh build and verify that the client disables credential prompts.
- A Hub repository listing proves catalog access. Qualify a standalone client's native transport by pushing through the public Hub and comparing revisions and file bytes in a fresh clone and after sync.
- Lore's interactive login can start device approval when session reuse fails. An unattended client must check the existing sign-in separately and leave approval to a person.
- Native repository creation and deletion need Lore's catalog callbacks to Hub. Without the creation callback a repository can lack its owner assignment and nobody can clone it.
- Custom Lore authorization was withdrawn for Hub-issued tokens in Lore's unchanged grant format. Do not extend Lore's protocol for convenience unless the change lands upstream.
- With `implicit_actions` unset, an empty action set is a read grant; writes need `write`, protected pushes `push-protected`, and deletes and branch protection `owner`. An empty set must never mean write.
- One repository per Lore token: per-repository scopes in one token hit the 16 KiB HTTP/2 header limit at about 85 assignments.
- A missing repository grant can appear as a missing repository. When testing a reader's push, require the verified grant, explicit native authorization refusal and independent remote readback because an internal error on an existing branch remains inconclusive even with an unchanged head.
- A parent grant gives nothing on linked repositories, and a clone missing a link grant leaves a partial tree that reports "in sync" and does not heal. A default link tracks its branch; pin fixed dependencies with `--pin --disable-branching`.
- `lore stage` needs `--scan`, and an identical tree is refused, so an unchanged push cannot force a sandbox to take a new policy. `lore sync --reset` deletes untracked files `.loreignore` does not list.
- Hub's connections to Lore need HTTP/2 keepalive: Cilium forgets a connection idle for 8,000 s, and watch events are then dropped silently.
- Notifications are hints: subscriptions check access only at start, so re-check every branch on each resubscription. After a cutover nothing is watched, and a watcher who loses the grant stops the instance starting; hand watches to the repository's owner.
- A branch listing immediately after an acknowledged push can still show the previous tip. Recheck the remote branch, then verify each path’s size, mode and SHA-256 on a fresh clone of the acknowledged revision before considering another write.
- After each upstream merge rerun Lore's authentication tests; a fork change silently broke stock token selection.
- For a Hub/Lore integration fixture, start from the installation's maintained Lore image and native catalog settings. The standalone storage example can predate the Hub signer's algorithm and the catalog callbacks that assign repository ownership.

## OpenShell, sandboxes and the factory

- A native restart can preserve a sandbox ID and an applied revision while a new process is still compiling. Compare process start with authenticated registration and check an actual request through the service route.
- Shared storage contention can interrupt supervisor sessions while pods still report running. Track gateway ownership, database latency and route responses during builds, including packaging steps that rewrite file permissions.

- Test mounted commands by name in a real login shell as well as a child process. The shell can replace the image PATH.
- Sandboxes reserve nothing: a portable size became request as well as limit, and idle sandboxes left later ones Pending. Set requests to zero in the driver, and report the unmet conditions of a sandbox OpenShell cannot place, since it removes it silently.
- `openshell sandbox exec` needs a Ready sandbox, ignores `ENV PATH` and waits for background children; builds and the server belong in the main program. `Ready` means the supervisor, not the application.
- A plain `openshell sandbox delete` of a Computer deletes its home with every clone and session; remove Computers only through the Hub.
- A push that keeps a sandbox's spec restarts it with its disk; a policy, provider or resource change recreates it empty. Keep keys and state with the data they protect.
- A sandbox takes a new base policy only when recreated, so sudden 403s may mean it predates the policy. A refused sandbox update leaves it stopped, so check a Hub policy change allows the update path first.
- Put only a sandbox's own inputs in its spec: adding the parent's link set made every parent push recreate every runner. A change of the repository or branch a sandbox reads must replace it.
- Policy admits each Hub route by method and path, so a new route needs its rule in the same change; `allow_all_known_mcp_methods` misses extension methods such as `tasks/get`. L7 rules apply only under their endpoint's paths.
- Egress is by name: the validator refuses `*`, `**` and wildcards of two labels or fewer, so the open rule is `**.*.*` plus each two-label host. Do not patch the validator.
- A connect "permission denied" to an address in the RFC 2544 benchmarking range is the policy refusing an unlisted name, not DNS or the remote.
- The proxy refuses a credential placeholder sent anywhere it is not bound. An agent that prints its environment poisons the chat; the model endpoint must allow uninspected credentials so quoted placeholders stay inert.
- OpenShell refuses `%2F` in paths unless the endpoint sets `allow_encoded_slash`, ending the connection with EOF.
- Every HTTP/2 hop has a stream cap and waits past it silently: idle pooled forwards filled every slot and dropped connections unlogged. Give each traffic kind its own budget, keep no idle forward and log refusals.
- Policy and attachment changes close every tunnel, so long-lived streams re-listen after any close they did not start. A failed fetch of provider settings says nothing about installed credentials: keep them and retry.
- OpenShell's browser-facing service URLs bypass control-plane OIDC; carry private traffic over authenticated `ForwardTcp`. Workspace membership, not sandbox naming, is the boundary.
- OpenShell's MCP policy sees method and tool name, not arguments, responses or WebSocket bodies. Never auto-apply agent-edited policy.
- A shared BuildKit needs cache mounts isolated per branch, the official frontend pinned by digest and network policy on builds; `buildctl` fetches registry tokens itself.
- A compile error leaves a factory instance restarting and the previous revision does not keep serving. Judge an instance by revisions, phase and failed flag; `ready` can be false while it serves.
- Bound every Lore step of a factory start so it exits and OpenShell retries; an unbounded sync hung forever when Lore came up after the sandboxes. Start only the revision the Hub applied, never `@LATEST`.
- A Computer needs a real toolchain (clang, cmake, pkg-config, Clippy, rustfmt, ripgrep and a writable `CARGO_HOME`); without ripgrep, OpenCode's file search tried to download it and failed.
- A GPU needs the NVIDIA variables set in the image, not only a runtime class, and Vulkan needs libglvnd and EGL libraries. A shared card gives no memory isolation.
- Cargo can start one job per host core inside a sandbox. Check the killed process and cgroup anonymous memory before choosing a job limit. A single Rust-GPU shader compiler can exhaust the sandbox even with one Cargo job.
- A workload gets no process-group signals and only the network its policy names: signal and reap the owned child, and bundle assets in the image. Confined helpers run as another user that must own their scratch.
- Adopt an OpenShell revision only after its suite passes on macOS and a Linux GPU host; 0.1.11 needs `enable_gateway_service_routing: true`.

## Hub and MCP

- Check an individual runner against its own link and program revision. A branch can report a failed link while its sibling starts and serves successfully.
- Check a known conflict and an unknown provider separately. A conflict has an address that can fall outside a request's scope. An unreadable listing cannot establish what it might have contributed.
- Exercise both arrival orders of Factory's applied revision and a server's registration or resume. A deployment can survive a restart, so matching the deployment alone can attach an old revision to a new process.
- A supervisor can restart a process between observations. Check whether it retains an exit result during startup. A restart count alone cannot identify which registration ended.
- Compare an open listener, a reused client without a listener and a fresh request after changing the schema under an unchanged tool name. A correct notification and a successful invocation can coexist with an outdated tool list.
- Exercise a grant change twice on the same open MCP connection. A client can reuse a resource page until its TTL expires, even when the server would immediately reject a fresh request. Recheck serving provenance on each list and cache upstream declarations separately. Exercise restoration and a linked revision change through that same connection.

- Check each ranked knowledge hit against the resource link at the same position, including its URI, title and media type. A reader that expects a single text block can pass an empty search and reject every useful result.
- Check a citation’s file receipt separately from its graph target. A local citation can identify the bytes in a source file while the graph points to the concept that file defines.
- Several replies can each arrive before their deadline and together exhaust a request. Group repeated references and limit concurrent checks under one deadline per provider so independent results remain usable and there is still time to recheck access.
- A working bookmark proves an exact read. To test discovery, start at Home without history and compare the same readable project before publication, while published and after withdrawal.
- Time the host page, App document, directory, selection and first usable definition separately. Compare slow intervals with database commit waits before changing read deadlines. A failed review needs a direct retry of its immutable selection.
- Exercise embedded Apps in a scripts-only frame. A standalone page can submit a form that the sandbox blocks. Test a button, Enter in a search field and the first click after focus leaves the frame. Refreshing on focus can replace the pressed button before its click arrives.
- To test incremental discovery, hold one provider open until another provider's full descriptor is readable. Withdraw the held registration, then release its reply and check the same stream after a replacement arrives.
- Keep deeply nested in-process MCP futures off the request stack. Exercise ordinary calls, streaming, subscription closure and reconnection together on the deployment runtime's default stack sizes.
- Log the full error source chain; logging only the outer error hid dropped forwards for days. Never name a structured log field `message`.
- Instructions a client reads once per connection hold only stable facts; clients see new instructions and skills only after reconnecting.
- Agents do what the skills allow: without the Hub origin and view URLs they made anonymous share links. Put needed facts in skills, name no installation, and approve platform skills instead of prompting.
- Check a new slug against the database: `lore` collided with Lore's own role and schema, and a repository that kept its template's slug broke the server for everyone.
- Open a discovery watch on its own task; inline it overflowed the 2 MiB worker stack in Linux debug builds while macOS passed.
- A child Task started by another server's call holds no delegation; the Hub must keep the caller for it, or billed work succeeds and storing its output fails.
- A forwarded token lives about 60 seconds, so admission reads only what it must, bounded and grouped; full asset composition belongs to execution.
- Server-to-Hub calls by public name cost about half a second each: design pages around few batched, cached calls, and fill thumbnails per visible item.
- When an upstream subscription ends cleanly, end the downstream one normally; MCP over HTTP has no replay, so recovery re-reads state.
- MCP clients negotiate the version instead of pinning the newest, falling back only on legacy signals, never on 401, 403 or 5xx. rmcp's default lists answer -32601 unless the capability is advertised.
- Refusals can arrive as JSON-RPC errors rather than tool-error results; check both.
- The Hub home lists only servers that answer discovery, so a server hung at start vanishes silently.
- A release that removes routes leaves factory servers calling them until republished; republish right after applying the Hub.
- PostgreSQL 19 refuses to rewrite a table whose row type a SQL-standard-body function uses: create such columns in the first migration.

## Installation and operations

- After a storage move, compare Kubernetes readiness with OpenShell's sandbox phase and an authenticated request. An application process can outlive its supervisor and lose its route through the gateway.
- Measure disk latency during builds that share a volume with PostgreSQL. Slow commits can stall supervisor renewals and token exchanges even with plenty of free space.
- OpenShell answers health checks before authenticating the caller. Verify operator access with an authenticated read before reporting the gateway as usable.
- Starting a local container engine for a build can bring up old installations. Prefer a running build host and check which services started if the engine had to be started.
- Never publish or restart a running service while someone is using it for a demo or test: publishing a factory server restarts it, and it rebuilds before it serves again. Do not change shared services while another team qualifies on them.
- Before publishing a server's `main`, check that the installation already runs what `main` depends on: a change waiting for a rollout can stop the server from starting.
- After an outage, confirm that a factory push was applied: a watch the Hub resumed delivered nothing until it was watched again.
- Hub state lives in its database: deploys publish to the live control plane and never reset and reseed it from a saved document, which dropped a repository's owner. Editing a mounted file publishes nothing.
- Plan, apply, then plan again until every step matches, holding a lock across them; another agent moved the shared mirror in between. A matching plan proves declared state, not behaviour.
- Apply the Hub first when the control plane or a profile uses something the running Hub does not know; the old Hub refuses it.
- Verify deployed state by reading each field from its owner, and confirm the production binary contains the change. Pin images by manifest digest.
- Start a shared release by comparing the published installation with the running image digests and an unchanged installer plan. A clean operator checkout can still point to an older release and undo someone else’s changes.
- `git archive` stamps commit times, so Cargo reused another tree's binary from a shared target: `touch` extracted files, build variants in their own targets and check a marker.
- Check the node and image filesystems against Kubernetes eviction thresholds before and during builds on a shared node. Reserve room for the workloads to keep running, reclaim unused build cache when needed and verify the space actually recovered.
- `pg_upgrade --link` must set the data directory to 0700 itself, and package archives drop old patch versions, so exact package pins break.
- Fix advisories by bumping through the layers (core, SDK, consumers), not exceptions; accept an unmaintained crate with no fix per repository with a reason. Manifests state minimum versions; only lockfiles pin.
- Track upstream by replaying carried changes one commit each and dropping what upstream covers; pass merge options on the command, not through global Git configuration.
- Never deploy an unreviewed Lore or OpenShell branch as the trusted control plane of its own test, and never weaken a probe to accept a patch.
- Keep one branch per repository; archive unique commits as verified bundles first, and if any inventory command writes to stderr, delete nothing.
- The identity provider must not run inside the OpenShell gateway that depends on it; that is a cold-start loop.
- Do not let an operator reconcile roles the Hub creates: CloudNativePG's declared roles revoked the Hub's memberships, so the database runs as a plain StatefulSet. A `CONNECT` grant also blocks `DROP ROLE` until revoked.
- Stop is not for casual probes: a stopped Computer starts only from its owner's browser. Restart a Computer to take a new version, and read its policy file before probing.
- Cloudflare: Browser Integrity Check blocks non-browser clients, wildcard routes need the API, HTML gets a beacon unless answered `no-transform`, and content zones need cache bypass.
- New Hub keys and the identity seed's `accessTokenKeyId` change in one commit: apply published a seed that still named the old key over Hub's correct one, and every admin route refused until the active revision was restored in the database.
- `identity hub` writes Hub's seed without the people's grants, and a Hub whose database was reset starts from that seed, so nobody holds a role: carry the grants into the new seed, or restore them through the control-plane route, before people sign in. `plan` does not compare grants, so it still shows every step matching.
- Remove a worktree or build checkout when its build or experiment ends; its evidence goes to scratch, not into a checkout. Left behind, they pile up and hold changes nobody can tell apart from real work.

## Browsers, Apps and content

- Keep a complete App list open through withdrawal and recovery. Retrying only incomplete responses leaves a previously complete view stale indefinitely.
- Follow a published entry through its final action. A browser path check can reintroduce a directory convention even when the publisher and the server accept arbitrary declared roots.

- Check the bridge methods in the compiled App document against the version the server pins. In the signed browser, wait for the first data read and a rendered result before treating an App as ready.
- Check the Hub bookmark and the destination origin separately. Exercise each native screen’s data requests, since a successful document load can hide a failed query.
- Wire MCP App actions to buttons and Enter through the Hub App bridge because the standard sandboxed iframe blocks native form submission.
- Exercise links to active Tasks from a fresh App page. The Hub bridge forwards Task methods for Tasks created by that page. Reopening a run by ID requires a caller-authorized read from its owning server.
- Measure gallery reloads and first-time scrolls to the last visible decoded thumbnail. A clickable card or a scroll back to images already in the document measures a different part of the experience.
- A composed asset can draw on files in several repositories. Recheck access to each contributing file before serving a cached thumbnail, even when the root file is still readable.
- Do not add a framework to the shared App UI: an App is one sandboxed document with nothing else to load, so React or Next.js add a build step and generated files for no gain. Use plain CSS and JavaScript.
- Resolve the registered origin before opening a full application from a sandboxed App frame, which has an opaque origin and lacks a session and storage. One click can hide a launcher loop, so inspect top-level document requests and verify that one Back restores the original selection.
- Enable durable Chrome network messages with bounded response buffers on the test target when a check needs response bodies after cross-document navigation.
- Chrome can put a sandboxed App in a separate iframe target. Attach to the child target and inspect its document before interpreting an empty outer sandbox as a failed load.
- Never serve repository or object-store content inline on an origin holding a session: HTML with only `nosniff` ran script and read the session. Use `Content-Security-Policy: sandbox` on a separate registrable domain.
- `SameSite=Lax` cookies ride same-site requests, so a hostile file on a sibling origin can POST to authenticated routes; check `Origin` on every unsafe method.
- WebAssembly needs `'wasm-unsafe-eval'`. A frame with `allow-scripts allow-same-origin` and `allow="webgpu"` on a dedicated origin gets WASM, WebGPU and storage.
- Serve scripts and WASM at content-digest paths, immutable, with the page `no-store`; an edge cache overrode `no-cache` and paired new WASM with old glue.
- Read the media element (`currentTime`, `readyState`, `requestVideoFrameCallback`) for playback truth; accessibility scrubbers lag.
- Drive pages with real mouse events on the element under the pointer: new tabs open only on a physical click, and a docked DevTools shifts the viewport.
- Chrome asks consent for every DevTools connection: drive it through one approved relay in a new window of the owner's signed-in profile. Background tabs screenshot blank and unfocused windows draw slower, so each measurement takes a fresh foreground window.
- Chrome's WebGPU hides the adapter name, so hardware claims come from native runs. On Linux with NVIDIA, the Vulkan flag is all WebGPU needs.

## Earth and the globe

- Verify the map and the recorded vehicles in the same frame after tile refinement. A valid simulation tick can coexist with missing terrain or vehicles hidden inside mapped buildings.
- The 3D tiles session ends after hours, and the tile crate treated failed tiles as settled. Renew the session once on a 400, shared by concurrent failures, and read `has_failed` to tell a failed tileset from an opening one.
- The tile crate paints an ancestor until the whole cut below can paint; a screen-space error of about 16 CSS pixels cut time to detail from about 47 s to 12 s. Load gaps first.
- Order camera and floating-origin moves before tile selection, and carry the camera's rotation into the new east-north-up frame on every zoom, or the view jumps and loses north.
- Never subtract Earth-sized numbers in f32.
- Bound ground-shape tessellation per shape: a fixed 10 km edge turned a country into millions of columns, and the failed allocation surfaced only as wasm `unreachable`.
- Pose feeds arrive in bursts: keep a refilling rate allowance instead of spacing by arrival, show each entity slightly behind its newest pose, and have camera mounts read the same frame's pose.
- Check a model's orientation by measuring its mesh, not from a render; a model prepared from a screenshot faced backwards.
- Factory server scenes live in memory, and every publish restarts the server: re-apply saved scenes.
- Count a tile cache's window in time, not frames: a frame count lasts a few seconds on a fast display. The browser cache spares the network, not the decode and the upload.

## Simulation and robotics

- Keep the Hub Task handle separate from the native run identifier. Follow the handle to its result and obtain the run from the owner’s observation or retained report before checking event origins.
- The same exchange can occur in distinct runs at different times. Count accepted events by their native origins and use the exchange receipt to check what changed hands.
- An Axionomy exchange uses account and asset paths. A timeline view prefixes those paths with the ontology and category, so compare each field using its own declared identity.
- Identical model bytes can come from different revisions with different grants. Bind each participant to its own source when admitting it, including an explicit gap if no native source is available.
- A Timeline can carry event cues beyond the selected point. Count only receipts on that point's native ancestry and use the verified fork boundary to identify which run first committed each event.
- A grant can change while a Task waits for a GPU. Keep its queue position across ownership checks and verify the pinned inputs as the current caller once the slot is available.
- Build simulation on the existing owners (Lore, the factory, Tasks, Artifact); do not add a second job platform, registry or agent runtime.
- Physics owns measured poses and contacts. Bind rule proposals and economic effects to the ordered measurements that authorize them. Switching physics engines requires an explicit choice.
- A run identity freezes resolved revisions, digests, configuration and seeds; a branch or `@LATEST` is not reproducible, and pins give traceability, not bitwise GPU determinism.
- Record a lost physical run as interrupted. Verify the physical boundary before a new Task can continue it.
- Check the quaternion component order at every boundary.
- A trained checkpoint is not a qualified controller: gate it on measured stand, forward, turn and stop with a stand-acquisition window. Changes confounded with seed are experiments, not causes.
- Evaluate a policy with the conventions it was trained with (joint order, scales, stiffness), read from the learner's saved parameters and checked before physics starts.
- Size collision buffers for the admitted world and check collider placement against the authored geometry.
- Tie playback to measured ticks and identify the last recorded sample independently of the mission outcome.
- Compare repeat runs through native readback using tolerances for the measured state.
- Qualify cancellation by verifying that physics stops and its GPU and other resources are released. An operator restart exercises recovery.

## Bevy, Nexus and WebGPU

- A browser probe can claim a canvas by asking it for a rendering context before the engine starts. Observe the loaded WebAssembly, engine telemetry, controls and rendered frames without calling `getContext`.
- Bevy's `Time<Real>` is the instant the previous frame finished drawing, so after a hidden tab the first frame back reads a stale time. Timing that maps a stream's times onto the page must read the present.
- A hidden tab gets no animation frames while its WebSocket keeps receiving: keep only the newest state per entity and resume on visibility, so no backlog piles up for a stopped loop.
- Cap each web frame at one fixed timestep of virtual time so a long frame slows the simulation instead of spiralling, and seal fixed-step packets with the duration actually consumed.
- Browsers' default WebGPU limits are far below the adapter's; request the needed limits when Bevy creates the device.
- Browsers reject shaders that run natively (bindless arrays, barriers in nonuniform control flow, subgroups): sweep every module in a real browser. WGSL reserved words fail only at run time.
- Register WESL libraries imported by name with `load_shader_library!`, and make build scripts watch shared shader directories; a stale SPIR-V silently ran in a GPU test.
- In Chrome each indirect dispatch adds a validation dispatch: use direct dispatches sized from an asynchronous count hint and one command encoder per tick.
- Browser GPU timestamps are quantized; a small GPU time beside a long frame points at submission. Measure steady state apart from startup, and compare frame times only at the same canvas size, focus and scene phase; a 60 Hz display caps native runs.
- Bevy's per-frame asset upload cap starved materials into a blank first frame; its WASM asset reader needs `#`, `?` and `%` encoded; an egui slider ignores a press and release within one frame.
- Apply Nexus solver settings before it allocates device buffers; a later change gave a different layout and different impulses from identical inputs.
- Nexus contact coloring can fail silently while convergence passes: audit the unsolved bucket, and keep GPU counters that retain the first failing tick, since sampled checks miss transient overflows.
- Late dense-contact trajectories vary with parallel ordering: compare exactly only in deterministic mode with upstream's first-tick sequence, and never widen a predeclared tolerance after a miss.
- Nexus joint import drops Rapier's contacts-disabled flag; validate motors by sustained signed motion, and refuse unsupported joint settings rather than change physics silently.

## n8n and OpenCode

- Test the first tool list on a replacement connection before sending any change notification. An empty list must prevent dispatch even when the endpoint would still accept the old call.
- Test a refused credential with the same authentication mode the Computer uses. A client can classify a header-based refusal differently from an OAuth refusal, leaving tools and verified skill content visible after contact with the server.
- Supply the client’s registered MCP server name alongside each selected resource URI. A correct URI with a guessed server name can be rejected locally before its owner sees the request.
- Check the permissions OpenCode actually loads, including restrictions added by plugins. A tool can remain visible even when every target is denied, so verify discovery and authorization separately.
- A Lore link names a route, and its target repository controls who can use it. Keep the reference installation’s choices of names and groupings out of shared interfaces and diagrams.
- A provider refresh supplies missing credential references to new processes, so a later shell can connect while a running client still lacks its reference. Require the reference at startup and verify automatic connection from a fresh supervised main process.
- Qualify Hub MCP through the supervised OpenCode service that the Computer starts. Allow initial discovery to finish, inspect the connection state in the session’s working directory and verify a native Hub tool result from that same service.
- Stock n8n runs `CREATE SCHEMA IF NOT EXISTS` and creates tables as the login; set the schema-owning role through `PGOPTIONS`.
- `N8N_PATH` moves only editor pages, so the editor needs its own origin; `/healthz` answers before readiness, so wait on `/healthz/readiness`.
- n8n credential overwrites fill only empty fields, so import credentials with placeholders; its OAuth2 refreshes only on a 401, which policy refuses.
- Saved Instance AI settings override environment-managed ones; never save or apply environment-managed settings from a saved row.
- The n8n image must give its nodes' directory to the runtime user; SQLite needs a private temp directory; expressions refuse a property named `arguments`.
- An n8n loopback listener answers any process in the sandbox, so each call carries a running run's token. Command, SSH, Git, file and MCP nodes stay excluded: they can read the runner's secrets.
- OpenCode silently ignores unknown config keys, so a renamed key stops applying unnoticed. Disable its free-model and local-model providers in Computers.
- Use `search({query: "…"})` in OpenCode Code Mode examples because the discovery tool requires an input object.
- To act without a model call, use OpenCode's shell endpoint; a refused shell line typed in the browser goes to the model as a prompt.
- Judge an OpenCode run by its exported tool events, not its prose; keep the harness answering approval asks, and read the session after a script times out.
- Verify the executing model on every assistant message in the OpenCode export. Session controls such as idle carry no model, so inspect the original export and tool receipts before deciding whether an inference ran under the wrong model.

## Formal verification

- Charon and Aeneas proofs cover extracted decisions under named models, never async execution, SQL, signing or transport; report those as boundaries and never call the stack verified.
- Formal proof is a manual supplement, not a gate: choose one stable, high-impact contract with a boundary, a failure scenario and completion criteria, and retire proofs whose design changed.
- Check that the whole dependency graph translates before investing, and stop at an unsupported construct instead of building scaffolding.
- The pinned translators reject dynamic traits, function pointers, nested borrows, iterator chains, early loop exits and string patterns, and model `fmt::Arguments` as Unit. Rewrite as plain `match` and `for`, backed by review and native tests.
- Pass clocks and ID generators into decision logic as functions; extraction can then model fresh values and tests can control them.
- A proof needs a control: a deliberate fault that compiles and extracts must fail the unchanged theorem and an independent native assertion, then restore byte for byte. Give each mutant its own target directory.
- Trust the compiler's exit status, not a printed "no axioms" line, and give `sorryAx` no credit. A proof is bound to a revision: compare the covered source regions' hashes before reusing it.
- Do not report a completion percentage for open-ended verification; counts of theorems overstate coverage.

## Testing and qualification

- A CLI command can exit with an error and still return `taskIds` without the tool result’s `isError` field. Capture the authorized Task handle from either response before redacting the trace so the caller can check the outcome without repeating the work.
- Check the number of tests that actually ran and the expected outputs from each stage. A successful wrapper can conceal a failed subprocess or a filter that selected no tests.
- Compile the standalone CLI with its shipping features as well as running the tests. Cargo can enable server features through test dependencies and hide a missing client export.
- A bounded Factory wait can fail after Lore acknowledges a push. Preserve the exact receipt, verify the remote head and serving revision independently, and never repeat the push merely to resume waiting.
- A ready Factory sandbox can still be compiling its server. Match the serving revision to the push receipt and exercise the advertised MCP operation before reporting it deployed.
- Keep component tests, hosted runs, deployed probes, browser checks and model-driven acceptance separate, and state what each did not exercise. Synthetic fixture data proves the path, never real inference, valid media or the real service. Never loosen a threshold to pass.
- Test under the confinement that hosts the code; a component that passed in a network-disabled container failed hosted. A hosted path is qualified only once it ran hosted.
- Component tests use the real middleware, transport and store: omitted middleware hid a correlation requirement, and an in-memory store let one repository's token read another's.
- Prove a refusal with a person who lacks the permission, and test each route with every bearer type: each profile, exchanged, foreign audience, forged and none.
- Run each repository's Docker `check`, with all features, all targets and Clippy, on macOS and Linux from an immutable source archive; Linux-only failures (threads, stack depth, ports) were real every time.
- Send `git archive` output to Linux unchanged or repack on macOS with `COPYFILE_DISABLE=1`, then verify the extracted tree has no AppleDouble `._*` files that can break SQLx migration parsing.
- Give each repository's Docker `check` its own cargo cache-mount ID: the template and an installation built the same crate under one ID, and the installation's tests ran a binary compiled from the template's files.
- Publish only when every machine reports a zero exit. Read `$?` before any other substitution, return the exit code from `main`, and check each step's output, since tools exit zero on error.
- A sample of 50 cannot show the absence of a 1-in-2,000 failure; reproduce at the failing input in a unit test.
- Force race orders with row locks, fixture-only gates and `pg_stat_activity` waits, never sleeps or production failpoints, and compare complete state. Rare races show under CPU load.
- Fixtures hand their open listener to the server (`LISTEN_FDS`) rather than reserve a port, use distinct role names in a shared cluster, and never block a tokio worker on `std::sync::Barrier`.
- Test with the features dependencies turn on: `serde_json`'s `arbitrary_precision` breaks internally tagged enums, and a TLS client without a crypto provider fails under per-process runners.
- Most verifier failures were verifier mistakes: prove a parser on a known-good run, read raw output first, follow cursors to the end, and rerun the whole suite after fixing a probe.
- A "no failures" run can be vacuous: no frames, a single-color screenshot or already-frozen entities prove nothing. Compare what is shown with what was fed for the whole run.
- Run viewers against real retained data and look at the pictures; synthetic fixtures and file sizes hid an undefined function and placeholder images.
- For a billed generation check, prove storage and thumbnail routing with a fixture first. Submit once, reconcile the provider result and task usage, then use the same immutable output for every browser and renderer check.
- Derive a hosted result from independent data: decode the video, join frame maps to physics steps and match digests rather than trust report fields.
- Qualify a webhook only by a signature-verified callback with no polling; a PID, an idle socket or polling success is not evidence.
- A tool reported as rejected may have run, and a test the agent edited returning zero is not a verdict; read the state. Keep secrets out of diagnostics.

## Working practice

- Measure before blaming: an early probe blamed a second camera for stuttering because another tab was drawing on the same GPU at the same time; an A/B with everything else equal showed it cost little.
- Never infer a cause from silence. Record what was measured, inferred and not traced, and withdraw a claim explicitly when evidence disproves it.
- Before concluding an outage, confirm which profile and endpoint the probe targeted.
- When checking simulation provenance, reopen the same report through the profile that ran the Task. Another profile can read the retained Artifacts while lacking access to the Task and its event origins.
- A fresh event in a fork can have the same tick and exchange receipt as the parent's event. Use the original Task, native event reference and receipt point to distinguish independent occurrences.
- Check a Timeline reader at the opening, an intermediate point and the tip. Recording cues can cover the whole run while event membership stops at the selected point.
- An Axionomy package rebuild can allocate a different native opening point while producing the same trial outcomes. Use one immutable package for a physical comparison and check semantic reproducibility separately with the native experiment.
- Before regenerating a lockfile, verify the selected checkout and the manifest pins. Two worktrees can share a parent commit while selecting different dependency versions.
- Bind a file receipt to the exact bytes that readers will receive. Serialize once, then verify the length and digest by reopening the saved file, including in test fixtures.
- Reserve a fresh output path before dispatching a one-time operation. If the local log is interrupted, verify the original receipt and whether the operation ran before deciding how to proceed.
- Compare each server’s declared dependencies with the executable and MCP tool names allowed on each profile in the deployed sandbox policy. A successful client construction alone says nothing about whether a delegated call can reach its provider.
- Resolve a native rate against the ontology identified by the selected history. A fixture's namespace can differ from the authored world's even when both execute the same native rule.
- Write a design change in the owning `DESIGN.md` first, in the code's branch, with the options declined; correct it when a measurement contradicts it.
- A question from the user is investigated and discussed, not acted on, and a fix that reaches beyond the task, such as widening policy, waits for a decision.
- Agents skip READMEs: rules needed before a first push belong in the Computer handbook and in the Hub's refusals.
- Do not add compatibility to keep disposable development data; fix the source of truth.
- Open access early deliberately and list each widening for later lock-down.
- Separate failures that predate a change from regressions, record each cause, and record unplanned fixes.
- Run builds, checks and probes as unattended, logged scripts detached from SSH; recover a lost observer by invocation, never by relaunching.
- When servers depend on one another's Rust contracts, an SDK revision can reach the producer's contract before it reaches the producer's runnable server. Qualify the intermediate commit as a contract input and select the complete server revision only after its dependency pins and service checks agree.
- Use the same Git source and revision spelling for every SDK dependency that exchanges Rust types. Cargo can treat two references to the same commit as distinct crates, so inspect the resolved dependency graph before changing a trait implementation.
- Give each probe its own names and directory, and check for existing targets before uploading remote scratch files to an explicitly named fresh destination. Reuse verified installers and tools from their known task directories, and delete throwaway repositories, artifacts and links afterwards.
- On a shared node, budget for peak build and cache growth above the kubelet eviction threshold, even when the final image changes by only a few bytes. Recovery needs the threshold plus the configured minimum reclaim, held through the pressure transition period.
- jsonwebtoken refuses an `ML-DSA-87` header even when it only peeks at a token's claims; read an unverified token's header and claims with an algorithm-blind decoder before choosing its verifier.
- ML-DSA signatures are randomized: compare a re-signed token's header and claims, never its bytes.
