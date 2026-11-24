# The original scoring court can be compared on the current worker

Rozgo’s Computer opened the historical scoring report and the independent Go2 walking report, then inspected the ordinary Open Court scenario in the walking project. For each participant, the selected URDF, USD root, scenario and all nine governing source files had the same SHA-256 digests as the historical report’s frozen files. The newer walking report passed stand, forward, turn and stop using the Go2 checkpoint intended for the camera check. A subsequent hosted simulation is needed to observe which scores appear in the newer worker’s films. [Historical scoring run](https://sim.apps.veoveo.bioma.ai/review/01a20be0-498b-74d1-96b0-dbac9afe2bcc?trial=trial-0002) · [Go2 walking evaluation](https://sim.apps.veoveo.bioma.ai/review/01a20dce-f79e-70d0-b21a-16f7ce1fc07c)

| Identity | Measured input |
| --- | --- |
| Historical report | `01a20be0-498b-74d1-96b0-dbac9afe2bcc`, SHA-256 `a87b633efe5a01f11eb2161f180cfba8fe5b786befbef8fd33f6b4e30f160054`, 135 frozen files |
| Project used for the source check | `fe56854e227c8a2d4c0f3c98d24cda59@16151dae236bbcf9d463d208f08c22a8eabec0fba65e25df31c0a18e01e7dd2e` |
| Scenario | `scenarios/tag-open-court.json`, SHA-256 `9d3bf0aa83f2821c1740128b08d6eb1934da8b9c30b6280def514289eeccd93d` |
| USD root | `open-court.usda`, SHA-256 `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1` |
| Go2 URDF in both role selections | `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3` |
| Walking report | `01a20dce-f79e-70d0-b21a-16f7ce1fc07c`, checkpoint SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0` |
| Walking worker | `sha256:0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531` |

GPT-6 Astra checked the Computer identity, used `sim__inspect_run` twice and inspected the newer scenario with `sim__inspect_scenario`. The newer project-source read took 13.676 s. Two earlier attempts to inspect the *historical* scenario returned CLI exit 1. The available diagnostic did not identify the cause. The working comparison uses the historical report’s frozen identities directly. The older project revision is `151d44f5f1e70b9a6f55d417d32a1949691bddbf12dc6c59d6d49126ff283e06`. The two project and worker revisions differ. Equality here covers the named files only. The composed stage contributors and every execution input must be checked at launch. This was a read-only qualification with no GPU job submitted.
