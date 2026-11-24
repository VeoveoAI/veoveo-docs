# Native history results open their selected trial on the reference installation

The deployed Simulation App can now take a Pillars history result for trial 2, preserve its native point, and identify its recording under the current caller’s grant. Rozgo and Alex can watch that trial. Selecting the trial 0 sibling opens its own history. Only Alex can read its recording. Separately, a plain click on the run-list row still selects trial 0 for both people. [Open the shared trial at its native point](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002&point=run-d6357b2ca6948e2400000000000000f1%3A73)

## Release

GPT-6.1 Sol integrated the result-selection change with the new private worker contract in Git `09c35db9f7b3c7036a70e1ec6c66c80794c919e4`. GPT-6 Luna verified the 85-file manifest `60189bb0736d086df58f14f316c0c302f4973f9ccd8a1e9c20a02072dc861c6b` before and after the build. The combined release passed the TypeScript check, UI build, 93 Node tests, 125 Rust library tests, 10 mission, 6 motion, 3 training and 10 game cases, formatting, feature compilation and Clippy. Factory deployment `01a2008c-04a9-7c70-831f-e06e1eef9b35` applied and served native Lore revision `756ea5b543d0e4cfc02a44ae2aa04e1cc3965f6b2765bb5c9aa6afa96a341e0d` with its sandbox ready. A fresh native clone verified all 16 changed source paths. The release archive was 144,718 bytes, SHA-256 `ee9e71013b08a6e5e16c1f9ec58dd63a15838101903dcaffc0c9b2c56bfcef61`. [Serving source](https://github.com/VeoveoAI/veoveo-mcp-sim/commit/09c35db9f7b3c7036a70e1ec6c66c80794c919e4) · [Sealed worker camera and history qualification](2026-11-24-sealed-worker-recordings-and-native-decisions.md)

## MCP entry and media access

Luna ran the coordinator’s read-only checks through each person’s own Computer. The checks verified principal and Computer, retrieved the actual Pillars report `01a20be4-ec5a-7702-86b7-70457da423e0`, read native history at two sibling heads and an intermediate ancestor, inspected each selection’s assets, and read `ui://sim/runs`. The native snapshot Artifact was `01a20be4-8d7b-7fe3-8113-6bea0147e288`, SHA-256 `6a2fd93efc38882f93e7ba808a28af57475eea0f99ecf88c6521846a425a3d2f`. Each served App had 412,193 bytes and SHA-256 `ea0036423f2dd3cdd913e1994439ddfdf161533009960ab31046a4aff72371ac`. GPT-6 Astra also reconstructed the release document from its four frozen input files and matched that digest.

The checks ran the served JavaScript selection functions in a VM against those actual tool results. Their combined SHA-256 was `b795109c1b6bfa30d7a757e9928117d330b69f456d771f78abcff332182ddce3`. A history result on its own and the same result after tool input selected the correct trial and point. Both orders of result handling around initialization retained the selected sibling. The asset result by itself carried its typed report identity. The absolute ancestor `run-d6357b2ca6948e2400000000000000f0:72` was flagged for native branch resolution before attaching a film. These checks cover the native responses and the App state they select. Browser rendering and four simultaneous players remain a separate check.

| Caller | Trial 2 + camera | Sibling trial 0 + camera | History checks |
|---|---|---|---:|
| Rozgo | `run-d6357b2ca6948e2400000000000000f1:73`, readable | `run-d6357b2ca6948e2400000000000000ed:73`, camera withheld | 15.620 s |
| Alex | Same, readable | Same, readable | 15.654 s |

## What opening the report row does

Both accounts found the report on their first native `sim__list_runs` page. Both saw the recording-available flag. The listing returned no preferred trial. Running the serving App’s ordinary row-opening logic and then using `sim__inspect_assets` for the resulting selection demonstrated a visible access mismatch. The check was repeated after both Computers could read the release. During rollout, one earlier attempt received CLI exit 1 before reading the list.

| Caller | Candidate reports on page | List time | Default trial and media | Explicit trial 2 | Two asset checks |
|---|---:|---:|---|---|---:|
| Rozgo | 30 | 3.227 s | Trial 0, camera withheld | Readable | 8.476 s |
| Alex | 9 | 1.829 s | Trial 0, readable | Readable | 8.356 s |

The exact row-opening code hash was `3470125833eaeda6fd5d487f4b4c55016881d06b354bb01cf7b1de4860c36583`. An ordinary row that advertises a film should select the readable trial its own list check found. Explicit native point and trial selections must retain their own media access. That list change still needs deployment and verification.

The preceding portrait record names the asset inspector in its tool trace for the mixed source. The command used for the project definition was `sim__inspect_scenario`. Repo used `repo__browse`, and the saved report media checks here used `sim__inspect_assets`. [Mixed project and its five library pictures](2026-11-24-five-whole-robot-portraits-in-the-pinned-library.md)
