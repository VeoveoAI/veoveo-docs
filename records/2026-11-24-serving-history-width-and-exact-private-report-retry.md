# The released graph scrolls locally and private report retry preserves the selection

The Simulation viewer served native revision `92492c6bb348d254b3251da483fdfddf8d91bbe5141e01f934c5b88da3b5d500` from Git `dfb7698cfc3bd18b6c825128021da0e965b98ad4`. GPT-6 Luna verified 87/87 files, 147 UI tests, 156 Rust library tests, the native game/mission/motion/training suites (12/10/6/3), formatting, build and strict Clippy. The worker remained `0c21495bd75ad66732f1a0c9a58fcfab10865b5cef59abec82bb0c7b64087531`. These checks concern the Simulation release. Viewing the pinned ontology body in the separate content viewer still requires [the Rhai preview correction](2026-11-24-alex-opens-a1-source-and-ontology-preview-fails.md).

GPT-6 Astra opened [Pillars trial 0002](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002&point=run-d6357b2ca6948e2400000000000000f1%3A73) in Rozgo's Chrome and expanded its native tree. The earlier [1,197 CSS-pixel viewport had a 2,151-pixel-wide page](2026-11-24-sibling-click-and-native-tree-width.md). In the serving release, the browser measured:

| Viewport | Document width | Tree client / scroll width | Decision strip client / scroll width | Buttons with horizontal text overflow |
| ---: | ---: | ---: | ---: | ---: |
| 1,197 | 1,197 | 1,141 / 2,123 | 1,141 / 1,141 | 0 |
| 1,728 | 1,728 | 1,444 / 2,123 | 1,444 / 1,444 | 0 |

At the narrow width the graph scrolled 982 CSS pixels while the page's horizontal offset stayed zero. A pointer click on the visible trial-0000 endpoint changed the native point from `…00f1:73` to `…00ed:73` and the trial selector from seed 31415 to seed 17. An initial click on empty space missed the endpoint because DevTools was docked on the left. [Selected sibling](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0000&point=run-d6357b2ca6948e2400000000000000ed%3A73)

Alex opened the private Go2W walking report through Hub with the exact report ID, recorded forward point and derived-run query. The main panel reported that the selected run could not be opened and offered **Retry selected run**. Clicking it returned the same neutral result, left the URL parameters intact and disclosed no private report contents. Alex then selected the shared Lite3 and Go2 match from the list in the same tab. It showed both robots, 0–0, twelve rounds, 4,800 steps and the four-camera action. This demonstrates denied retry and successful navigation to an authorized report. A transient read that succeeds on the same manual retry is a separate case.
