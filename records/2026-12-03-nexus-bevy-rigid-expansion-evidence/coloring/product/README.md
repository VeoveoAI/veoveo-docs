# Pyramid coloring diagnostic

The source worktree at `991f270ebb464315470189342465e67d80c40321`
adds scratch diagnostics to `5422fbc`. It uses the native Bevy gallery and
keeps the original scene, solver kernels, bucket count, color ordering,
physics guard and observation schedule. Only the optional round experiment
changes the number of Topo-GC rounds. These instrumentation runs cannot
serve as ordinary performance evidence.

From `source/`, build the locked Pyramid example:

```sh
cargo build --locked --release -p bevy_nexus3d --features gallery --example pyramid
```

Use the actual output path when running, and preserve each stdout/stderr
and exit result in a new file. The initial control reproduces the fixed
round budget. Select a larger round count for the separate differential.

```sh
NEXUS_PYRAMID_COLOR_PROBE=1 target/release/examples/pyramid \
  --deterministic true --fixed-per-frame 4 --probe-ticks 1,2,3,60 \
  > ../fixed.stdout.log 2> ../fixed.stderr.log
NEXUS_PYRAMID_COLOR_PROBE=1 NEXUS_PYRAMID_PROBE_ROUNDS=128 target/release/examples/pyramid \
  --deterministic true --fixed-per-frame 4 --probe-ticks 1,2,3,60 \
  > ../rounds-128.stdout.log 2> ../rounds-128.stderr.log
```

A physical guard failure can exit nonzero after logging the probes. Look
for exactly 60 `NEXUS_PYRAMID_COLOR` records. Each post-step record scans only
the active contact-link range using the solver's actual colors, completion
marks, body groups, split velocity exclusions and CSR adjacency. It counts
color zero and above-limit slots together as `unsolved_bucket_slots`, since
both route to the unsolved bucket, and separately counts uncommitted marks
and solved buckets retaining uncommitted colors. The conflict counter counts
adjacency incidences, so one pair touching two unsplit groups may be counted
twice. It is not a full count of all GPU memory accesses.

The single 2,400-byte CPU mapping occurs at tick 60. The raw per-tick flag is
an early-exit state and cannot distinguish an unfinished graph from an
assignment completed in the final allowed round. A positive record with no
unsolved slots or solved-conflict incidences supports a valid assignment
for the recorded solver graph. When the raw flag is zero and the scan finds
unresolved conflicts or unsolved slots, the application guard is identifying
a real unsolved contact interval. A zero flag can drive the original viewer's
lagged color growth; neither the originally completed viewer nor a larger
number of rounds alone establishes correct contact handling.
