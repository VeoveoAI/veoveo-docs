# Opening a trial at a recorded timeline point

The reference is Alex’s retained Pillars batch, trial `trial-0002`, selected at step 67. The previous viewer put 73 exchange cards ahead of the graph and required opening a disclosure. Its native layout used a row for each of 248 stored segments. The selected row could be visible while the other three trials were outside the graph’s scrollport. [Open the recorded point](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002&point=run-d6357b2ca6948e2400000000000000e1%3A67)

## Source and component checks

GPT-6 Astra checked upstream decision D-065. *Timeline* names the steps and branches a reader can explore. *History* remains the sequence of exchanges that led to one point. GPT-6.1 Sol updated the Simulation reader and embedded Studio components. The native integration commit merges upstream `6e3511c` into the existing integration branch. Its only differences from upstream are the two already-published Cargo files that select versions shared with the SDK. The public reference was read back at `e61a44ea776f6a9cb5f8341895ce541a69623141`. [Upstream terminology](https://github.com/BiomaAI/axionomy/commit/6e3511c63aebdf57a48b7a26f8cc9cf6cc18b245) · [Integration revision](https://github.com/BiomaAI/axionomy/commit/e61a44ea776f6a9cb5f8341895ce541a69623141)

GPT-6 Luna ran the locked native engine timeline tests (4 passed) and Studio API tests (2 passed). The all-feature engine and Studio API check took 7.61 s and Clippy took 4.89 s. These checks exercised the native dependency in isolation.

## Historical input

Alex’s authenticated service read identified report SHA-256 `4728bc512213a832532076521ea54f4a452018c0df0062dcd7ab21b2673545de`. Its reader returned 68 points from the initial state through `run-d6357b2ca6948e2400000000000000e1:67`. The selected trial ends at `run-d6357b2ca6948e2400000000000000f1:73`. The report binds a 1,118,208-byte snapshot with SHA-256 `6a2fd93efc38882f93e7ba808a28af57475eea0f99ecf88c6521846a425a3d2f` to producer `fb91e1cc677582eaaf8203a90fdfb424e4ba1d54`. An initial probe had two characters transposed in the report ID and received the ordinary unreadable response. The corrected ID resolved under the existing grant.

Luna downloaded the original report (288,084 bytes) and snapshot and verified both digests. The new native reader opened those snapshot bytes and projected all four retained heads at step 73. The layout test used the actual selected-point response. It resolved all 68 ancestors of the selection and all five named refs, including the start. The four overview lines measured 706.8 × 150 CSS pixels using Studio’s layout function. Those dimensions describe the drawing, not a measured browser viewport.

The comparison grid now mounts its shared timeline immediately. A backward-seek check originally asserted against the step captured when each timeline first mounted. GPT-6.1 Sol traced how the mounted timeline receives subsequent step changes and changed the assertion to observe those selections. On seeking back to the start the existing timeline selected zero, and the other three timelines opened at zero. This correction touched only the test.

## Simulation builds

| Source | Complete UI suite | All-feature Rust library | Private release Git |
| --- | ---: | ---: | --- |
| Default | 201 passed | 180 passed | `2f30d69e4177a777df18124fd9c6c00e3d6ec407` |
| Controller-contract development | 202 passed | 186 passed | `a666d1258148ecab2016299ac75909a18688f240` |

Both releases passed TypeScript, the UI bundle build, Rust checks and Clippy. Each final source tree contains 91 files. The generated timeline script has SHA-256 `8d30cb40433c7d1908fbb5c1e46fc359d7fe7fed43b333b6ead292b84b4d4464` in each. The branches select different pre-existing execution inputs, so each was tested against its own authored mission. The development branch initially received an older Warehouse fixture lacking its `command` and `halt` functions. Its four native integration suites passed 35 tests with the matching fixtures, including all 12 mission cases. No new physics run was required to test playback of the retained batch.

## Installed services

After publication, clean source reads verified 91 files on each branch. The default reached applied and serving revision `72942f14c3031fbbd838f1191ed0d1a5b6a4bea61bb6cab98fddea19a1d76168`. The controller-contract development route reached `748cd39b7a7621049d34980378d36b62a5b6d2074889bae1894d03affb730bf7`. Both reported ready. The publisher's first local wrapper looked for the uploaded release packet under the wrong filename and exited before using the repository. The next wrapper used the uploaded name. Each branch received one native commit.

From their own Computers, Alex and Rozgo called `sim__inspect_timeline` on the historical report at trial 0002, step 67. Both services returned the expected snapshot digest, 248 segments, 68 ancestors and the original point and trial endpoint. Their responses identify the older producer and the current reader separately.

## Hover card and cursor on a saved link

The user's next screenshot showed text crossing the hover card's right edge. The adapter put the full live ref and point ID into the tooltip, and the native tooltip renders in a portal attached to the document body. Overflow rules on the inspector therefore could not constrain its content. The repair shows the trial name and step, wraps long authored text and bounds the card against the visible viewport on open and resize. Full IDs remain available under snapshot provenance.

The same screenshot revealed a second error. Opening the single-trial link at step 67 displayed “67 of 67” and disabled forward navigation. The four-trial grid already opened the same selection at step 67 of 73. The interactive reader now requests the complete recorded trajectory when the selected point is its ancestor and passes the selected step separately. Opening an unrelated semantic branch retains that branch's own extent. The public point-inspection tool continues to return exactly the requested 67 exchanges. [Initial rollout and browser observations](2026-11-25-native-simulation-timeline-release.md)

The default fix shipped from Git `32a78b9b` and serves native revision `d3ae442b097f827b72d3149ac379e19a646d559f2cb3c84ada90fdc762e54815`. Development shipped from `5cc548ec` and serves `4c3fed3eef258efac535363b255d3e808e17723834cc6185b60ac8da8274929b`. Both caller probes fetched identical 450,421-byte app resources. The focused UI suites passed 145 and 146 tests respectively, and the Rust libraries passed 180 and 186. [Build, deployment and caller evidence](2026-11-25-native-simulation-timeline-release.md)

In signed-in Chrome, GPT-6 Astra opened the original single-trial link at step 67 and hovered step 72 on trial 0003. The card contained two lines, “trial-0003” and “Step 72”. It measured 88.63 × 59.59 CSS pixels in both a 1728 × 941 viewport and a 390 × 844 viewport. In each, its text fit horizontally and all four edges stayed inside the viewport. GPT-6 Luna also hovered the selected exchange at 420 × 700 and clicked **Next** and **End**, reaching the recorded points at 68 and 73. These checks used the existing report and recording. The locally saved 2888 × 734 Chrome capture is 154,293 bytes, SHA-256 `8808d04a767102d5ebdc0548a699c245b1eb69dad02013d53398736413ec27ee`. The team guide includes the capture. [Open the verified selection](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002&point=run-d6357b2ca6948e2400000000000000e1%3A67)
