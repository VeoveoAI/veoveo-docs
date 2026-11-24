# Warehouse inspection on the new Simulation release

Factory served Git `b5d8574d7b22bfffc24603775b95ced734fdccc0` at native Lore revision `cc7ebfa170fc30895c584956d493a7a0f02a4baed9e3003b123b7db8aab2a69b`. GPT-6 Luna launched one ordinary mission through Rozgo’s Computer. The caller check took 1.042 s, the serving check 0.777 s, and `sim__run` 143.318 s. The complete sequence including five authorized Artifact reads took 150.002 s. The request pinned warehouse revision `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19` and controller SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The invocation was `01a20b63-bb8f-7ed3-a7fd-d80ffd957e13`. [Review this run](https://sim.apps.veoveo.bioma.ai/review/01a20b65-b818-7e02-9ce4-b68fefe4b597)

Go2 reached A at 6.48 simulated seconds, B at 14.02 and dock at 23.90. Each arrival met the 201-step measured dwell. The three intervals consumed 1,296, 1,508 and 1,976 steps at 5 ms. The native history ended at `run-e530cece483469b40000000000000005:6`. The worker exited after its input closed. The report recorded zero missing outputs and no infrastructure error. GPT-6 Astra independently read back the owner’s qualification log and checked the observed order, total time and returned member set.

| Member | Artifact | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| report.json | `01a20b65-b818-7e02-9ce4-b68fefe4b597` | 34,996 | `9430cd8931723b31c13679b7449f88a83d484ea1a33cc24e476a552b5db92a31` |
| frameTimeMap | `01a20b65-b42b-79b3-be19-21f9165150a9` | 259,268 | `2b3d2aff25a0318307bfa75be4f7baece4706c8d303cf5fad2821cd7b470adae` |
| semanticSnapshot | `01a20b65-95a4-7352-887e-fa398627a36c` | 143,360 | `f5f33c8e71b7446fdcbe13b1ef9e52c94b5a4427a6afca2a95bb00d855565853` |
| video | `01a20b65-9e45-7ea0-bd79-65ae97bba440` | 6,674,905 | `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a` |
| workerLog | `01a20b65-9a97-7080-af2d-f8e9ad219bbc` | 15,776 | `11df30fbaee9caf7567d75f45c25942fe549aa206f98c5e3cd40327a2193201e` |

The normal mission establishes a reference for interrupting the same pinned inputs in flight. Its video and timestamps establish the outcome of this completed invocation. A new cancellation needs its own stop, history, frame-time map and playable recording.
