# Stabilize hosted iOS simulator validation

## Goal

Restore reproducible hosted iOS integration validation and finish with successful
PR and final-main workflows. Recheck the already delivered user README files and
record the Git plugin's cross-app toolchain scope while the CI investigation runs.

## Background and evidence

- Run `46819749688` at `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b`
  failed three attempts waiting for Flutter VM Service; the 720-second deadline
  ended before any flow assertion ran.
- That commit changes only `CLAUDE.md`; its parent
  `238577044c941444f6d704819f45cf08b37c773b` passed run `46802603291`
  attempt 2. A passing earlier run does not establish this run's success.
- The existing workflow selects the highest available iOS runtime
  (`.github/workflows/native.yml:391`) and bounds the metadata and Flutter
  commands (`.github/workflows/native.yml:408`).
- The coordinator explicitly authorized simulator, runner, wait and retry
  adjustments on 2026-12-02. Task-creation and planning consent was then received.

## Requirements

1. Compare failed and successful environment and launch evidence; distinguish
   confirmed failure stage from hypotheses about its cause.
2. Repair the hosted execution boundary with the smallest evidenced change.
   Preserve all clone, branch, conflict, merge, push and remote-verification
   assertions; a build-only or skipped integration result is not acceptance.
3. Retain bounded commands, process cleanup, failing exit statuses and diagnostics.
   Preserve API-3 native payloads, lock, plists, CA and app/core pins.
4. Keep every build, test, analyzer, dependency install and artifact on
   GitHub-hosted runners. Local activity is text/Git/API work.
5. Review README.md, docs/README.zh-CN.md and docs/README.zh-TW.md against the
   approved product-rollout section 5 and the ASD writing skill. Do not rewrite
   an accepted document without a concrete finding.
6. Research cross-app-toolchains applicability to this plugin without implementing
   unrelated application/toolchain packaging changes.
7. Use four workspace Pi agents for the three README reviews and toolchain report.
   The main agent owns review, commits, PR integration and CI tracking.
8. Code/workflow changes use a branch and PR; merge only after all applicable
   PR workflows succeed. Commit each coherent change with an English imperative
   Conventional Commit, no AI attribution, then push.
9. Keep temporary work only under the approved Temp path. After successful
   integration, detach and move the worktree to ARecyclerBin before branch removal.

## Acceptance criteria

- [x] A report cites exact failing/successful run and job IDs, launch stages,
      environment differences and the selected repair with its evidence limits.
- [x] All eight validation jobs pass for the exact PR head before merge.
- [x] Main merge SHA has completed/success workflows and eight successful
      validation jobs; the native-tag-only publisher is recorded as skipped.
- [x] iOS logs show the selected environment, execution of every flow stage
      through remote verified, and All tests passed.
- [x] Three README review reports identify verified compliance or reviewed fixes.
- [x] Toolchain research identifies Git plugin applicability with source anchors.
- [x] Protected Git blobs are unchanged; local/remote main match; working tree
      is clean; no open PR or feature branch remains; temporary work is preserved.
- [ ] The pane report gives final commit SHA, PR/run IDs and actual CI conclusions.

Implementation and merge acceptance are recorded in `research/completion.md`.
The archive/journal commit must receive its own successful exact-SHA hosted run
before the final pane report. That final read-only receipt does not create another
commit merely to record its own run ID.

## Out of scope

Native binary replacement/publication, SDK or dependency upgrades unrelated to
the simulator launch, signed releases, app packaging, product assertion changes,
and work in the old D: clone or sibling repositories.
