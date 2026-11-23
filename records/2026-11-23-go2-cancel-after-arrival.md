# A cancellation after Go2 reached the dock

The owner’s Task settled as cancelled. Go2 had already visited A, B and dock in 23.90 simulated seconds. The retained report includes the measured arrivals and Axionomy history. Its recording failed during publication. The live run browser showed the physical outcome as “completed” and gave no indication at the top of the page that the movie was missing. [Open this run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20a88-969e-7872-90e0-c7462d39ba71)

## Execution

GPT-6 Astra submitted the previous recorded inspection’s exact `replay.arguments` through the hosted Apps bridge in Rozgo’s signed-in Chrome. Submission took 11.543 s. The request pinned project revision `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19`, the Go2 controller digest, served Sim revision `6e05d3c49770c82a232b5436bb178f65cf77aeb526dad6ccf60d70f36c1f6266`, runtime image digest, and worker file identities. [Original recorded run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20a73-48bd-7d20-877b-60fdedbf251a)

GPT-6 Luna watched invocation `01a20a84-2b77-7500-b6f1-4026683ea4fa`. The worker dispatched the B action at 22:27:28.153669 UTC. The watcher requested cancellation through the owner’s Computer. By 22:27:29.778448 UTC the worker had dispatched the dock action. The final report contains 1,296, 1,508 and 1,976 steps for the three completed legs. The initial cancellation call returned MCP error `-32603` indicating that cancellation was requested and evidence retention remained pending or unavailable. An owner Task read subsequently returned `cancelled`. A retry used the same Task handle and owner. The terminal message supplied a collection locator. The independent Artifact reads below established which outputs were available.

## Readback

| Retained output | Actual bytes | SHA-256 |
| --- | ---: | --- |
| Report `01a20a88-969e-7872-90e0-c7462d39ba71` | 24,799 | `b75c00d0e6fa8247bc71c12505b10c8c8af4d98436ccfb7842344d2b176f50b8` |
| Frame map `01a20a88-92e8-7f41-91e1-cf27f286b108` | 259,274 | `f000919fa04bb75ba42ad4be4cf206872f90bce816c469c8908f3b0ed6b35209` |
| Axionomy store `01a20a85-9361-70e0-8a1b-a4680dee0db5` | 110,592 | `ede2f79d4237b0c0f12c0f25527c3a99cded0d358e6a45bbdd4fbfa6d6a91db4` |
| Worker log `01a20a85-9743-7221-b061-b3692b8e082b` | 15,098 | `5775929b3c38e7d89c70d0c9e7195e3d3c803cd46aa9c06f5ada4fc3785dfdad` |

The report records `recording member publication failed`. Owner `inspect_assets` resolved Unitree Go2 and Warehouse and returned no video for this run. Owner `inspect_history` opened `run-4640f87d77048e1a0000000000000005:6`. A fresh owner navigation to the bare Simulation URL selected this report and displayed the robot, route, 23.9 s duration and six exchanges. The App needs to make the missing recording visible beside the outcome. Interruption during physical motion with a playable partial recording requires a separate run.
