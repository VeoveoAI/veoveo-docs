# Watching the recording of a hosted Go2 inspection

A normal Veoveo Task ran Go2 through A, B and dock and retained the recording from that same invocation. The owner can open the report, inspect the Axionomy history and play the video on the installation’s Artifact content domain. [Open the run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20a73-48bd-7d20-877b-60fdedbf251a) · [Play the video](https://veoveo.bioma.ai/view/artifact/01a20a73-216c-79c2-a5de-d4bf9d4021d8/simulation-01a20a71-b146-7cf0-95aa-24b1e1a61529-video.mp4)

## Execution and evidence

GPT-6.1 Sol implemented the recording and retention path. GPT-6 Luna built and tested the frozen sources, checked the registry manifest bytes, deployed the source through Lore and Factory, and launched the Task from Rozgo’s Computer. Server Git revision was `699b4627490bec2f8f77e805b3e6c630db16b32e`, served Lore revision `6e05d3c49770c82a232b5436bb178f65cf77aeb526dad6ccf60d70f36c1f6266`, runtime revision `862076e1453f535f046bd96549f4ce064ebed3a7`, registry manifest SHA-256 `a3225b559925b6bc79c2a8116281c6a2c2c9cf33440d34cd372eda21a92be005`. The native release served with zero sandbox restarts. Validation included 58 server unit tests, 10 mission fixtures and the [separate real GPU worker test](2026-11-23-worker-gpu-recording.md).

The new `sim__run` selected the original Bioma inspection revision `37d9b031ec6d3b15d1db48ee7083a9f47e86ef3e9f86dafd3b0b3d2433c84e19` and Go2 controller Artifact `01a2007c-8e98-7e70-8987-54a2e077efa4`, SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The new runtime was an intentional input change. The CLI returned after 116.453 s. The first verifier expected the report at the product root and stopped. Reading the saved MCP product’s `metadata.report` recovered the result of the original request.

Task and worker invocation were both `01a20a71-b146-7cf0-95aa-24b1e1a61529`. The report `01a20a73-48bd-7d20-877b-60fdedbf251a` had SHA-256 `0173887ea149b21440e7444f466a8a858734cfa5f198ba2db5285127615bc60a`. Native history reached `run-72cc667887614aa60000000000000005:6` in its 110,592-byte snapshot.

| Evidence | Artifact | Verified bytes | SHA-256 |
| --- | --- | ---: | --- |
| 1,280 × 720 H.264 recording | `01a20a73-216c-79c2-a5de-d4bf9d4021d8` | 6,674,905 | `e6b929c35078346a2f93597b3626dfadade7575cc07904e922d6e3bd3c20750a` |
| Frame map | `01a20a73-43d6-7432-8931-7daa3b43f84e` | 259,290 | `b4bad63dd6f8728e4e9ddcd3c52441ec3299c61506ddc9685a8bcbfffeca251d` |

GPT-6 Astra independently inspected the report, source selection and history in the owner’s Computer. The successful calls took 1.002 s, 4.214 s and 1.983 s. An initial source inspection returned an unavailable selection after 1.387 s. A fresh call under the same grant identified Unitree Go2. That establishes an intermittent read failure. Its upstream cause was not measured. Independent Artifact downloads matched both report digests. Transfer of the MP4 took 2.056 s, the map 0.362 s.

| Arrival | Exact simulation time | First available frame at or after arrival | Media time |
| --- | ---: | ---: | ---: |
| A | 6.48 s | 130 at step 1,300 | 6.50 s |
| B | 14.02 s | 281 at step 2,810 | 14.05 s |
| Dock | 23.90 s | 478 at step 4,780 | 23.90 s |

## What the reviewer saw

In the Bioma Chrome profile the report showed Go2’s model, its measured stops and six decision/observation buttons. The Artifact viewer played the video. Chrome reported 1,280 × 720, a duration of 23.95 s, and a successful seek to the dock at 23.90 s. The extra 0.05 s is the display duration of the last frame in a 479-frame, 20 fps recording. In the second Chrome session the private report was unavailable. Its Computer ID identified Alex’s session.

In this release the video opens in the Artifact player. Its control is below the native history section. An event-selected recording beside that history, the linked USD thumbnail, and a recording grid for parallel trials have separate acceptance checks. Earlier inspection reports retain their original members.
