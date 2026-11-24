# Finding both teams’ simulation definitions through Veoveo

Two signed-in Computers independently discovered Bioma’s project and Alex’s fork using the deployed Repo MCP server. Both saw the two arena scenarios, four locomotion scenarios and three training scenarios on each project’s `paired-trial-starts` branch. Each found `missions/tag/ontologies/tag.rhai`. The checks used the current callers’ grants and required no catalog of simulation projects.

| Caller | Bioma’s branch and files | Alex’s branch and files |
| --- | ---: | ---: |
| Rozgo | 3,690 ms | 2,336 ms |
| Alex | 3,400 ms | 2,361 ms |

GPT-6 Astra called `repo__list_files {}` to discover both project repositories, then `repo__activity` for one push on the named branch, followed by `repo__list_files` for `scenarios` and `missions/tag/ontologies`. The Bioma-column measurements include initial repository discovery. Alex’s column reuses that result. The two native accounts had opposite values of `by.yours` for each other’s pushes.

Bioma’s branch tip was `5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2`, with native branch fork point `d93e499607be9124ee7041f0a21f0d916052ba2b3d88dff3d3b697d172d3158b`. Alex’s tip was `018dd3c22710b00546f79f0ba95f81201d07f604e21fe00fbfb997b6e1e94e15`, with fork point `50e378b93959c475c9f55ea636248139a535c53b96b235249803c592a6b1473f` in Alex’s repository. The cross-project relationship comes from Alex’s fixed native link to Bioma’s mission. [Bioma’s ontology](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@5f820816c5875ac6038a7f90dc864f68f5ae95055612bdc8eaa73a46044bd8b2/missions/tag/ontologies/tag.rhai) · [Alex’s strategy](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@018dd3c22710b00546f79f0ba95f81201d07f604e21fe00fbfb997b6e1e94e15/missions/tag/scripts/tag.rhai) · [Per-file and native link readback](2026-11-24-paired-trial-source-pins.md)

The simulation reviewer can use these source relationships when browsing a project before its first run. A report can continue to open its own immutable revision, including after a branch moves. No browser interaction on a new Projects view or completed paired match is established by this source probe.
