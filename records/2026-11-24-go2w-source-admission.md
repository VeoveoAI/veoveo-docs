# Go2W training stopped during source admission

Rozgo’s Computer submitted the pinned Go2W training scenario twice. Both requests stopped while Simulation was reading a Lore file for the caller. Neither created a Task or started a learner. There is no Go2W training report, optimizer update or checkpoint from these attempts. [Requested scenario](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2/scenarios/train-go2w.json)

GPT-6 Luna used the owner's ordinary Computer, verified the caller and serving Simulation revision, then called `sim__run`. Both requests pinned project `5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2`, scenario `scenarios/train-go2w.json`, seed 17, 512 environments and 5,000 updates. Factory served `cc7ebfa170fc30895c584956d493a7a0f02a4baed9e3003b123b7db8aab2a69b`. The Go2W recipe was 246 bytes with SHA-256 `02d4bf4402bf08e1b0a8990ce912c80a71b265f662d3ab1f0cdc5fdbd72db6fe`.

| Attempt | Service initialization UTC | Logged file failure UTC | Time between those log entries | Client outcome |
| --- | --- | --- | ---: | --- |
| First | 03:29:44.588 | 03:30:48.090 | 63.502 s | JSON-RPC −32603 |
| Second | 03:34:59.294 | 03:36:06.155 | 66.861 s | JSON-RPC −32603 after 68.319 s in the CLI |

Both service logs recorded `phase=file` and `http_status=None`. Source inspection shows that the same diagnostic covers both acquiring the caller-bound bearer and sending the HTTP request before receiving response headers. The request binding has a maximum lifetime of 60 seconds. The timing makes expiry plausible. The recorded fields cannot establish whether credential acquisition or HTTP transport failed. The handler creates the durable Task only after this source read succeeds. [Simulation reader and request handler](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/b5d8574d7b22bfffc24603775b95ced734fdccc0/crates/veoveo-mcp-sim/src)

## What training actually needs to read

GPT-6 Astra prepared a read-only comparison. Luna ran it through Rozgo’s Computer. It called `sim__inspect_run` on the earlier successful Lite3 training report, then cloned Bioma's proposed Go2W revision under the owner's current Lore authority. It verified the clone's immutable revision and compared the prior input addresses and digests with the new checkout. A second scan counted every file in the current Go2W robot and training package directories, including any path absent from the old report. [Earlier hosted learner](https://sim.apps.veoveo.bioma.ai/review/01a20b5c-8b1b-7862-af51-fc3b07509c1e)

| Scope, grouped for the Go2W scenario | Files in prior admission | Bytes |
| --- | ---: | ---: |
| Selected scenario | 1 | 246 |
| Selected training mission package | 9 | 5,270 |
| Complete Go2W model directory | 12 | 29,922,551 |
| Other shared library content | 80 | 61,051,164 |
| Other project content | 31 | 23,619 |
| Total | 133 | 91,002,850 |

All 22 selected paths and their bytes matched at the two revisions. The independent scan of the newer selected directories found the same 22 files, totaling 29,928,067 bytes. Of the 133 files in the prior report, 123 had identical bytes at the newer revision. The ten differences were README or tag mission files. The previous admission included 111 files and 61,074,783 bytes outside the Go2W selection. These are measurements of the older retained input list and the newer pinned checkout. The failed requests did not record which or how many files they had downloaded.

The existing reader fetches project and library file bodies in sorted order before parsing the selected training scenario. The Task reads them again under its caller's authority before executing. The approved training change keeps both authorization checks and stages the scenario, its complete Rhai package and the robot's complete source package in each phase. The acceptance test is a real Go2W Task that reaches the learner on the new service. A passing controller requires a subsequent independent locomotion simulation.
