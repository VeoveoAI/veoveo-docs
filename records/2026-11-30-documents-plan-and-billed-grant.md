# The billed role for Jonathan Larios, and the investigation behind the Documents plan

On 2026-11-30 the owner asked for two things. First, that Jonathan Larios may run Media's models. Second, a planned way
to make documents searchable, after asking whether to build a RAG server on [Rig](https://rig.rs/). The plan is
[PLAN.md section 23](../PLAN.md#23-documents-the-text-inside-files-searched-in-passages-that-cite-their-source).

## The billed role

| Step | Result |
|---|---|
| Sign-in | The installation administrator's stored Hub sign-in (roles `administrator`, `operator`) was renewed by a read-only `veoveo-installer plan` at installation `df85c95`. 17 of 18 steps matched; `lore`'s Deployment image differs, from another deployment |
| Read | `GET /admin/local/control-plane`: revision `gcp-01a22950-aa6e-76a3-97ed-199fc62dbde8` (published 2026-11-29 21:58:02 UTC), 6 grants: `member` 4, `admin` 1, `billed` 1. His principal (`…#5ad5875e-c304-4682-be2f-28c11cd67d26`, tenant `reference`) held only `member` |
| Validate | `POST /admin/local/control-plane/validate` with one grant added, `billed` to the same subject and tenant: only `authorization.grants` changes; one grant added, none removed |
| Publish | `PUT /admin/local/control-plane` with `If-Match` on the revision read: 200, revision `gcp-01a22b0a-47a3-75d1-8993-66e343cd4e79`, published 2026-11-30 06:00:23 UTC, SHA-256 `498699b215e0…`. Read back: 7 grants, his `member` and `billed` |

The roles: `member` allows read and write with no risk, `billed` the risk `billed`, `admin` every risk. Hub grants a
permission only when a held role allows its access kind and every risk, so `media.generations.run` (write, `billed`) is
now his. The installer leaves people's grants out of what it publishes, so its plan shows no difference. The script is
`~/k3s-builds/billed-20261130/grant.py` on the build box. It never prints the token.

Not verified: his own `tools/list`, since nothing here can call as him. Nothing caps spending: he can run any model
in Media's catalog.

## Rig

Read from [crates.io](https://crates.io/crates/rig-core), [docs.rs](https://docs.rs/rig-core/0.47.1) and
[the repository](https://github.com/0xPlaygrounds/rig) on 2026-11-30. Nothing was built.

- **Version:** `rig-core` 0.47.1, published 2026-11-25. It is MIT-licensed and every version was published by one crates.io account.
- **Release pace:** 13 minor (breaking, pre-1.0) releases between 0.35.0 on 2026-04-13 and 0.47.0 on 2026-11-20. The
  README says: "Rig is pre-1.0, so releases break APIs."
- **It would build here:** its MSRV is 1.97.1 against our 1.100.0, and `rig-postgres` 0.47.1 uses `sqlx` 0.9, as we do.
- **No chunker:** `rig-core`'s source has no text splitter.
- **Loaders:** PDF through `lopdf`, in-process. EPUB is also supported.
- **`rig-postgres`:**
  - `PostgresVectorStore::new(model, pool, table, distance)` embeds queries through a Rig model it holds.
  - Its filter is a `WHERE` fragment.
  - No word or hybrid search was found in its documentation.
- **Embedding models:** provider clients (`DynModel<Embedding>`). Their transport traits could not be read: the
  docs.rs and GitHub pages answered errors.
- **MCP:** `rig-rmcp` is an MCP client only.
- **Not adopted:** we need none of its agent or provider layers. What we lack, a chunker, it does not have. Its store
  is weaker than the SDK's `PgKnowledge`, which has:
  - word and vector rankings fused by reciprocal rank;
  - the server's read rule bound to the verified caller before ranking;
  - vector writes guarded by row version;
  - index Tasks run as the person.
- **Chunkers considered instead:**
  - `text-splitter` 0.33.6 (2026-11-22; optional Markdown, `tokenizers` and `tiktoken` sizing): also pre-1.0 and
    frequently released.
  - The monorepo's `structure-v1` (`/Users/rozgo/BiomaAI/veoveo` at `5e3f55198`, `servers/knowledge-mcp/src/chunk.rs`,
    95 lines), with its retrieval evaluation harness: ours, with no dependency, and the one PLAN's Later section
    already names. The plan ports it.

## Platform facts the plan rests on

Read from the owners' `DESIGN.md` files and code at their current `main`.

| Fact | Source |
|---|---|
| "A Task another server's call created keeps none and cannot acquire further Task delegation"; an exchange from such a Task is refused `invalid_grant` | Hub `DESIGN.md` § calls between servers; `src/state/task_routes/delegation.sql`; `tests/call_started_tasks.rs` |
| Media stores outputs after the provider finishes, as the run's caller; a failed store ends the run `output_not_stored` after billing reconciles | Media `DESIGN.md` § outputs; `src/run.rs` |
| No server calls `media__run` or another server's Task tool today; servers call Artifact through `ArtifactClient` | grep across the workspace |
| A server's exchanged token carries only the declared permissions the caller holds now, so a server's use of a billed tool needs the person's `billed` | Hub `src/delegation.rs`, `src/policy/grants.rs` |
| A call starts at most one Task; `PgKnowledge::index` is public, so an ingest Task can embed its own records | SDK `src/durable_tasks/call.rs`, `src/knowledge/pg.rs` |
| `PgKnowledge` takes several sources; keys are `uuid` or `text`; 8 records per Embedding call, and one failed call fails all 8 without retry | SDK `src/knowledge/pg.rs` |
| Embedding: 8 items a call, 8,192 tokens an item, 16,384 a batch, 64 KiB of text a request, 300 s of audio or video a source; it exposes no tokenizer, and chunking is out of its scope | Embedding `DESIGN.md`; `src/contract/types.rs` |
| Artifact indexes a PDF or text file by name and metadata only; `create_upload` checks only that `derivedFrom` sources are readable; there is no batch readability tool, no listing of derivatives and no deletion event for servers | Artifact `DESIGN.md`; `src/mcp/knowledge.rs`; `src/store/uploads.rs`; `src/store/artifacts/visible_sources.sql` |
| Thumb confines its tools with Landlock ABI 4 (no network), rlimits and a job folder through its own `confine` subcommand; its image installs `poppler-utils`, LibreOffice and `ffmpeg`; it reads each artifact as the person, 8 at a time | Thumb `DESIGN.md`; `src/confine.rs`; `openshell/image/Dockerfile` |
| Media's outputs carry all of the Task owner's data labels and no `derivedFrom`; `openai-whisper-turbo` returns `{duration, language, text}` with no times | Media `src/run.rs`; [2026-11-28 record](2026-11-28-media-inline-outputs-and-policy-dns-refresh.md) |
| Factory servers (Thumb, USD, Repo, Earth) register and get a database login for their schema; pgvector lives in `_extensions` of the installation database | ARCHITECTURE.md; Earth `DESIGN.md`; the installation's `postgres/README.md` |

Not verified: whether a factory instance's database holds `_extensions`. It is the plan's first factory check.
