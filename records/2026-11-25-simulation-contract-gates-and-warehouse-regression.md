# Simulation contract build and first hosted Warehouse regression

Bioma’s Warehouse inspection reached station A at step 1,296, B at 2,804 and dock at 4,780 on the new runtime. The three leg lengths were 1,296, 1,508 and 1,976 steps. These match the original filmed mission. GPT-6 Luna submitted the ordinary Task through Bioma’s Computer with the existing Go2 checkpoint `01a2007c-8e98-7e70-8987-54a2e077efa4`. The invocation took 117.972 s. The dispatch and initial report verification script took 129.261 s. [Hosted run](https://sim.apps.veoveo.bioma.ai/review/01a2107a-736c-75f3-9623-8fdb60f814f0) · [Original Warehouse run and checkpoint provenance](2026-11-25-simulation-baseline-source-and-go2-controller.md)

## What ran

| Input or product | Recorded identity |
| --- | --- |
| Service repository and development branch | `c5115e2706a42636c7bf5461be4d9b20`, `dev/rozgo/native-rhai-sealed-inference` |
| Served Lore revision and matching Git | `6b1f7a627260f0fa1668801be68a51ee70a8a19849960dfdee8c9abdf8c33bda`, `ee6d71154884259268e09e2c2ab655a5ae8cdfdc` |
| Runtime manifest | `sha256:f39008cef2dceab4144381d6bca9be327e59fc65538d81c9f3fe1d04e7b4e203` |
| Project and scenario | `c73f861c4f9c928fb9d7a53eaa5d9f20@82c61f5b4a08ec8b367dd7d4d3c1c5f2ac028e46d906597fed0e3b454ab94e1b`, `scenarios/go2-inspection.rhai` |
| Pinned library | `11f87ec3020fba766819ac5e44e1f8e8@b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e` |
| Checkpoint and Rhai interface SHA-256 | `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`, `ea487de823a5dd8ed978c1be9d8f8fc07376e1a227bfe05159998b197a2ecba7` |
| Invocation | `01a21078-d73a-78c2-85a4-732b38aa136d` |
| Report Artifact | `01a2107a-736c-75f3-9623-8fdb60f814f0`, 36,893 bytes, SHA-256 `a36a1c21bd5b0738e216d7597eade4e445f7d068c57899641f12dc22d8259185` |
| Final native history point | `run-df2b450ac5a022a40000000000000005:6` |
| Original recording | `01a2107a-5328-7510-a529-a29421cced7a`, 6,674,928 bytes |

Luna published the service source through the existing native development branch, cloned it back and compared all 89 file contents and executable flags. Under each owner’s route, Factory reported a ready sandbox and matching applied and serving revisions. The first publication attempt stopped on a stale expected branch head, before pushing. The next attempt used the observed parent `abf9bd0fd0b576e21fae7740a02408ecceb63042820a7b8fb74d86a946e9c911`. A read of the Warehouse scenario succeeded with its plain 64-hex Lore revision. The first run request used the same bare value and returned an error. The verified invocation used `@` followed by the exact revision for the `sim__run` selector. [Service source that ran](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/ee6d71154884259268e09e2c2ab655a5ae8cdfdc)

## Independent controls and the shared viewer

GPT-6.1 Sol implemented the controller binding and project-authored event changes. GPT-6 Astra integrated the release and checked the source identities. Luna compiled the producer-derived Go2 Rhai companion with the frozen Rust reader. The resulting projection has SHA-256 `418693ecb09bbf70224212dd8df8fdf8a3dbef123353a387138c50b8a94e0066`. A separate run inside the published worker matched the native policy interface, the 12 ordered Go2 joints and the joint-position action group. The native comparison took seven seconds and constructed zero physics environments. The recorded Warehouse invocation above supplies the independent physics measurement. [Worker, image and producer sources](2026-11-25-survey-controller-and-worker-image.md)

The combined service at Git `413e3747db47c5aaf7f4235f0e174c223312116e` retains the project’s actual exchange and point, the actor slot when present and the measured step boundary used by the original camera. The Warehouse source supplies its own request, observation and lifecycle callbacks. The combined full UI suite passed 185 tests in 648 ms. The Rust library passed 176 tests in 4.41 s, followed by 13 paired, 12 waypoint, six body-motion and four training-package fixture tests. The fixtures use synthetic measured inputs. Formatting, type checking, compilation and Clippy also passed. [Combined service source](https://github.com/VeoveoAI/veoveo-mcp-sim/tree/413e3747db47c5aaf7f4235f0e174c223312116e)

The first gate omitted the frozen controller companion’s environment variable. Subsequent Clippy runs exposed an oversized inline `WorldSpec` variant and three redundant test conversions. Sol boxed the world value and removed the conversions. A new synthetic paired test then used a hyphen in a Rhai variable and, on the first correction, an underscore in an Axionomy asset path. The final test uses the project-owned word `traverse`, which is valid in both grammars. It verifies a decision name outside the prior Rust enumeration. The combined service’s deployed playback and two-team runs require their own records.
