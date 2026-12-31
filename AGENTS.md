# Veoveo engineering

## Feature review

Apply this review to every new or changed Veoveo feature across repositories,
including read-only views, automation, infrastructure and recovery paths.

1. **Before proposing a solution**, read the [platform rule](ARCHITECTURE.md#one-owner-for-each-decision),
   the relevant [ownership map](ARCHITECTURE.md#where-each-topic-is-designed)
   and the owning designs. Trace one real request from the caller to the
   component that decides the result. Identify the evidence for that decision.
   Inspect shared types, route builders, metadata keys, capability inference,
   client selection and test fixtures as well as dependency manifests. For
   domain additions, explain whether an unrelated provider could do the same
   thing with Core, Hub and SDK held fixed. Account for every required change
   to a shared layer.
2. **Before editing a design**, state which existing contract the change uses,
   what happens when the owner refuses or becomes unavailable, and which
   plausible shortcut would bypass it. Include this in the normal plan or
   review. A short statement suffices for a local change.
3. **Resolve gaps at the owner.** If the contract lacks a capability, report
   the gap and extend it there within scope. If ownership is unclear or the
   proposal changes a platform boundary, explain the conflict and obtain an
   explicit architectural decision from the owner before proceeding with that
   part. A request for an outcome, a component design edit or a passing demo
   cannot authorize an exception. Continue independent work.
4. **Before implementation**, update the owning design and specify the
   [positive and negative checks](QUALIFICATION_CHECKLIST.md#checks-for-every-feature).
   Add executable regression coverage where the decision is enforced. Review
   the actual diff for alternate paths, including retries, cached reads and
   clients. Report observed results and any unverified boundaries separately.

The following documentation instructions apply to `veoveo-docs`.

## Documents

- Keep platform documents about contracts, ownership and observed guarantees.
  Put named scenarios, example datasets, paths, thresholds and walkthroughs in
  the owning example or qualification report. Describe the invariant in the
  core checklist so a different dataset can exercise the same behavior.
- Design lives in `DESIGN.md` files: how each part works now, in present tense, with no
  dates, evidence, status or history. Each decision has one owner; other documents link
  to it and never restate it. [ARCHITECTURE.md](ARCHITECTURE.md) holds only what no
  repository owns, and its map names the `DESIGN.md` that owns each topic.
- Status lives in [PLAN.md](PLAN.md) and the
  [qualification checklist](QUALIFICATION_CHECKLIST.md).
- Learnings live in [LEARNINGS.md](LEARNINGS.md): what holds and what not to repeat,
  each stated as the lesson in a sentence or two. Add one when a piece of work teaches
  something durable; change or remove one when it stops being true.
- This repository holds documents, not history. There are no dated records or evidence
  files: a piece of work's evidence goes in its report.
- The repository is public. No document names people, accounts or email addresses,
  describes anyone's machines or local paths, names an installation's hosts, or carries
  report, task or artifact IDs, connection errors or incident logs. "The owner" and
  "the reference installation" are the roles to use.
- Links to another repository are `https://github.com/<org>/<repo>/blob/main/...` URLs,
  never `../` paths.

## Visual guide

- Update `diagrams/veoveo-platform.html` in the same change as every major change to
  component responsibilities, runtime placement, identity/trust flows or the
  source-to-deployment workflow. Keep `ARCHITECTURE.md` and the owning `DESIGN.md`
  files consistent with the visual guide.
- Update the diagram when an illustrated pending path is implemented or qualified.
  The qualification checklist determines acceptance status; distinguish planned,
  implemented and qualified behavior. Do not infer acceptance from adjacent tests.
- Preserve the whitepaper colors and the three views: current platform, credential
  path and serving path. Update the snapshot date when reviewing new state.
- Edit the existing standalone HTML. Keep it self-contained; do not introduce a
  separate manifest, compatibility copy, archive or generated-image collection.
  Use its SVG/PNG export controls for images needed outside the guide.
- The diagram is published at `https://veoveo.bioma.ai/docs/architecture/`, public, by
  the Worker in [site/](site/): `sh site/build.sh` copies it into
  `.site/`, which is not committed, and `npx wrangler deploy --config site/wrangler.jsonc`
  deploys it. Its relative links to this repository's Markdown redirect to GitHub.
- After visual edits, inspect all three views in a browser and check component
  details, navigation and exports. A byte-for-byte relocation needs only file and
  link verification. An export check leaves nothing behind: delete the files it
  downloads, and never save the page itself.
