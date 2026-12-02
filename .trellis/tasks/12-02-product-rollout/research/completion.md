# Rollout implementation and integration receipt

Date: 2026-12-02. This receipt supersedes the pending snapshots in earlier
research. PR #1 was merged at 03:08:18Z only after all eight validation jobs
succeeded. The merge commit is `183cbcbd76956f5bda5fef2f29d00c0cd6049680`.
The final journal/archive commit will trigger its own main workflow; the final
pane report supplies that immutable SHA and run ID after success.

## Delivered scope

- Committed the approved collaboration rules, PR requirements, hosted-only
  execution, MSYS slash-command handling and README boundaries in AGENTS.md.
- Audited Trellis 0.6.17 and live UI wording. Neither needed product changes.
- Updated post-migration execution and integration-fixture specs.
- Enabled native workflow pull_request validation for main and repaired repeated
  hosted metadata startup timeouts without changing product assertions.
- Rewrote the three user READMEs and retained developer material separately.
  Read-only independent reviews passed; the Chinese files use 中文-顺.

| Document | Separate delivery commit |
|---|---|
| README.md | ec8b7beb8c18cd35a5ab4c2d7cc869838ec54cdf |
| docs/README.zh-CN.md | 7b7f2a4a4e76266429c40e3ada68f15db751eb55 |
| docs/README.zh-TW.md | 22eab1e8928e57c569eeee4c8874ee5a7d9a479d |
| docs/development.md | 22b02845a4e35e078649bf80022fb559d7848f0f |

## Successful PR validation

Head: `8c86df12b75f1e1a7b60307b1859e1466a353fb0`.
Run: `46793184573`, attempt 1, completed/success, updated 03:00:34Z.

| Job | Job ID | Conclusion |
|---|---:|---|
| Host smoke test | 143160559002 | success |
| Contract, bindings and native lock | 143160559288 | success |
| Dart analyze and tests | 143162739685 | success |
| Android (3 ABIs) | 143162739729 | success |
| OpenHarmony (2 ABIs) | 143162739810 | success |
| iOS (device and simulator) | 143162739711 | success |
| Example Android APK | 143164716611 | success |
| Example iOS simulator build and test | 143172768425 | success |
| Publish release artifacts | tag-only | skipped as intended |

The iOS example job ran on a GitHub-hosted runner from 02:50:37Z to 03:00:33Z.
Its xcodebuild metadata probe started at 02:56:40.764Z and reported Xcode 16.4,
build 16F6, at 02:57:38.805Z: about 58 seconds within the new 60-second deadline.
The simctl probe completed in about 6.20 seconds and matched iPhone 17 Pro,
iOS 26.2 build 23C54. Flutter retained its 720-second limit, reached
`[qfli-git-flow] stage: remote verified` at 03:00:12.772Z, and reported
`00:05 +1: All tests passed!` at 03:00:16.956Z. Pi p4 independently read these
log markers. Pi p3 reviewed the source repair and synchronized timeout spec.

Earlier failures and the decision to raise only metadata budgets are preserved
in ios-metadata-followup.md. No assertion, native baseline or consumer pin was
changed. All executable validation ran on GitHub, with no local builds, tests,
analyzers, installation, artifact download or native import.

## Branch and file preservation

The three historical branches in branches.md were merged ancestors and their
remote refs were deleted. The merged PR branch
`ci/product-rollout-pr-validation` was also deleted locally and remotely after
its worktree was detached and moved. No divergent branch required an archive tag.
Post-merge `git branch -a` contains only main, origin/main and the origin/HEAD
alias; `gh pr list --state open` returned an empty list.

Preserved directories under `E:/MyNewProjects/Temp/ARecyclerBin/`:

- `qflistudio-git-pr-validation-20261202`: detached at the successful PR head.
- `qflistudio-git-readme-20261202`: detached, with all four draft files retained.
  Before the move, Pi p3 confirmed every draft was byte-identical to main.
- `qflistudio-git-ci-audit-20261202`: text-only diagnostic logs, including two
  tool-created OS Temp spills moved into the approved Temp area.

The closeout directory holds the PR body and the preserved active-task runtime
pointer. It will be moved into the same recycler during the archive/journal
step. No files are removed. The main checkout stays in place; the old source
clone, its worktrees, private history, native payloads and app/core pins remain
outside this task.

Cross-app toolchain research by Pi p5 confirmed that its sibling PRD covers
11 language repositories plus next/core. Git remains the existing FFI plugin,
with no extension APK or cross-app language capability change.

Local network incidents were port exhaustion, not model rate limits. Earlier
requests recovered without this agent closing Weixin; a later coordinator
notification reported that the user restarted Weixin and ports recovered.
