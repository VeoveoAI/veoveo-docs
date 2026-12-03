# Default-mode physics comparison for the six Bevy ports

Both Bevy platforms match the two upstream runs on the selected free-fall
trajectories, the tested slider and spherical assembly, the 2D fluid front,
the sand emission sequence and the lattice pins and weld. The settled 4,000-box
pile exceeds the declared 1 m outer-bound tolerance on both platforms. The
measurements below retain those misses.

The reference is the native Dimforge Kiss3d viewer on the same Mac, with its
default nondeterministic solver and the exact authored configurations. The
ports ran separately, first in native Bevy over Metal and then in the
owner's Chrome over WebGPU. Each physical comparison uses matching simulation
ticks and authored subjects. This does not measure the upstream viewer in
Chrome. The reference variation consists of two independent executions per
scene. [Methods and instrumentation](2026-12-02-nexus-bevy-upstream-instrumentation.md)
· [predeclared tolerances](../QUALIFICATION_CHECKLIST.md#o1-six-upstream-nexus-examples)
· [comparison code](2026-12-02-nexus-bevy-gallery-evidence/analysis/compare.py)

| Scene | Compared result | Native / Chrome |
|---|---|---|
| Dynamic insertion | All four initial falling bodies matched to 0.001 m per coordinate at ticks 1, 2 and 3. Both ports and both upstream runs reached 50,005 at 999 and stayed there at 1000. Late contacting positions are reported as observations. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/dynamic-insertion.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/dynamic-insertion.json) |
| Box pile | All four named boxes matched in free flight with seed 12345. Late horizontal extrema exceeded the default reference envelope, as detailed below. All-body bounds on both sides include the ground. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/box-pile.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/box-pile.json) |
| Joints | 221 bodies, 162 authored impulse joints, 26 multibodies and 411 total DOFs agree. At tick 300 the motorized slider reached 4.999895 m. Axial motion and transverse error met 0.02 m at all four ticks. The original spherical fixture sets limits on LinX/LinY. Its relative rotation and anchor error are recorded. The two true angular stops have their own probe. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/joints.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/joints.json) |
| Dam break | All six front samples satisfied the one-cell 0.2 m tolerance using the port's 0.05 m histogram bins. At 600 the exact upstream p99 values were 29.483429 and 29.420013 m. The native observation interval was [29.40, 29.45] m. The report preserves the furthest droplet as a separate statistic. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/dam-break.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/dam-break.json) |
| Sand emitter | The first three batches gave 1,800, 3,600 and 5,400. The last batch reached 250,200 at 1381 and the first skipped batch stayed there at 1391. The sampled fresh particle and early trajectories matched to 0.001 m per coordinate. At 1391 upstream slot zero rested about 0.190 m above the floor and the last particle was about 38.343 m above it. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/sand-emitter.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/sand-emitter.json) |
| Joint lattice | Both pins met 0.0001 m, the named center weld met 0.02 m, and all 8,064 GPU welds were present at every checkpoint. Native center-anchor separation was approximately 0.000001 m at tick 120. | [Native](2026-12-02-nexus-bevy-gallery-evidence/parity/native/joint-lattice.json) · [Chrome](2026-12-02-nexus-bevy-gallery-evidence/parity/chrome/joint-lattice.json) |

## The 4,000-box pile

At tick 240, native missed the minimum X, minimum Y and maximum X bounds.
At 600 it missed minimum X. Chrome missed minimum X and Y at 240 and
maximum Y at 600. As an example, minimum X at 600 was −26.242 m on
native against upstream's −31.016 to −29.871 m. The interval expands by
1 m in either direction for grading. Motion of the outermost body is
particularly variable during many-body contact.

After preserving these results, the team fixed the follow-up sample size
at 12 additional default upstream processes and six additional native Bevy
processes. The study ran every case with the same settings, without early
stopping or enlarging the acceptance margin. Four of the six new native
runs fell within the new reference envelope and its 1 m margin on every
axis. Run five missed three bounds and run six missed two. The plot shows
separate samples for all these runs and the original Chrome execution.
[Study plan](2026-12-02-nexus-bevy-gallery-evidence/analysis/pile-variation-plan.json)
· [per-run misses](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/held-out-comparisons.json)
· [individual reference runs](2026-12-02-nexus-bevy-gallery-evidence/upstream-runs/box-pile)
· [plot source](2026-12-02-nexus-bevy-gallery-evidence/analysis/plot_pile.py)

![Horizontal bounds of the 4,000-box pile measured at ticks 240 and 600](2026-12-02-nexus-bevy-gallery-evidence/pile-variation/horizontal-bounds.png)

The default-mode result is unchanged by the supplementary study. The
controlled deterministic case tests a separate hypothesis concerning
contact and coloring reservations. Its measurements must be identified by
their settings.
