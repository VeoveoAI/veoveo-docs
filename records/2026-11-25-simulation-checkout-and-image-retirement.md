# Simulation checkout and image retirement

Three historical worktrees were removed using ordinary Git worktree removal. The fresh inventory went from 110 to 107 checkouts. Those three entries account for the entire difference. Each checkout’s named local branch, upstream tracking ref and advertised remote branch resolved to the same commit before and after removal. The recursive Git tree listing for each surviving branch matched the original byte for byte.

| Removed checkout under /private/tmp | Retained branch | Commit | Tree | Tracked entries | Check and remove time |
|---|---|---|---|---:|---:|
| `veoveo-runtime-collada-images` | `fix/package-collada-image-uris` | `168a102834a08168621ce0a5d383177c6728c057` | `5b86c34b550a899605c78c5be28171040666a6d9` | 29 | 2.131 s |
| `veoveo-sim-related-source-review` | `feat/simulation-related-source-review` | `644eecf9d1d0b856ef491e0a2709390b682b3891` | `3c46edc7589d8818ab4b8d904ba72c0ca1f3407b` | 85 | 2.067 s |
| `veoveo-sim-standing-cues-result-release` | `release/standing-cues-native-result-context` | `09c35db9f7b3c7036a70e1ec6c66c80794c919e4` | `bc0d84f9af1b63ddf74d0b23afbd571dc1ba1b35` | 85 | 2.357 s |

GPT-6.1 Sol prepared the inventory. GPT-6 Luna checked both source repositories and the reference host. GPT-6 Astra reviewed the results and performed the three individual removals. Immediately before each operation, Git showed a clean checkout and zero ignored or untracked entries. Each commit was an ancestor of the accepted branch in its repository. The scoped consumer scan found no active script reference, and the open-file check found no process holding any of the three trees. Ordinary `git worktree add NEW_PATH RETAINED_BRANCH` can reconstruct each one.

The final inventory contains 87 Simulation service worktrees and 20 runtime worktrees. All 31 service and nine runtime worktrees that had local modifications at the initial audit were preserved. The isolated rover prototype remains at `/private/tmp/veoveo-runtime-rover-koth`. The scratch receipt comparison accounted for every previously inventoried path. Four hundred receipts retained their original bytes. Two actively developed media inspection scripts changed, and 19 new evidence files appeared during qualification.

The reference Linux host returned 202 Docker image configurations, zero Docker container consumers and 134 Kubernetes workload image references across pods, sandboxes, deployments, stateful sets and daemon sets. The historical source inventory included eight immutable image groups. The current and historical worker images, producer images, source archives, original media and uncommitted source were preserved. Three Kubernetes inventory commands exited successfully with stderr, so the image audit conservatively marked its coverage incomplete. No image or cache was retired. The audit records references and configuration sizes. Disk space reclaimed was not measured.

| Evidence | SHA-256 |
|---|---|
| Exact pre-removal inventory | `6dab80ec2ba833cee8c5a338ea57eec4c9ced92d22d89c7e65fa5df632910741` |
| Post-removal inventory | `ce6774cc88b9dcd7f599b8833f939223938a8297a9a23f1b7dcbf449fc7557ce` |
| Reference-host images and consumers | `7474af483d9e3497e01d0bc308c8bb62f6fd2f8acd5c5704013f39d2e7f8c341` |

The private local receipts and reproduction instructions are under `.tmp/sim-contract-cleanup/retirement/` in the integration workspace. The buildable baseline, protected historical evidence and replacement runtime are identified in the qualification records. [Baseline source and original recording](2026-11-25-simulation-baseline-source-and-go2-controller.md) · [Two-team source and output identities](2026-11-25-two-team-simulation-contracts.md)
