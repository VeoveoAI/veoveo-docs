# Alex's Go2 run in Open Court

Alex ran an ordinary locomotion scenario from Alex's Robot Wars fork. Go2 stood, walked 1.294 m along its starting heading, turned 82.72°, and stopped. All four observed outcomes passed the project's native Rhai criteria. The run took 15 simulated seconds and 146.627 seconds for the hosted tool call. [Hub run](https://veoveo.bioma.ai/apps/sim/runs?report=01a20ae6-9726-7311-94cb-af429a683378)

GPT-6 Astra used Alex's authenticated Computer, verified its principal and Computer ID, called `sim__run`, downloaded and hashed the report, inspected the native history, and downloaded and hashed the MP4 and frame map. The source was fork `55a164b326fc0d5b8c26158eb91a863c` at `d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed`. Its fixed library and upstream-mission links were both present. The request selected `scenarios/locomotion.json` and controller Artifact `01a2007c-8e98-7e70-8987-54a2e077efa4`, SHA-256 `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The Go2 URDF at the library revision has SHA-256 `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`. The project stage has SHA-256 `e0795d5e5e12ddd197d49f53ce633d066275d3c100367be9142cc631af4948d1`. [Selected USD scene](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed/open-court.usda)

| Observation | Duration in physics steps | Measured outcome |
| --- | ---: | --- |
| Stand | 1,000 | 913 steps of upright, slow dwell |
| Walk forward | 600 | 1.293574 m signed travel |
| Turn | 400 | +1.443709 rad signed yaw |
| Stop | 1,000 | 983 steps of upright, slow dwell |

Task and invocation are `01a20ae4-d4a9-7d92-8e4e-93312c3984cb`. The report marked the mission completed with zero incomplete outputs. Factory served native source `eb7befba67445ff6c41e900463c354b9a6574fdde0f5af6cf0f5e09a814348cc` and worker manifest `c5ad3511d3f00922335b257351a12fc2ea11fbe12861a037d2c4672b93fe743d`. [Server source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/c9b557bc61dd0e9b3cda81e24e3d0fd770e80c32)

| Member | Artifact | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Report | `01a20ae6-9726-7311-94cb-af429a683378` | 95,586 | `ee50a61c1852b6dbfd07dba2ebb84ee416e02efd1de36f0617ef5daf02711905` |
| Axionomy snapshot | `01a20ae6-7c6f-7200-b790-32010a04a572` | 143,360 | `647580e59b7010b2e2633cc64858430896d5944c1d6b02773a4cbdda18021df1` |
| Native recording | `01a20ae6-83c2-7303-8d4e-b3cc4c5f3bb7` | 4,151,446 | `54d1c06a40dcfc823ba1718bc4469bf396ad03f46dda03c284bf73e4a0477b20` |
| Frame map | `01a20ae6-93c7-7293-89aa-8ab9461208d4` | 164,327 | `0f112b069c487b88f0ade97437766558971a0bd9c73f8d60d62fa3c99902848f` |

After verifying Rozgo's existing access to the source, Alex granted Rozgo read access to these four members. The four grants took 382, 344, 326 and 312 ms. Through Rozgo's own Computer, `sim__inspect_history` independently projected eight native exchanges in 1.573 s. `sim__inspect_assets` returned the selected Go2, its 4,786-byte preview and Open Court in 3.836 s. Both accounts read identical video and frame-map bytes. The map contains 301 frames. Frame 160 corresponds to physics step 1,600 at 8.00 s on both clocks. The forward observation is native point `run-642de65ddd3dbaf60000000000000003:4`. [Forward observation](https://sim.apps.veoveo.bioma.ai/review/01a20ae6-9726-7311-94cb-af429a683378?point=run-642de65ddd3dbaf60000000000000003%3A4)

Alex's signed-in Chrome displayed the measured four-action summary, then stopped with `routeMap is not defined` and an empty player. At this source revision the direct reviewer failed before attaching the recording or native history. The authorized backend and retained data passed. Browser playback of this specific result requires a deployed fix. The physical trial exercised one Go2 and the locomotion strategy. A two-player game and the game strategy variation need separate measurements.
