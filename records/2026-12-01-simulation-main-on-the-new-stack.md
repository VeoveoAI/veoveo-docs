# Simulation serves its main on the new stack

2026-12-01 (UTC), following the
[child-Task and n8n deployment](2026-11-30-child-task-delegation-and-n8n-bridge.md), which left Simulation's main
undeployed.

- Simulation's Lore main holds exactly the tree of GitHub `f6d9149`, the main that pins core `d8b0e6f`, the SDK
  `2ae51d8`, Artifact `71f6b56`, Repo `003f1f5`, Thumb `1f67d5b`, USD `fdb678e` and `url` 2.5.9: all 94 files match by
  Git blob hash. It was published after that commit reached GitHub, not by this session, whose own publication
  attempt stopped at its checksum check and changed nothing.
- The factory serves it as `5085ca99` (applied and serving, sandbox ready, no restarts). `sim__list_runs` answered
  as `rozgo@bioma.ai` in 7.2 s with 27 reports.
- The branch it replaced, `fix/timeline-inspection-default` (`32a78b9`), is archived with the other branches whose
  commits were in no main, in `.archive/branches-2026-11-30/` of the workspace.

Not covered: Simulation's `mission-fixtures` tests, which fail against the current `bioma-sim-inspection` content on
this main as on the one before it.
