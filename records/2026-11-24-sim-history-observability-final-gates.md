# Simulation history observability final gates

## Frozen source

Ran full gates on the corrected immutable candidate `32dbee1bcb4b2a38bb3934cef67739a717dc48cb`, parent `755803aa38eb7488b1d21cd82da3e05356dcf87b`, tree `70cd23559be88bcf17955d04536724498142c95e`. Its 87-file manifest SHA-256 is `d851a2978d763b0b651e579ee66cc6023df167c25a31acd65d8ddada16e092ca`. The only source delta from the 755803aa snapshot is `history.rs`: two `map_err` logging closures changed to `inspect_err`.

## Validation

The focused follow-up run passed six `history::tests` and `cargo clippy --locked --all-features --all-targets -- -D warnings`; `cargo fmt --all -- --check` and the exact 87-file manifest comparison also passed. Log: `/private/tmp/sim-32dbee-history-focused-clippy-20261124.log`.

The complete runner `/private/tmp/run-sim-32dbee1-full-gates-20261124.sh` passed with log `/private/tmp/sim-32dbee1-full-gates-20261124.log`:

- Frozen UI install, typecheck, and build.
- Node UI suite with native report, sideline, grid, Hub, and Repo fixtures: 143 passed, 0 failed.
- `cargo fmt --all -- --check` and `cargo check --locked --all-features --all-targets`.
- Serial all-features library suite: 155 passed, 0 failed. This includes the four-head shared-engine/independent-store equality and partial-history failure coverage.
- Native fixtures: game 12, mission 10, motion 6, training 3 passed.
- `cargo clippy --locked --all-features --all-targets -- -D warnings`.
- Post-build source manifest: 87 files, 0 mismatches.

The prior 755803aa Clippy failure is recorded separately; this corrected final freeze passed the required full suite. No Simulation deployment was made. The current serving service remained `e61d5db59cd2f7788fd39e3f2dde5767ea1ffcca9ffaf23bc81b09c991b4f4e3`, ready, with worker image `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`.

At 2026-11-24 17:42 UTC, the original Go2W training process and held-out watcher were still alive; their original logs had no terminal receipt. No duplicate Task or cancellation was submitted. Promotion remains on hold until the original training, held-out, and separately authorized e61d cancellation have verified terminal outcomes.
