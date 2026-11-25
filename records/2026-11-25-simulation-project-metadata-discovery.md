# Discovering simulation projects by repository metadata

The Projects screen listed every repository visible to the caller. On Alex’s `proximity-tag-check` branch it then reported that there were no Rhai simulations. These were two separate issues. Repository discovery did not test project membership, and the selected branch stored its scenario entry points as JSON even though its mission logic was already Rhai.

## Installed project inventory

The repository owners set the native text key `veoveo.sim.project` to the exact string `true`. Before and after reads ran as the corresponding owners. All three reads after the writes returned native type `string` and value `true`.

| Repository | Initial default revision | Authored scenario entries on that revision |
| --- | --- | --- |
| `bioma-robot-wars` | `eaea6ed0fa6c26cfcb566bbf77dc331f7eeb06661e54a675c08ae7483cdd61c3` | 17 Rhai |
| `bioma-sim-inspection` | `4be45291c3dc0c03ebeed939db671e7e3e5dcf55b2ef90655ac89dbd5b868f5d` | 1 Rhai |
| `alex-robot-wars` | `d917b5abd7dd5ca66a8d5a98372d0064c4914ac740f73f36072938c5936b7eed` | 9 JSON, spanning locomotion, games and training |

The linked robot and environment library and the simulation server repository had no project marker at inventory time. A repository name, a mission script, or a reference from a simulation grants no discovery membership. A project tag grants no access.

The inventory used the owners’ native repository listings, inspected the scenario files at the recorded heads and read native metadata. Private transcripts are in `.tmp/sim-project-discovery/logs/` under the workspace. GPT-6.1 Sol prepared the source changes. GPT-6 Luna took the inventory and ran the repository operations. GPT-6 Astra reviewed the protocol, the project membership rule and the public scope.

## Checking the recipe conversion

Alex’s two tag recipes omitted trial seeds and spawn yaw jitter that the corresponding Bioma recipes supply. The conversion used Alex’s original files and preserved those omissions. The native Rhai authoring host evaluated all nine replacements and compared the results with the original JSON values in 19 ms. No training or physics job was necessary for this comparison. The branch-local strategy bytes were different on `main` (SHA-256 `faef880debadf205f6a629b9efeaec26fd2c413fe53c628d661d816b0bca2ca5`) and `proximity-tag-check` (`53999bd3e4c663aed1d6733100c5a8cc380cfb472cb44dc79fb92412c413a015`). Equal recipe outputs do not imply equal mission behavior.

| Published by Alex | New revision | Scope verified through an independent owner checkout |
| --- | --- | --- |
| `main` | `21e878bb09c773b63beff8fd9df8bb65d7230a94750140a86e695dbd7d9f6212` | 142 files. Nine scenario JSON paths removed and nine Rhai paths added. |
| `proximity-tag-check-rhai` | `83fd91b8d8210f5a561b3e5152d3ed9a5a42f37fcdc7c355ce4a5182c09201fc` | 143 files. The same 18 scenario paths changed. A new native branch descends from the original `50e378b93959c475c9f55ea636248139a535c53b96b235249803c592a6b1473f` variation. |

The remote list and branch detail returned conflicting archive indicators for the old variation. Branch detail reported it archived. Using its precise revision as the new branch point preserved its original head, its recorded runs, and the variation’s own strategy. The separate `paired-trial-starts` history remains at its original revision.

## Native repository query

The optional RepositoryList predicate applies exact, case-sensitive native text equality to the caller’s catalog. The server announces support even when no records match. The Hub verifies support and the match on each returned row. This lets an updated client distinguish an empty result from a server that ignored the new request field.

On the code frozen at `59ef0072424d05522e3328cb4937e5a0e5b03312`, three focused server tests passed in 0.01 s and two protocol tests passed in under 0.01 s. They covered the authorized subset, exact value and type, ordinary unfiltered behavior, read failures, and an empty result. Regeneration with protoc 36.2 produced byte-identical tracked bindings. These component checks used test stores. The generic feature branch was published, and GitHub resolved the exact dependency commit by SHA. [Native repository discovery](https://github.com/VeoveoAI/lore/tree/feat/exact-text-repository-discovery)

The generic Hub endpoint at `f6db7052e8080389edef2fce59d47f27b4f6473e` pins that native dependency. The Mac-hosted Docker check ran 559 passing tests in 36.731 s and skipped two. The Linux check finished in 279 s including its build, with 559 passing tests in 36.062 s and two skipped. GitHub resolved the exact Hub feature commit after publication. Public changes contain the metadata protocol, client handling, design and tests. [Caller-authorized Hub query](https://github.com/VeoveoAI/veoveo-hub/tree/fix/caller-repository-text-metadata)

The first image smoke read an outdated config with a `handbook` field. The candidate and the deployed predecessor both validated the current installation config and each returned `ok: 2 profile(s)`. The registry confirmed digest `sha256:9754db5d56ce51e5703dabdae9ad254448fd924f590bdc85d17da48637a39919`. The installation pin traveled to the reference machine in a private Git bundle. Installer apply replaced the Hub sandbox in 19.4 s and the subsequent Hub plan matched 1 of 1 steps.

The native server image built in 264 s. Its verified registry digest was `sha256:690d757a8eb33881be5447db2517f8e6278b8caac1d3dd4e2458b0a6b9b318cb`. Private installation commit `841ea1634174ec1740c23993d8ca34f5581059c0` changed the server image. Installer apply completed in 9.0 s, the server became ready at 1/1, and the following plan matched. Ordinary CLI clients continue to use the existing installation image.

## Simulation service and viewer

The default service and the owner's selected development service had different execution baselines. Each received the same discovery behavior on its own branch. Opening Simulation selects Projects, while a URL carrying a report, trial or history point opens the saved run. The project picker uses the repository's native default branch. The project reader can project the display fields from an older definition without relaxing the parser used to launch a new run.

| Component check | Default service | Owner's development service |
| --- | --- | --- |
| Candidate Git revision | `5b13b062efbe09a5f96ace8c147f2dfd0b0371ea` | `c57c08a73fc3d760425aa7431b9cc59122f4bd14` |
| Published native revision | `519d7e01cc26cc0f0f42a95dd924a36976bca07488b0c18880b4ce5fea9f6222` | `818e12b79f892e33bc4ceb94e1df7afe5e9ead7b60c5e8a2053eaeced794731b` |
| Frozen source files | 89 | 89 |
| UI cases passed with fixture data | 193 | 194 |
| Rust library cases passed | 178 | 184 |
| Game, mission, motion and training integration suites, counts in execution order | 12, 10, 6, 4 | 13, 12, 6, 4 |

Both source trees passed their build checks and Clippy. The two focused read-projection tests per branch also run in the full library suite. Tests caught a real issue where the strict Rhai decoder rejected historical fields during review. The correction explicitly selects the fields needed for inspection. The UI regression suite also covers a delayed response arriving after a change of view. These checks exercised component contracts and fixture inputs. Human-visible and deployed observations are recorded separately.

The first publication attempt stopped before a native write. The packet reader expected the tar root directory name to end in a slash, while Python had normalized the directory name. The repaired reader passed five offline checks, including extraction of both real source archives and rejection of malformed paths. The release source stayed byte-identical. Each owner push then changed eight paths on its own branch and a separate native checkout reproduced all 89 planned files and executable modes.

## Deployed discovery

The owner queried Factory status for `main` and `dev/rozgo/native-rhai-sealed-inference`. Each branch reported matching applied and serving revisions from the table above and a ready sandbox. The check kept both existing routes.

Alex's authenticated `sim__list_projects {}` took 1,051 ms and returned exactly the three project names in the inventory, each with the native default `main`. Two further calls selected Alex's default and the proximity variation. Each returned the expected published revision, eight branch entries and the nine Rhai paths, including `scenarios/tag-pillars.rhai`. Rozgo's initial call returned the generic discovery error in 792 ms. These are results from the installed service under two ordinary caller identities.

Rozgo's service log recorded HTTP 503 on the repository listing. Under the same caller, the Hub catalog listed 37 held repository IDs in 579 ms. Native unfiltered repository listing completed successfully in 85 ms and returned 36. One granted ID was absent. Native repository info on that ID returned code 79, “Not found”, and native repository metadata lookup returned code 89, “Repository not found”. This isolated a reference to a repository that did not exist. The initial native filter turned a missing metadata pointer for any candidate into a stream error. The caller's public diagnostic did not expose the underlying filtered gRPC status.

Native commit `e790106b3ee76b27c370e615535fdc70ee8c1f1e` skips the absent repository at its initial pointer lookup. A missing or malformed metadata blob behind an existing pointer still produces an error. The new regression failed against the previous handler. On the corrected source all four focused repository-list tests passed in 0.01 s, and both protocol tests passed. An initial local Cargo invocation ran from the wrong directory and missed the repository's build flags. Only the runs from inside the corresponding source trees count toward these results. An independent review checked the error classification against the offline server context. All 2,650 Git source entries matched the frozen source manifest. The published change contains generic behavior, synthetic regression cases and documentation. [Native fix on the feature branch](https://github.com/VeoveoAI/lore/commit/e790106b3ee76b27c370e615535fdc70ee8c1f1e)

The successor registry digest was `sha256:a6df51eb5cd6e2548f4430543c90828a64e93a3ef77a4ddbb19a532ee2185492`. Private installation revision `ab875c14948bcd714d47cb5b32a72117ea500c8a` changed only the native server image. Installer step 9 applied one change in 9.0 s. The new pod reported that exact image ID, became ready at 1/1, and the post-apply plan matched.

After this one deployment, Rozgo and Alex both received the same three exact project IDs and names from the live Simulation tool. Rozgo resolved the three selected heads and their 17, one and nine Rhai entry points. Alex resolved all nine on the variation as well. The historical grant, existing repository metadata and both serving branches stayed in place through this retest. [Simulation Projects](https://veoveo.bioma.ai/apps/sim/runs?view=projects) · [Alex's pinned Pillars scenario](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=55a164b326fc0d5b8c26158eb91a863c&revision=83fd91b8d8210f5a561b3e5152d3ed9a5a42f37fcdc7c355ce4a5182c09201fc&scenario=scenarios%2Ftag-pillars.rhai)

Alex's `inspect_scenario` call for the converted proximity Pillars definition took 9,580 ms, identified both Red and Blue and resolved nine governing package files. It returned `launchContractCompatible: false`. The converted historical inputs can be inspected. A new launch under the current contract would require an updated project definition. Alex's separate `inspect_run` call took 1,078 ms and opened historical Bioma report `01a21000-123e-70a2-b3dc-fc5a825d9b79`, SHA-256 `f9686d2d9bc87a5d853f20e287eed44295e519a4125e3d204627b19e2bf77081`. It reported four trials with their original movie and frame-map references. These service reads did not play the films. [Historical four-trial review](https://sim.apps.veoveo.bioma.ai/review/01a21000-123e-70a2-b3dc-fc5a825d9b79?trial=trial-0000&view=trials)

The owner's real Chrome accepted TCP connections on its debugging port. The post-rollout WebSocket connection timed out at 120,003 ms before it returned a target. No new browser screenshot was obtained. The team guide includes a text readout derived from the four successful account and branch probes. A supplementary terminal capture was also refused before a window was created.

Both signed-in callers independently fetched the installed `ui://sim/runs` app resource. Each response contained 442,751 bytes with SHA-256 `6ebe853ec7fd0cf44619ef38de00e2341e1627753356dc3e66d9782814d9b488`. The bytes matched a reconstruction from the serving source, including the comparison script and the history styles and script. This establishes which UI the two callers received; browser rendering and clicks were not measured in this rollout.

## Model-driven qualification

On Alex's Computer, the installed OpenCode client ran `deepinfra/XiaomiMiMo/MiMo-V2.6-Pro`. Its task was to list accessible simulation projects and inspect the pinned proximity scenario through registered tools. The prompt excluded shell access and local qualification files. Session `ses_ded14d15cffehaZnKNzFV9JeTX` took 67.60 s across seven assistant turns and cost $0.01247. The native session export measured 71,637 bytes, SHA-256 `66b85eea43189450dc9bbefdcb1fce57f81e2a45a5be106727680f04704253aa`.

The session made ten read-only calls, one skill call and nine CodeMode executions. It discovered eight OpenCode methods. Its attempts to call `tools.sim.list_projects` and `tools.sim.inspect_scenario` returned “Unknown tool”. Resource discovery also found no registered `sim` server. The model-driven workflow therefore failed at tool discovery, before it could inspect a scenario. The two authenticated service probes above used a separate client and succeeded. No simulation was launched by the model.

After the session export, the operator confirmed there were no active sessions and restored Alex's OpenCode service to its previous stopped state. The stop command exited 0 and the subsequent status read returned `stopped`.
