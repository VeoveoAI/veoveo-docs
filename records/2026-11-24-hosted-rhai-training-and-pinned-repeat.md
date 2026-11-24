# A two-update Go2W training run from the published Rhai recipe

Rozgo's Computer submitted the published two-update Go2W recipe to the native Simulation service at 21:41:15 UTC. GPT-6 Luna used the installed Hub SDK CLI after verifying the caller, selected Factory revision, settings and nine mission source hashes. An earlier local wrapper stopped while parsing its unexported request variable, before it called the service. The 21:41 request was the first native dispatch. [Open the retained run in Hub](https://veoveo.bioma.ai/apps/sim/runs?report=01a20f83-65cc-7532-ac41-730d81e29b67)

The NVIDIA GeForce RTX 4090 ran Isaac Lab's Go2W Flat task on Newton MuJoCo Warp with CUDA, 57 observations and 16 actions. The learner used 4,096 environments, seed 17, standing-command fraction 0.20 and effective wheel-speed penalty −0.01. It completed two optimizer updates through native index 1 in 31.550995 learner seconds. The native history recorded `observe/completed` at step 2. The worker exited after its input closed and the report lists zero incomplete outputs.

| Retained identity | Original bytes |
|---|---|
| Task and invocation `01a20f81-a5e4-74a3-9060-8e0fd82f1c7a` | Report `01a20f83-65cc-7532-ac41-730d81e29b67`, 40,899 bytes, SHA-256 `3adbab47f7cb86b562c0b930b5abea8b575d602727650ef8b848f855e7b3ca51` |
| Checkpoint `01a20f83-59f6-7343-ba04-958b97bd26b7` | 4,720,581 bytes, SHA-256 `b67f485112edf0a48ba52cf14f0a599ca3a9bd37954f94b23153319d16213217` |
| Native history `01a20f83-500c-7ab0-8f6f-e235200364d9` | 143,360 bytes, SHA-256 `65fafbe4080e81c41d73cc9189bfdaf5e476bfd33f5839bc1f967047efc909b4` |

GPT-6 Luna independently downloaded the original report, checkpoint and semantic snapshot through the owner's Artifact grant and hashed their bytes. The report matched the native inspection body. The checkpoint and history matched the digests recorded by the worker and the report. GPT-6 Astra opened the same report in signed-in Chrome, inspected its final exchange and followed **Simulation definition** to project `fe56854e227c8a2d4c0f3c98d24cda59` at revision `912b7448b8146f574c9b5f5a67fcda5d0c2a4faae1096a8ae410074f75aead7b`. It opened the authored `scenarios/train-go2w-wheel-penalty.rhai`, 422 bytes, SHA-256 `b85bb989dfea37d3fb9d9104d9325706da318a910b772448564632ab5e348c3f`. The shared robot library was pinned at `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`. The service reported its actual source revision `877bd39f26fd84cfeb83daeeed679ce633b586c271f031e43e0fb090d3c54d07` and native runtime image `sha256:8c3c523292d12d39484431180e4a2a8d9d408cdf27d9061c53823c412c70d5fc`. [Published source](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@912b7448b8146f574c9b5f5a67fcda5d0c2a4faae1096a8ae410074f75aead7b/scenarios/train-go2w-wheel-penalty.rhai)

## Run again in the owner's browser

At 21:47:36 UTC Astra clicked **Run the pinned simulation again** once. The native App displayed **Working**, disabled the repeat button, then displayed **Completed** and opened the child report created at 21:49:46 UTC. Its two confirmed updates took 32.077735 learner seconds. The UI displayed a link to the original run. Astra compared the two original report bodies in the browser. The admitted input structures, including every source file identity, and the executable structures compared equal. The child explicitly bound its parent to the original report ID and SHA-256. [Open the child in Hub](https://veoveo.bioma.ai/apps/sim/runs?report=01a20f89-4de4-7810-afdf-0d76d6d2771b)

| Child identity | Value recorded by the native service |
|---|---|
| Task and invocation | `01a20f87-7d56-79c2-8a66-bbe27d96f098` |
| Report | `01a20f89-4de4-7810-afdf-0d76d6d2771b`, SHA-256 `ae283f3061573dfb66ef6d81ade749e7627afe215fea56563ad43234b2aaf2b1` |
| Checkpoint | `01a20f89-408d-7b91-98fc-b89edc148762`, 4,720,581 bytes, SHA-256 `2e98647b2f280e70f78be8671f491cc2948daa1501a5163218023af7be00f70c` |
| Native history | `01a20f89-35fb-7150-a0e8-97c5e4bb8e69`, SHA-256 `0a85a44530baf8dc114110ead02720010ae5addadb83ad69eee4e9e52988c780`, point `run-043342a18af12b640000000000000001:2` |

The two checkpoint files have different digests. This check establishes identical inputs, explicit ancestry and independent outcomes. It does not establish tensor equality or gait quality. Each walking evaluation uses the particular checkpoint it names. The local team guide includes the original training result in `output/robotics-dev-update/30-go2w-short-training-result.jpg`.
