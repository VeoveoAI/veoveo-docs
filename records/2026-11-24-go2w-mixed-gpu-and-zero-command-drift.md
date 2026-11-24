# Go2W moves forward on a zero command in both the mixed and solo trials

The RTX 4090 ran Go2 and Go2W together in four simultaneous Open Court worlds. Each Go2W used its own 16-action, 57-observation policy, including the wheel-velocity actions. Each Go2 used a 12-action, 45-observation policy. Both responded when commanded to advance. Go2W also traveled about 0.287 m in three seconds on a zero command, exceeding the component check’s 0.12 m limit. The mixed component failed four of sixteen measurements. All four failures belonged to Go2W on a zero command. [Authored scenario and exact model identities](2026-11-24-go2-and-go2w-in-open-court.md)

GPT-6 Luna verified the 40-file candidate, passed 61 CPU tests, then mounted it read-only over the sealed runtime image `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`. Newton MuJoCo Warp advanced four worlds at 5 ms with policy decimation four. Red was Go2 and Blue was Go2W throughout. The second command phase changed which robots received motion commands. Swapping the chassis assigned to Red and Blue requires a separate check. With Go2W advancing for three seconds, measured horizontal travel ranged from 0.802 to 0.808 m. No hosted Task was created by this component test.

| Three-second interval | Partner command | Go2W horizontal travel on zero command |
|---|---|---:|
| First, seed 17 | Advance | 0.287216 m |
| First, seed 16180 | Hold | 0.287185 m |
| Exchanged commands, seed 27183 | Advance | 0.287923 m |
| Exchanged commands, seed 16180 | Hold | 0.287473 m |

To check whether a second robot was necessary for the observed drift, GPT-6 Astra independently opened the earlier single-Go2W report with the same actor digest and downloaded its frame map through Rozgo’s grant. In the last three seconds of the initial stand, Go2W traveled **0.288367 m** horizontally. In the last three seconds of stop after turning, it traveled **0.280185 m**. The single-robot mission’s sustained slow-motion criterion passed. The mixed check measures total travel over a zero-command interval. The solo comparison establishes that this behavior also occurs in isolation. The cause within the policy or model remains unmeasured. [Open the recorded solo stop](https://sim.apps.veoveo.bioma.ai/review/01a20bc4-6f7e-79c1-95f4-faf883b30b77?point=run-22d5bfd0ef8fb1e40000000000000007%3A8)

The component report was 116,447 bytes with SHA-256 `20fcf07d60cdde9799e35f08cf40d0945a66715412ec2a3ddf30c4d7ed807bd1` and worker exit 1. Each 1280 × 720 H.264 recording contained 301 frames at 20 fps through step 3,000. Luna verified each by NVIDIA hardware decode to CUDA surfaces. In seed order, the MP4 files measured 3,186,093, 3,205,651, 3,380,133 and 2,946,695 bytes. Full recordings and maps remain in the component evidence directory on the reference box at `~/k3s-builds/robot-wars-20261123/mixed-native-component/go2-go2w.Soa8TO/job/results`. Qualification still needs a passing controller and the other chassis assignment before claiming a mixed hosted game.
