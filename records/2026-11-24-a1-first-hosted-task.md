# First hosted A1 learner stopped during environment setup

Rozgo submitted the short A1 project scenario through the native Simulation tool. Factory served native source `eb7befba67445ff6c41e900463c354b9a6574fdde0f5af6cf0f5e09a814348cc`, with worker manifest `c5ad3511d3f00922335b257351a12fc2ea11fbe12861a037d2c4672b93fe743d`. The project revision was `f186ee0de2f8e546d1655a6c756eb4d7de81e736944e6f48f288faaba4f4bceb`. It requested 256 native environments, seed 17 and 25 updates. [Failed run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20ae3-1f68-7381-a489-4dc5890fe793) · [Selected scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@f186ee0de2f8e546d1655a6c756eb4d7de81e736944e6f48f288faaba4f4bceb/scenarios/train-a1.json)

GPT-6 Astra verified Rozgo's Computer and the serving revision, called `sim__run`, located the original Task's error via the CLI and read its retained Artifact reference. The native Task failed after 74.804 s. The report identifies Task/invocation `01a20ae2-7d28-7950-9fd5-3c8d055755f6` and infrastructure failure. The worker reported CUDA device 0, 5 ms physics steps, then a native assertion opening a named semaphore with errno 13. IPC closed before the worker returned a result. Axionomy retained the initial learning request at `run-82b0e1ddf99667da0000000000000000:1`. The observed update count is zero. The worker returned no checkpoint.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Report `01a20ae3-1f68-7381-a489-4dc5890fe793` | 88,519 | `afc95b2fcba57cbeb7a3cc3d498cd7deac603e1221d81053395f9d43d72986b4` |
| Native history `01a20ae3-178c-7d01-97b1-e4b8f5424a59` | 143,360 | `450e59b498f87182fe7e363f64a95e084f98d088c97891c80876f8fe34242619` |
| Worker log `01a20ae3-1c67-7bd3-8f26-9af34b064b99` | 490 | `89dc8764369d5004a0c7ab0094610439b375440623467e8cc03cc335ed96115d` |

The Hub App displayed the interrupted learner outcome, zero confirmed updates and absence of a checkpoint. The direct component run using the same image in a network-disabled Docker container had previously finished 25 updates and reloaded its checkpoint. That component run used different process confinement. A successful hosted learner, a separately submitted held-out run with its checkpoint, and qualification of the resulting gait remain open. [Component evidence](2026-11-24-a1-offline-learner.md)
