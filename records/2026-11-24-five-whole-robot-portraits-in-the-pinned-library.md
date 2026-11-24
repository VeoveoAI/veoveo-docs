# Five whole-robot portraits in the pinned library

On 24 November 2026 both owners’ Computers resolved whole-robot covers for A1, G1, Go2, Go2W and Lite3 in native Repo. The mixed Open Court project also resolved the named Red Go2 and Blue Go2W with their pictures, nine mission rules and the 7,760-byte court. G1 remains a source candidate. The mixed definition is available for inspection. [Open the project in Simulation](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=908d45637de6cad87bc74b762d1ad260eab0b10e25f9632c55be771febef051d&scenario=scenarios%2Ftag-go2-go2w.json)

## Inputs and retained pictures

Bioma published the original PNG bytes into its shared Lore library `11f87ec3020fba766819ac5e44e1f8e8@708bcaab47abe063b5e6de2e7bdae883b325562c9bd21efe9bdd8b09a35e68a9`. Each package’s SOURCE.json records the source, SHA-256 and byte count. Five source pictures total 2,876,915 bytes. A fresh clone verified the 74 original model files and all five new portraits against their manifests. The complete 98-file tree hash is `f0e976caba351fba137105fb501bc212ef56cdb3b9d592a8de82b6231702576d`.

| Robot | Original PNG bytes | First Repo thumbnail, WebP bytes | Thumbnail SHA-256 | Original |
|---|---:|---:|---|---|
| a1 | 469,948 | 12,914 | `b6e9542b0e1f437c8e397dcd920de3bd4b760a2861f0c7b84e778ca0b04a27a0` | [Upstream PNG](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/docs/imgs/unitree_a1.png) |
| g1 | 942,323 | 10,660 | `88e48c6fcfc00e055801d098de51b4edd46fe7e9e955064cca014880290022b5` | [Upstream PNG](https://github.com/unitreerobotics/unitree_ros/blob/157ff950351e5f535e03c5d85a16b7d594b3dbcc/robots/g1_description/images/g1_29dof.png) |
| go2 | 465,265 | 12,750 | `9db29836be7be54e4dd0eea6e363b253168ecb4b62f1a2e0838f0d401bed2fcc` | [Upstream PNG](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/docs/imgs/unitree_go2.png) |
| go2w | 524,676 | 13,042 | `3e80865b2b049dc5480c4e235fe9d433201d07f9acb51391e91a536ef1d6a7df` | [Upstream PNG](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/docs/imgs/unitree_go2w.png) |
| lite3 | 474,703 | 13,240 | `b5c53d8512904f2141c4040380472ef0ee7ae9591a229ebb97886508f6dd7240` | [Upstream PNG](https://github.com/fan-ziqi/robot_lab/blob/26acb225aad129e222da7a34ba11f39e29b73e39/docs/imgs/deeprobotics_lite3.png) |

## Native checks

The coordinator used each person’s own Computer to call `repo__browse` on the two vendor folders at the frozen library revision and `sim__inspect_assets` on the mixed project. Repo returned each portrait as the first cover for its robot. Every thumbnail digest matched across owners. The two folder reads took 843 and 595 ms for Rozgo and 859 and 592 ms for Alex. Before publication, the G1 cover was a head mesh, the Lite3 cover a hip, and Go2 and Go2W covers were their base meshes.

The first portrait revision `7b79b92e1403b09fc3b0046249fda4cff2670099412184876b6294042641ab63` was visible in Repo. Simulation omitted the verified display names and robot previews because each package contained an undeclared PNG. The fix added the portrait to the owning model manifest. The five manifests are the only modified files between the intermediate and corrected libraries. The project link check was also corrected to read Lore’s native `entry.link` field before publishing the project pin.

Bioma’s `go2-go2w-open-court` branch now points to `908d45637de6cad87bc74b762d1ad260eab0b10e25f9632c55be771febef051d` in `fe56854e227c8a2d4c0f3c98d24cda59`. Its scenario hash remained `d44b367c9f3f975276560c808dde2b8932c3d3220afad070043849ecfb72ba60`. Both Computers received both previews and zero notices. The calls took 27.021 and 27.481 seconds. Red selected robot hash `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`, Blue `f14b0b534ac101b30f6ea6f193bf7bff8dfd471d8ba4e112c1d6d2eb2ef07d72`.

This check exercises the hosted services under both grants. The Simulation link into Repo still needs a deployed Files entry and a signed-in browser check. The paired match already available for playback uses two Go2 robots. [Open Court recording](https://sim.apps.veoveo.bioma.ai/review/01a20be0-498b-74d1-96b0-dbac9afe2bcc?view=trials&trial=trial-0002)
