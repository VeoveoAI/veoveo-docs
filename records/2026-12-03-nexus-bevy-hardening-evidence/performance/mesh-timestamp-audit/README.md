# Mesh pose GPU timestamp audit

The audit reads and hashes the eight GPU trial stdout files, compares their
terminal receipts to the saved summaries and preserves each timestamp pair.
It writes a separate reassessment while preserving every matrix artifact.

```sh
python3 pose-gpu-timestamp-audit/audit.py bench-matrix-final-two-repeat > pose-gpu-timestamp-audit/matrix-audit.json
```

| Mesh pose pass result | Samples |
|---|---:|
| Unshared positive raw intervals | 52 |
| Contested labels in two shared positive intervals | 4 |
| Native zero pairs already unavailable | 3 |
| Chrome equal endpoints already below exposed resolution | 22 |
| Total | 81 |

Both duplicates are in native single-threaded presented with the paused
window. The raw interval 6177578722877708–6177578722890250 ns was tagged at
live ticks 1 and 60. The raw interval 6177581742201000–6177581742206041 ns was
tagged at paused frames 30 and 60. Removing both tags from each group gives
three available samples for the single-threaded paused phase. It leaves every
warm live native summary intact. The four positive Chrome readings all span
one 65,536 ns timer bin, limiting the available precision.

The direct fixture stored 22 aggregate solver sums, 11 per device. The six
Bevy cases stored 24 distinct tick-tagged solver sums at their checkpoints,
four per case. Status snapshots may carry the last completed solver sample
forward with its original tick tag. None of these aggregate solver sums
include the individual pass endpoints needed to assess clock reuse.

## Mechanism and separate probe

The benchmark encodes the pass, resolves its query set and copies the result
into staging in Bevy's render graph. A later render-world system maps the
staging buffer after `RenderSystems::Render`, using that same submission
order. `PassTimer` stops reuse while encoded or mapping, and unmaps before
the following sample starts. Both anomalous intervals are separated by many
frames. The ordinary lifetime retains both query indices and the two buffers
and reuses them. In wgpu-hal 30.0.2, Metal's query reset is a no-op; pass
boundaries write through a `MTLComputePassDescriptor` counter buffer attachment
and resolves use `resolveCounters`. A previous interval reappearing suggests
stale query/resolve data. These receipts do not locate the missed write inside
Metal or exclude another backend or driver issue.

The isolated `box-pose-fresh-timestamps-source` worktree at
`b79e5a6261965938475a8e207872cad74d6b2a0c` is based on the original `b9f956d`
benchmark source. It uses distinct query, resolve and staging objects for the
16 expected samples and keeps prior objects alive until exit. Applying
`fresh-timestamps.patch` to b9 produces the same source edit. The processing
order, checkpoint workload and timestamp source are unchanged. Build from
that worktree and run a pinned copy of the executable with no other active GPU
trial:

```sh
cargo build --locked --release -p bevy_nexus3d --features gallery --example box-pile
box-pile --bench presented --gpu-sampling true --probe-ticks 1,2,60,240,600 \
  --fixed-per-frame 4 --deterministic true --culling no-frustum --camera onscreen \
  --paused-frames 120 --screenshot /tmp/fresh-timestamps.png \
  > /tmp/fresh-timestamps.stdout.log 2> /tmp/fresh-timestamps.stderr.log
python3 pose-gpu-timestamp-audit/audit.py --fresh /tmp/fresh-timestamps.stdout.log \
  > /tmp/fresh-timestamps-audit.json
```

Fresh and reused raw timestamps can distinguish whether the suspected
condition reproduces without object reuse. A successful fresh run alone
cannot establish why the previous run failed. Allocation changes mean the
fresh diagnostic is separate from all paired CPU/physics measurements.

## Strict Metal follow-up

The first fresh-object test reset the completed sample tag when replacing the timer. A held tick could therefore sample twice. The run emitted 14 live tags and exhausted its 16-object pool. The original strict auditor rejected it. Its raw receipts are under `first-attempt/`.

Revision `037cf21` preserves the completed tag across allocations. The unchanged strict auditor accepted all 11 live tags and five paused tags on the retry. This time all 11 live samples and three paused samples returned zero clock pairs. Paused frames 1 and 30 had separate positive intervals of 6,083 and 5,250 ns. The final 496,012-byte screenshot matched the standard on-screen deterministic capture byte for byte. With two positive results the test cannot determine the cause of the earlier reused intervals or validate their original frame labels. See `strict-retry/` for the executable identity, arguments, output and audited intervals. Apply `fresh-timestamps.patch.gz` then `preserve-tag.patch.gz` after decompression to reproduce the two scratch revisions.
