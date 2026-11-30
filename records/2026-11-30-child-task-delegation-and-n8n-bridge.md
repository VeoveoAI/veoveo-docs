# Child Tasks act for the person, n8n reaches the platform, and every component is on one stack

2026-11-30 (UTC). Coordinator Claude Opus 5.5 in Claude Code; design review and code surveys by read-only subagents.
Builds, gates and deploys ran as scripts on the Mac and the box (`~/k3s-builds/child-tasks-20261130/`). The plan is
[PLAN.md section 24](../PLAN.md#24-child-tasks-act-for-the-person-and-n8n-reaches-the-platform), approved by the owner.

## Why

A server could call another server's Task tool, but the child Task could not call a third server as the person: the
Hub kept no caller for it and the SDK refused its token. A Documents ingest or an n8n run that started `media__run`
would have been billed and then failed to store its output (`output_not_stored`). n8n's runners admitted only
`time__resolve_time`, waited at most 120 s and read nothing. Console, Time, Repo, Simulation, the template and Earth
were still on SDK `18a6e8c`/`109da84`, core `9be8fac` and `url` 2.5.8, which fails `cargo deny` (RUSTSEC-2026-0592).

## Changes

| Repository | Commits | What |
|---|---|---|
| veoveo-hub-sdk | `2ae51d8`, `92c7cb4` | A token may name its own Task beside a context that names none; a context's Task belongs to one of its actors; the test mesh records children with their parent, rechecks them by their own Task and cascades `tasks/cancel`; `HubClient::read_resource_from`. `92c7cb4` closes the 2026-11-24 `fix/url-origin-security` branch, whose note main already held |
| veoveo-hub | `c98d7e8` | A child's route keeps the person's caller with the creating call's servers (deadline the route's, at most 7 days) and names its parent (migration 0039); the caller check admits a chain that begins with the route's servers; a child recorded after its parent stopped keeps no caller; `tasks/cancel` and the administrative cancel cancel the children; core `d8b0e6f`, SDK `2ae51d8` |
| veoveo-mcp-n8n | `8af1bce` | The bridge admits any tool or resource of a server n8n declares uses for: 18 permissions of Artifact, Embedding, Media, Repo, Simulation, Thumb, Time and USD, none destructive, sensitive or administering; a call waits as the node's Wait asks, up to 24 h; `POST /n8n/bridge/reads`; the Veoveo Tool node's operation, Wait and address |
| Receivers, in pin order | Embedding `d26f01e`; Thumb `5b5a72b` (contract only), `1f67d5b`; Artifact `71f6b56`; Media `5d2169a`; USD `46944d4` | SDK `2ae51d8`; Artifact and Media also take `curve25519-dalek` 5.1.0 (RUSTSEC-2026-0620, published during the run) |
| Stack moves | console `dc7a145`, Time `b503da4`, Repo `be5b100`, template `d938f11`, Earth `30cd7e8`, Simulation `f6d9149`, core `4f8255b` | core `d8b0e6f`, SDK `2ae51d8`, `url` 2.5.9; Time pins Embedding `d26f01e`; Repo pins Thumb `1f67d5b`; Simulation pins Artifact, Repo, Thumb and USD; core takes `curve25519-dalek` 5.1.0 |
| Branches deployed but never merged (2026-11-24) | USD `fdb678e` merges `fix/linked-previews-url-origin`; Repo `003f1f5` merges `fix/pinned-files-patched-url`; Thumb `c9edaff`, Artifact `686406d`, Embedding `89d0b66` record their url branches as merged; core `4ae2893` takes its conventions note | The factory served USD and Repo from these branches. Merged onto the new pins, main keeps the composed-stage contributor authorization (USD) and pinned Files folders (Repo) |

Every commit passed `docker build --target check .` on macOS and Linux before its push, except: n8n's check needs
its fork base image, so it ran on the box with the local registry (87 tests) and natively on the Mac (64 unit, 2
bridge, clippy, `cargo hack`, `.sqlx` check); Simulation has no Docker check, and its README checks ran natively
on the Mac. Counts: SDK 391, Hub 568, Artifact 126, Media 77, Embedding 42, USD 694, Thumb 38, console 36, Time
170, Repo 34, template 18, Earth 83, core 373. The Hub's first gate failed 6 of 568: four debug-build stack
overflows (the Task-recording and cancel futures, now boxed), a nanosecond deadline against PostgreSQL's
microseconds, and an unannotated unbounded children query.

Simulation's `mission-fixtures` tests fail 11 of 12 against `bioma-sim-inspection` ("Function not found") on its
unchanged main too; its other checks pass.

## Deployed

| Installation commit | Steps | Result |
|---|---|---|
| `f358eda` | `platform-servers`, `hub` | Artifact 16.8 s, Media 17.7 s, Embedding 13.6 s, Hub 24.5 s; 18 of 18 steps match |
| `0e11cd6` | `platform-servers`, `templates` | console 21.4 s; `computer-v1` with n8n `8af1bce` and the release note; 18 of 18 |
| `1fc55ce` | `templates` | `computer-v1` with `hub-sdk-cli` from SDK `81fa9ca` (Earth's session, the CLI's grant renewal); 18 of 18 |
| `c5a9601` | `hub` | Hub `07032f9` (Earth's session: an app-origin WebSocket lasts as long as its refresh family), 28.4 s; 18 of 18; afterwards 106 tools listed and a runner search answered in 2.7 s |

Images: hub `31c195f3b92b`, artifact `cc92bf8abf1e`, media `c9533f753325`, embedding `c9cab06a6a01`, console
`9d4e245ca745`, hub-sdk-cli `bd13325a61d3`, n8n-computer `198f1f41d0d6`, computer `09ddebb7bd4f`.

Factory, each pushed to its Lore main as `rozgo@bioma.ai` after its Lore tree was compared with GitHub:

| Server | GitHub | Serving | After push |
|---|---|---|---|
| n8n runners team-a, team-b | `8af1bce` | `47cf00cd` | 545 s |
| Time | `b503da4` | `5d90515c` | 572 s |
| Thumb | `c9edaff` | `177ad608` | 573 s |
| template | `d938f11` | `51100d44` | 574 s |
| Repo | `003f1f5` | `3a351d75` | 137 s |
| USD | `fdb678e` | `2a9d0384` | 138 s |
| Earth | `808d743` (Earth's session, on my `30cd7e8`) | `c14bd63d` | 92 s |

The owner's two Computers restarted onto the new `computer-v1` (47 s and 17 s), and again onto the CLI from
`81fa9ca`; both mount `hub-sdk-cli@bd13325a61d3`.

Not deployed: Simulation. The factory serves `32a78b9` from `fix/timeline-inspection-default` (2026-11-25), and
its session promoted 38 newer commits to GitHub main without deploying them; main now also carries the new stack.

## Probes

As `rozgo@bioma.ai` unless noted, through team-a's runner (`n8n__team-a__run`) with three probe workflows pushed to
team-a's tracked branch:

| Probe | Result |
|---|---|
| `media-ocr-probe`: `artifact__create_download` then `media__run` `wavespeed-ai/paddle-ocr` (json) on `ocr-probe.png` | Succeeded in 27.7 s; Media Task `01a22e55-b77f…` stored `01a22e56-000e…`, `application/json`, 1,926 bytes. Its Hub route holds actors `[n8n]` with no Task, a deadline 7 days after creation (route 30 days) and parent n8n Task `01a22e55-b18d…` |
| Cancelling the n8n run while Media's child works (`tasks/cancel`) | The child was `cancelled` 0.6 s after the run's cancel answered |
| `time__resolve_time`, `artifact__search_knowledge`, `embedding__embed`, `thumb__thumbnail`, `usd__list_scenes`, `repo__activity`, `sim__list_runs` | All answered, 1.4 to 7.7 s |
| Read `artifact://artifacts/01a21f31…` | The record |
| `artifact__delete_artifact` | Refused by the Hub: n8n's token carries no delete permission |
| `media__run` as `alex.rozgo@vrx.group` (role `member`) | Refused: "Your roles don't grant the permission this requires" |
| Direct: `artifact__search_knowledge`, `embedding__embed`, `media__models` | Answered after the first deploy |

Media charges: one OCR run (USD 0.01) and the cancelled run, which may have reached the provider.

## Unplanned work and incidents

- My first probe push carried macOS metadata files (`._*.json`) into team-a's `workflows/`; the runner refuses such
  names and restarted 12 times from 21:04 to 21:19 UTC, serving nothing. Removing them restored it in 17 s.
- n8n's expression sandbox refuses a property named `arguments`; the probe workflow takes `input.args`.
- RUSTSEC-2026-0620 (`curve25519-dalek` ≤ 5.0.0, AVX-512 backend) appeared mid-run; Artifact, Media and core take
  5.1.0, and the Hub's lock already had it.
- The box's disk reached 82%, over the build guard; pruning Docker's build cache (38 GB) brought it to 79%.
- Long SSH sessions to the box were closed twice; builds and applies then ran detached.

## One Hub UI, and the cleanup

Console, Repo and Earth drew with three revisions of `veoveo-hub-ui` (`0da3a4b`, `632e0fb`, `3000d65`); each now
pins its main, `04e6d21`: console `b67e9e5` (36 tests), Repo `0e67e0d` (34), Earth `19d3959` (84), each passing on
macOS and Linux. Repo and Earth serve them in the factory (`73f6b75f`, `0c265afe`, 91 and 92 s after the push);
console runs from installation `a8a09b9`.

Every repository now holds only `main`: 77 local and 72 remote branches were deleted, each merged into main or
patch-equivalent to it, with their 21 extra worktrees. Eight local branches held commits in no main and on no remote
(six of Simulation's, `release/simulation-project-discovery` and a docs backup); they are archived as verified git
bundles in `.archive/branches-2026-11-30/` of the workspace, with how to restore them, and then deleted. The
worktree folders under `/tmp` held no files.

## Not covered

- No OpenCode qualification; every probe called tools directly or through n8n workflows.
- A chain of more than eight servers is refused when its last child Task exchanges, after that Task started; the
  Hub does not refuse the starting call itself. No chain today has more than three.
- No separate browser-session or data-environment tests for children; a child takes the same session, group and
  liveness checks as any Task.
- Simulation's main is not deployed: its owner decides.
