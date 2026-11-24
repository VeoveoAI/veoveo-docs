# A cancelled A1 training Task retained 205 learning iterations

Rozgo cancelled a running A1 learner on the reference RTX 4090. The Veoveo report recorded 205 completed PPO iterations and 131.702 seconds in the learner. The Axionomy exchange recorded the same count, and the downloaded checkpoint itself contained zero-based iteration 204. One iteration collected 24 transitions in each of 4,096 simulated environments, giving 20,152,320 transitions before cancellation. [Open the cancellation in Simulation](https://sim.apps.veoveo.bioma.ai/review/01a20ce8-1564-7ad0-88de-a309f180a795?point=run-0defaa8d69be998d0000000000000001%3A2) · [Full training on the same source](2026-11-24-a1-full-width-hosted-checkpoint.md)

GPT-6 Luna used Rozgo’s stored SDK profile on the reference host and checked the Factory caller and serving source before invoking native `HubClient::start` once. The initial watcher stopped before submission when its local grant lacked `console__computer`. The corrected watcher used the Factory caller available to that profile. The project was `fe56854e227c8a2d4c0f3c98d24cda59@2adf2b47e100329130b0587993432aa727ce7ab5205d16cbcbd1925338593f97`, scenario `scenarios/train-a1.json`, seed 17 and budget 5,000 iterations. Factory served `98dda5ad439e4840102fd243ee58976de151bedf99c0853f922e44499bc04e73`. The task and invocation ID was `01a20ce4-c954-7b01-b759-ce1f0fbd1a38`.

| UTC | Native evidence |
|---|---|
| 09:32:06.702 | Simulation dispatched the native training request. |
| 09:34:17.590 | The same Task handle returned `working`. |
| 09:34:27.195 | Same-profile Task cancellation returned `cancelled`. |
| 09:34:27.486 | A fresh Task status read confirmed the terminal state. |

The terminal Task envelope supplied the invocation locator. Rozgo’s Computer independently found exactly one corresponding report through the native Artifact collection. `sim__inspect_run` identified the registered Unitree A1 Flat task, CUDA Newton MuJoCo Warp, 4,096 environments, 24 transitions per environment per iteration and 205 completed iterations. The worker exited after its input closed. `sim__inspect_history` showed `training/rate/request/train` followed by `training/rate/observe/cancelled`. Its native terminal exchange had parameter `iterations=205`, with 205 also present in the resulting account and exchange receipt.

| Member | Artifact | Bytes | SHA-256 of owner download |
|---|---|---:|---|
| Report | `01a20ce8-1564-7ad0-88de-a309f180a795` | 33,332 | `26988e1a0e22d4d40f9e46d7cf877d7007a5c859999c3a9372da5906661ed3f7` |
| Partial checkpoint | `01a20ce8-0e52-7173-a83b-c84b57d5198f` | 4,566,597 | `ffa43350bb43d2b6abe41af2066b6dba0d69f7a5fad8024df9c805af58855df0` |
| Axionomy snapshot | `01a20ce8-0851-7da0-b4b0-f63eb1b16d33` | 143,360 | `581910d8b6a4b7d556f19b0db9ee8f9d0126e51d5604039aef6682c42675709a` |

GPT-6 Astra checked all three downloads against their declared digests through the owner’s Computer. Reading the report, history and three products took 4.497 s. A second native checkpoint download verified the SHA again. A read of its 6,666-byte serialization metadata found iteration 204, actor, critic and optimizer state dictionaries, and 68 tensor storage members in the archive. This qualifies cancellation after learning, exact counting and retention. Walking ability requires a separate locomotion trial. The training scenario has no camera recording.
