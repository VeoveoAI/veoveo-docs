# Opening the source of a saved Open Court match

Rozgo and Alex each opened the same recorded match through their own Veoveo Computer. Its recorded source identified the project, immutable revision and scenario. Both callers could follow that identity through Simulation and inspect the two Go2 models, Open Court and nine governing files. The full-page reviewer had no link to that definition. [Recorded Open Court match](https://sim.apps.veoveo.bioma.ai/review/01a20be0-498b-74d1-96b0-dbac9afe2bcc) · [Exact simulation definition](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=151d44f5f1e70b9a6f55d417d32a1949691bddbf12dc6c59d6d49126ff283e06&scenario=scenarios%2Ftag-open-court.json)

GPT-6 Astra verified each Computer identity, then used `sim__inspect_run`, `sim__inspect_scenario`, `sim__list_projects` and a read of the installed `ui://sim/runs` resource. Each caller received report SHA-256 `a87b633efe5a01f11eb2161f180cfba8fe5b786befbef8fd33f6b4e30f160054`. The inspection’s repeat arguments and the report’s frozen project agreed on the revision and scenario. The `paired-trial-library-provenance` branch still pointed at that revision among the 11 returned branches.

| Caller | Read saved report | Open definition | List branches | Complete check |
| --- | ---: | ---: | ---: | ---: |
| Rozgo | 1.145 s | 15.848 s | 1.384 s | 18.818 s |
| Alex | 1.131 s | 15.817 s | 1.237 s | 18.649 s |

Both native App reads returned 412,193 bytes with SHA-256 `ea0036423f2dd3cdd913e1994439ddfdf161533009960ab31046a4aff72371ac`. The serving run renderer offered an open-run link. Its only call to the pinned-definition link builder was in the project view, and the full-page review hid the Projects tab. The run renderer also selected four recent reports without a source comparison. A direct run-to-definition link and suggestions matched to the exact source are under development. This check inspected the signed-in service responses and served application code. A signed-in Chrome click remains to be qualified.
