# Alex can follow the Open Court variation and its repeat from the original run

The serving Simulation App lets Alex start at the shared Open Court fork, find the privately layered variation, and find its pinned repeat. Rozgo can open the shared fork. Under Rozgo’s grant, the derived-run listing ends after two empty pages. Those results agree with the direct read permissions on the variation. [Original shared strategy fork](https://sim.apps.veoveo.bioma.ai/review/01a20be9-2a92-7590-8732-422b4a66a496?trial=trial-0000) · [Alex’s private variation and repeat](https://sim.apps.veoveo.bioma.ai/review/01a20cac-75cd-7dc2-a2d0-ca72b2f404e0?trial=trial-0003&compare=01a20cb0-a5e4-7113-a3a1-23454096d029&compareTrial=trial-0003)

GPT-6 Astra verified the owner of each Computer, opened the shared report using `sim__inspect_run`, and queried `sim__list_runs` with `parentReport` at Simulation revision `82f6e6a8b13ed75d2df0dfc70a1db1d46fb03016b5629ff7a60e85c18142a0a2`. The original report’s SHA-256 was `132f551644e083db01b538e3f9ea89ee6fe335ed629ace38b0befe8523771545`. Its project is a source fork and the report contains no explicit parent run. This pins down where physical run lineage begins.

| Caller | Parent opened | Verified result |
|---|---|---|
| Alex | Shared strategy fork | One page, one direct child, the private variation. The child’s parent ID and digest match the opened fork. |
| Alex | Private variation | One page, one direct child, the repeat. Its parent ID and digest match the variation. Both select Alex’s project at the same revision. |
| Rozgo | Shared strategy fork | Two pages exhausted, zero children. A direct request for the private variation also failed. |

Alex’s complete service readback took 7.162 s and Rozgo’s took 5.719 s, after their Computer identities were checked. The earlier [private court physics record](2026-11-24-private-court-variation-and-pinned-repeat.md) contains both Task IDs, all four seed outcomes and camera comparisons. The current check verifies the underlying navigation calls and continuation across an empty authorized page. Chrome interaction with these particular links remains open.
