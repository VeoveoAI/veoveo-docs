# A1 stood, walked, turned and stopped in Open Court

The A1 controller trained through Veoveo walked 1.197 m and turned 1.485 rad in an ordinary 15-second simulation. At its final stop it maintained the required upright, low-speed posture for 981 consecutive physics steps, or 4.905 s. The mission law requires 200 steps, or 1 s. [Watch the stop and inspect its native exchange](https://sim.apps.veoveo.bioma.ai/review/01a20d4d-fe9f-7862-a09e-bf1daf7177a5?point=run-a52efa888d4de3660000000000000007%3A8) · [Training run and checkpoint](2026-11-24-a1-standing-command-checkpoint.md)

GPT-6 Astra ran the evaluation through Rozgo’s Computer using the installed Hub SDK CLI. A scratch SDK client had first attempted service discovery. OpenShell denied that client’s discovery request before it could submit a Task. The owner-side check found no start receipt and reproduced the denial in read-only preflight. Keeping the existing Computer policy, the installed CLI checked the same Computer and Factory service, verified the parent and weights, and submitted the ordinary `sim__run` request once. Its native call took 152.155 s. The resulting invocation was `01a20d4c-34ba-78d1-abec-6a43287756e9`. Its report is 105,008 bytes, SHA-256 `cda6f2b285e2bfa9a1fe5db14b702631f07e8f0dc7afd6ff0e30879ff9e8e515`.

The parent training report and the evaluation report explicitly identify the same 4,566,597-byte checkpoint, SHA-256 `32c0c0c7887ff544ea713435e0cf14365904e6372ca3f8f9fc258aa1409ab967`. The project revision was `d3d933e3cf01e9bc7a44cfd7358d9842a3e9e0eec73ce8e0b0d5f0a31989e735`, scenario `scenarios/locomotion-a1.json`, runtime digest `090a847655f0d0ea05bd88931cfb653f1d1a08c842b1196f31f110fb88c6f9ad`. The simulation started at heading 0° with seed 17. This is a separate physical evaluation on the composed USD court. It shares its seed number with training.

| Observation | Simulated time | Frame | Native outcome | Measurement |
| --- | ---: | ---: | --- | --- |
| Stand | 5.00 s | 100 | Passed | 932 consecutive upright, slow steps |
| Forward | 8.00 s | 160 | Passed | 1.197 m along the starting heading |
| Turn | 10.00 s | 200 | Passed | 1.485 rad of signed yaw |
| Stop | 15.00 s | 300 | Passed | 981 consecutive upright, slow steps |

Astra downloaded the entire report, recording, native Axionomy store, worker log and frame map through the owner’s grants. The four observation poses exactly matched their respective camera-map positions and quaternions. At each step the corresponding native snapshot point’s last exchange matched the physical outcome. The recording contained 301 frames and reported zero raw-pixel host transfers and no CPU video processing. The owner also read its parent link, the selected USD stage preview and all ten governing source files. The original library revision used by this run has no whole-robot cover. Its camera remains accessible.

| Member | Artifact | Downloaded bytes | SHA-256 |
| --- | --- | ---: | --- |
| frameTimeMap | `01a20d4d-fb72-7540-a3be-f15bff4e24db` | 164,863 | `4de560e8aeb27c4e0f4896b219e09d10fdffbd4c78517b66f102ca43d2a9ebad` |
| semanticSnapshot | `01a20d4d-e72d-7261-80eb-90769b8e4e90` | 143,360 | `838192dd6cec2f492c8504eed23dba974e85120e2d4a003462619e92f6dc47dc` |
| video | `01a20d4d-ed9f-7022-8ccc-826f2c86d424` | 3,566,860 | `184162607b91078e43a2851981d8c679fce776c666140d57ee82c3dae343c2b8` |
| workerLog | `01a20d4d-eaaa-7751-8e6a-9710cd904e9d` | 16,357 | `2f2bfa0bd17ef08963cef78933686ab9c8305a060f277b5b19ad4cc2d03aaca6` |

The previous controller stopped for 77 steps on the quarter-turn scenario. That run used seed 27183, a 90° starting heading and a different worker image. Both reports identify the same URDF, scene and mission manifest. A causal comparison of the two training choices requires matched evaluation inputs. [Previous stop](2026-11-24-a1-full-width-open-court.md)

## Testing the original quarter-turn scenario

The first pass used the training project’s locomotion definition. To check the earlier failure on its own terms, Astra launched the new weights on the previous run’s **exact project and scenario** through the same installed CLI. Project `784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344` pins locomotion scenario SHA-256 `4be1b050535b8686735cc7fe1f953411a90acf3f98c3eb5b3770c017fb2946b9`, seed 27183 and heading 90°. The initial checkpoint selection and new worker image stayed fixed across the two new evaluations. The ordinary Task completed in 153.090 s. Invocation `01a20d51-8520-7bd3-8d19-c7c89b0ecffa` produced a 103,947-byte report, SHA-256 `1d70c823feb088f128fd78030230a78c26fb38cd6bbd37e767638d4754a8820b`. [Review the quarter-turn result](https://sim.apps.veoveo.bioma.ai/review/01a20d53-568d-74a1-acac-7e6eb5305df7?point=run-06a18edd202b65a00000000000000007%3A8) · [Compare the stops at the same seed and heading](https://sim.apps.veoveo.bioma.ai/review/01a20d53-568d-74a1-acac-7e6eb5305df7?compare=01a20c45-f308-71c1-ac8f-7664a6e1dea3&point=run-06a18edd202b65a00000000000000007%3A8&comparePoint=run-a102a6b20279c4f40000000000000007%3A8)

The robot completed all four observations. It stood for 932 consecutive slow, upright steps, moved forward 1.19656 m, turned 1.47204 rad and stopped for 981 consecutive qualifying steps. All four camera-map poses and all four native exchanges matched their physical observations. The film contained 301 frames with no raw-pixel host transfers or CPU video processing. The previous run’s controller and worker image both differ, so these runs establish fitness under their recorded conditions. Attribution to a single training change remains open.

| Quarter-turn member | Artifact | Downloaded bytes | SHA-256 |
| --- | --- | ---: | --- |
| frameTimeMap | `01a20d53-523b-7133-95d5-e53a5db66d08` | 164,163 | `4a9e97daa53d69ef0268fc2d97a695be83ca1a6222f17af2596a647f69f4c110` |
| semanticSnapshot | `01a20d53-3c10-7d23-abe3-eb59b986edbb` | 143,360 | `64273a4788e7070fef7b8129f0a1d695514fb234c7413f64ac1d5a7c751daa91` |
| video | `01a20d53-4258-7153-8463-0ba00f69481a` | 3,653,732 | `c6c54e60a1e582ad0d3c09f1ea1522b20d9b3dabdc3f86c70b80fa8067965dfb` |
| workerLog | `01a20d53-3f9a-7773-bf12-b671596223b8` | 16,361 | `e0e1918a66154d96c8b2066f682d347c1297038786231782b623feb9078fbc40` |

Both new children name the same training report and digest. The owner can open the parent from the child through Simulation. At the time of the check, inspecting the parent exposed zero related-run links. The owner’s native Artifact record for the first child lists the parent in its derivation. Alex’s separate Computer could read neither private run.
