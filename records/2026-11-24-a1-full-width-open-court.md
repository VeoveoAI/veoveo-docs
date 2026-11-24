# A1 passed stand, forward and turn, then missed the stop criterion

The checkpoint from the 5,000-update, 4,096-environment learner drove A1 forward 1.215 m in three simulated seconds on the held-out Open Court trial. Its first three motion observations passed. On stop, the controller sustained the required upright, slow motion for its final 77 consecutive physics steps. The Rhai rule requires at least 200. At the run’s 5 ms physics period these are 0.385 s and 1.000 s respectively. The retained result is failed and includes a recording. [Review A1 at the failed stop](https://sim.apps.veoveo.bioma.ai/review/01a20c45-f308-71c1-ac8f-7664a6e1dea3?point=run-a102a6b20279c4f40000000000000007%3A8) · [Training result and checkpoint bytes](2026-11-24-a1-full-width-hosted-checkpoint.md) · [Pinned criteria](https://veoveo.bioma.ai/view/lore/fe56854e227c8a2d4c0f3c98d24cda59/@784c5d2c44332fad75ba6c18edc0e14fc4a09aa4564f4c03876a47441217b344/missions/locomotion/scripts/locomotion.rhai)

GPT-6 Luna used Rozgo’s Computer, scenario `scenarios/locomotion-a1.json` at the pinned revision above, seed 27183, starting heading 90°, and checkpoint `01a20c21-bbc2-76e3-9266-4bc82ccbe9a3` with SHA-256 `68b9ce30e4325a609ad16fe720f657a0f260a94ddbd18bbeb855276e60dc6c57`. An initial Computer helper call misspelled the workspace and failed before dispatch. The corrected call verified Computer identity in 582 ms and serving Sim revision in 486 ms. One native simulation invocation ran, `01a20c44-244d-7912-a785-e63217c28629`. Its caller returned exit 1 after 152.342 s. The tool list independently linked that invocation to failed report `01a20c45-f308-71c1-ac8f-7664a6e1dea3`, created at 06:37:20 UTC with recording available. Downloading the report yielded 103,702 bytes with verified SHA-256 `ddf641ba3bafb922d8ddcad50c2d3a644243bff4851d2c7df795566ba44a5a02`.

GPT-6 Astra opened the report and read each actual Axionomy ancestor under Rozgo’s grant. The observation rates matched the four native exchanges below. Their 143,360-byte snapshot had SHA-256 `f7e18e73c0585ed37f33b390efca40d9bf35156e69076679d3bdc147793d2cca`. Each selected point read took 1.30–1.34 s. This is one held-out seed and one starting heading.

| Command | Axionomy observation | Simulated end time | Measurement |
|---|---|---:|---|
| Stand | `observe/stand/pass` | 5 s | 486 consecutive upright, slow steps |
| Forward | `observe/forward/pass` | 8 s | 1.215 m along the initial heading |
| Turn | `observe/turn/pass` | 10 s | Reached the signed-turn rule |
| Stop | `observe/stop/fail` | 15 s | 77 consecutive upright, slow steps |
