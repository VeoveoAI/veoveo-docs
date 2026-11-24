# Where the Simulation library link opens

On the shared Pillars run, both users received a link labelled “Browse pinned robot and scene library”. The address selected Repo Activity at the immutable library revision. The initial activity request returned zero pushes. Both users could immediately browse the same revision through Repo Files. [Open the Pillars run](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002) · [G1 source at this exact revision](2026-11-24-g1-library-asset-and-portrait.md)

GPT-6 Astra checked each principal and Computer identity, called `sim__inspect_assets` on report `01a20be4-ec5a-7702-86b7-70457da423e0`, trial `trial-0002`, and read `ui://repo/activity`. Both received 93,950 bytes, SHA-256 `fc76f27583fe11dbd6cd78a37725c4c305e4fb8a959a22be94781c500619ccf4`. The link specified repository `11f87ec3020fba766819ac5e44e1f8e8`, branch selector `@821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370` and that same revision. The source target path was the repository root.

The check executed the deployed Repo input handler against the actual link arguments in a JavaScript VM. Its SHA-256 was `5713edeb7e1602310bdb9c219016e7a180cee1b8d1950d1638a4be9780c4833c`. It selected Activity, called its loader once and supplied the immutable revision selector as its branch. A native `repo__activity` request under each corresponding grant returned zero pushes. A native `repo__list_files` call on the same reference returned all four Unitree packages. The whole check took 6.453 seconds for Rozgo and 6.357 seconds for Alex.

| Folder passed to the gallery's own tool, `repo__browse` | Entries returned under both grants | Rozgo | Alex |
| --- | --- | ---: | ---: |
| Repository root | OpenCourt, Pillars, robots, scenes, README.md | 644 ms | 1,455 ms |
| robots/unitree | a1_description, g1_description, go2_description, go2w_description | 477 ms | 482 ms |
| robots/deeprobotics | lite3_description | 501 ms | 486 ms |

The gallery already supplies the required data and respects the exact pin. The missing step is opening its Files view at the selected root or linked subfolder. A deployed click from Simulation into that view still needs qualification.
