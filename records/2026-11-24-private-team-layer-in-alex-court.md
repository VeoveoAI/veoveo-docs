# Alex’s Open Court variation links a private team layer

Alex's Computer published a visual marking in the separately owned Lore repository `alex-robot-wars-overlays`. The project branch `private-court-markings` composes that layer over Alex's existing Open Court. A fresh clone from Alex verified both native links and the actual layer bytes. Rozgo can inspect the project and its governing rules. Direct access to the private contributor was refused through both Repo and USD. [Team scenario](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@78b56fb7ccb4a6b24b7536859d10a258187f4a278a9d54191ab20faa4a01c148/scenarios/tag-open-court-team.json) · [Composed root](https://veoveo.bioma.ai/view/lore/55a164b326fc0d5b8c26158eb91a863c/@78b56fb7ccb4a6b24b7536859d10a258187f4a278a9d54191ab20faa4a01c148/open-court-team.usda)

GPT-6 Astra drove each person's native Computer. Before publishing, Alex checked the current project ACL, confirmed there was no separately named Robot Wars overlay repository and verified that the newly created repository named only Alex as owner. The parent project already gave Rozgo reader access. The branch starts from Alex's scored Open Court revision `ed643d002ce103a1044676a4804d82c32c462b91a437c491ec1e2615a90f6eaf`. The new scenario differs from `scenarios/tag-open-court.json` only in its selected USD root. The visual layer adds a court stripe without collision properties.

| Verified selection | Source identity |
|---|---|
| Alex project and branch result | `55a164b326fc0d5b8c26158eb91a863c@78b56fb7ccb4a6b24b7536859d10a258187f4a278a9d54191ab20faa4a01c148` |
| Existing `library` link, pinned | `11f87ec3020fba766819ac5e44e1f8e8@821b3936841ebb632ec7deb9c288c8ef3efac568b16516d22501813e9cb52370` |
| New `team-layer` link, pinned | `6b2c9d988aad5ef72b0af208da4388df@83a542d0c0ffba82122558f32cc3d470ce8781a9f3b77cdad1b470a46fc48dae` |
| New USD root | 159 bytes, SHA-256 `c7c1185c8a9c0c3a487445e4b53a475f568c4f5221d15a9af07ff4a25efecaff` |
| Private visual layer | 460 bytes, SHA-256 `4ebfec62ba96b89a61f37bf7614f9d2187cf1a0e0519a2cf71a78decf35d4a30` |
| Shared Open Court geometry | 3,748 bytes, SHA-256 `af43dc8cf25675469ffbd2e823f0ec1814d600b3db481e68cb303926479caf8b` |

After the native push, the first diagnostic script exited with status 1 without recording its final verification. A retry reported that the branch already existed. A separate read-only clone of that branch located the persisted revision. A second fresh clone by exact revision verified the two link IDs, their target revisions, fixed tracking state, scenario difference and seven file digests.

| Current native call | Alex | Rozgo |
|---|---|---|
| Repo lists `team-layer` on the project | Link, 479 ms | Link, 491 ms |
| Repo lists the private repository's contents | Returned the USD file, 512 ms | Refused, 480 ms |
| USD inspects private file directly | Read 460 bytes, 628 ms | Refused, 561 ms |
| Simulation inspects the scenario | Returned the correct root SHA and nine governing files in 13.672 s | Returned the same public scenario information in 13.703 s |
| USD inspects the project stage | Three project layers and two missing linked layers in 815 ms | Same partial result in 774 ms |

The deployed thumbnail tool returned no image for either caller before the rollout. Its post-rollout acceptance requires a complete picture for Alex, followed by a check that Rozgo cannot receive the picture cached under Alex's access. The project and library ACLs used by existing matches stayed in place.

Source review found a second integration issue. The current Sim input reader collects project-owned files and explicitly walks the `library` mount. It omits the additional `team-layer` mount. The private worker uses OpenUSD's dependency computation and rejects an unresolved required layer. The executed native calls above were read-only; neither person launched physics for this variation. Acceptance requires Alex's actual run to freeze the additional contribution under its own revision, and the caller without access to be refused before dispatch. [Simulation admission source](https://github.com/VeoveoAI/veoveo-mcp-sim/blob/5270fe96a8e181b2f84f5dc1be4cc0e47aaec0e5/crates/veoveo-mcp-sim/src/admission.rs) · [Two-account shared-arena controls](2026-11-24-two-account-composed-arena-baseline.md)
