# Simulation history observability gate run

## Candidate and scope

Validated the frozen Simulation candidate `755803aa38eb7488b1d21cd82da3e05356dcf87b`, parent `c9660ae0a6c63ea8454fd6aa61bb10d9290f19b4`, source manifest SHA-256 `a1fe563d813ce85d159173f59ff3b30671e9db55cf0ba611de41caa9e2f9c747` (87 files). The candidate changes `DESIGN.md` and `crates/veoveo-mcp-sim/src/history.rs` to reuse one verified native snapshot store across selected history heads and surface bounded read diagnostics.

No deployment was attempted. The running Simulation service remained `e61d5db59cd2f7788fd39e3f2dde5767ea1ffcca9ffaf23bc81b09c991b4f4e3`, ready and applied, with worker image `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`.

## Commands and results

Ran `/private/tmp/run-sim-755803aa-batch-history-full-gates-20261124.sh`; log: `/private/tmp/sim-755803aa-batch-history-full-gates-20261124.log`.

- Frozen UI dependency install, typecheck, and build: passed.
- Node UI suite with native report, sideline, grid, Hub, and Repo fixtures: 143 passed, 0 failed.
- `cargo fmt --all -- --check`: passed.
- `cargo check --locked --all-features --all-targets`: passed.
- Serial `cargo test --locked --all-features --lib`: 155 passed, 0 failed. This includes the native four-head shared-engine versus independent-store projection checks and partial-history error cases.
- Native mission, motion, training, and game fixtures: 10, 6, 3, and 12 passed respectively.
- Final `cargo clippy --locked --all-features --all-targets -- -D warnings`: failed at `history.rs:343` and `history.rs:351` with `clippy::manual_inspect`; both use `map_err` only to log and return the original error. Clippy recommends `inspect_err`.

Because Clippy is a required gate, this source candidate is not qualified for publication. The diagnostic was returned to the coder; no files in the frozen candidate were changed. The corrected immutable successor must rerun the affected gates and manifest check.

## Concurrent Task state at observation

At 2026-11-24 17:38 UTC, the existing Go2W training launcher and original held-out watcher processes were still alive on the reference host. Their logs showed the pinned preflight and a retry after parent observation interruption, with no terminal report recorded. This observation did not submit, cancel, or duplicate either Task. The separately authorized e61d cancellation probe remains unsubmitted until both Tasks have verified terminal outcomes.
