# Independent rollout validation review

## Conclusion

No material drift or weakened validation remains in the reviewed workflow/spec changes after the worktree-recycling finding was fixed. This is source/text and Git/GitHub metadata review, not a completed cloud validation result. Cloud PR run **46728535035 is pending** (`queued`, no conclusion at this review snapshot). The coordinator must obtain successful applicable PR checks before merging.

## Reviewed identities and scope

- Date: 2026-12-02.
- Task: `.trellis/tasks/12-02-product-rollout`; loaded `check.jsonl`, its referenced specs, `prd.md`, `design.md`, and `implement.md`.
- Exact workflow commit: `d730a544cd63d9ce26bed820620a8cfe4755c748` (`ci(native): validate pull requests to main`).
- Workflow worktree: `E:/MyNewProjects/Temp/qflistudio-git-pr-validation-20261202`.
- Committed AGENTS policy: `ae597ad4d3a7e3c20605db8ca36e0e66f776ead4`.
- Spec reconciliation: `6a107252b10f6b694007f8792e4cd4bbfcc44996`.
- Separate spec-finding fix and main review snapshot: `9ced442bf69488cf584d83bbdcab96ea8d20273b` (`docs(spec): require main integration before recycling`); the prior spec commit was not amended.
- Protected native baseline: `697291a27818612ae9dc53d83d4f99fa5887908e`.

## Workflow review

The immutable workflow commit changes only `.github/workflows/native.yml`, adding exactly three lines at lines 11–13:

```yaml
  pull_request:
    branches:
      - main
```

The candidate text with that exact block removed equals the prior workflow text. The existing push branch/tag filters and `workflow_dispatch` remain intact. There are no path filters or SHA overrides.

All nine job definitions are retained unchanged: `host-smoke`, `dart-checks`, `android`, `ohos`, `ios`, `native-lock`, `example-android`, `example-ios`, and `release`. This preserves eight validation/build jobs and the tag-only publisher, including all steps, assertions, dependencies, conditions, timeouts, action pins, and simulator deadline/error propagation.

Global `contents: read` remains at lines 16–17. Checkout credential persistence remains disabled. The publisher alone retains `contents: write` at lines 495–496 and the existing `refs/tags/native-v` guard at line 493; a PR ref cannot enter that publishing job. The pre-existing release behavior is preserved, not redesigned or represented as a stronger release gate.

Producer/consumer artifact names, provenance arguments, and same-run downloads continue to use `${{ github.sha }}` consistently, including the PR merge SHA selected by the event. The new trigger does not substitute a branch-head SHA, change artifact identities, add external artifact downloads, or weaken consumer checks. No fixture, native source, or test helper is changed by this workflow commit.

## Policy and spec review

- `AGENTS.md:49–64` contains the approved December 2 collaboration block verbatim. A normalized exact-block comparison against sibling `qflistudio-next` PRD revision `b0cd70cc0a6a08c437032249c9b1980d25a6b089` returned true. The original hosted-only policy, Trellis managed block, and native baseline exception remain intact. The approved user-README boundary is an additional bullet at line 65.
- `.trellis/spec/backend/cloud-execution.md:3–9` distinguishes the completed migration's historical source-coordinator/gate process from the target owner's subsequent development policy. Section 8 requires branch/PR validation for code/workflows, permits documentation/Trellis-only direct-main changes, preserves read-only CI permissions and the release tag guard, and records branch/archive/worktree dispositions without file deletion.
- `.trellis/spec/backend/integration-fixtures.md:19–26` retains clone, branch, conflict, merge-commit, push, bounded phase-marker, and provenance requirements. Its former local format/static-check permission is replaced by source/text/Git-metadata review locally and formatting, static analysis, and assertions only on GitHub-hosted CI.
- Hosted results must remain exact-SHA evidence. A pending run, skipped tag publisher, simulator build, or unsigned/debug package is not a claim of a successful release or signed/device-installed application coverage.

### Finding resolved

**Medium — recycling gate omitted integration into main.** The first spec revision said only “After validation,” allowing recycling and branch-ref removal before the approved integration boundary. `AGENTS.md:55,62` and task `design.md:8–10` require validation and integration first.

The separate follow-up commit `9ced442bf69488cf584d83bbdcab96ea8d20273b` changes `.trellis/spec/backend/cloud-execution.md:242` to “After validation and integration into main”. The surrounding requirements still mandate detaching/moving linked worktrees into ARecyclerBin before removing branch refs, forbid file deletion, and forbid moving outside-Temp worktrees. The finding is resolved; no remaining material issue was identified within this review scope.

## Protected baseline: 14 identical Git blobs

The following blob IDs are equal at the protected baseline, exact workflow commit `d730a544cd63d9ce26bed820620a8cfe4755c748`, and main spec-fix snapshot `9ced442bf69488cf584d83bbdcab96ea8d20273b`. These are Git object IDs, not artifact/archive SHA-256 checksums. Read-only `git rev-parse <revision>:<path>` comparisons returned equality for all 14 paths.

| Protected path | Identical Git blob ID |
|---|---|
| `android/src/main/jniLibs/arm64-v8a/libqfli_git.so` | `c9da4c8810af526118d9f9d3e4d6a517077f43cc` |
| `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so` | `c093009d789bb471c6c878cda3e54a81a734d043` |
| `android/src/main/jniLibs/x86_64/libqfli_git.so` | `e1d88e58faa26847c388c42b9cddd85b7fe58e43` |
| `ohos/libs/arm64-v8a/libqfli_git.so` | `59de3bef8e6d751160f632a4d78c5ae5ebe7c1e8` |
| `ohos/libs/x86_64/libqfli_git.so` | `20b8f7550d01afbdbc8bdb778103739b04e194bb` |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | `f0f16bdf42d5a5e863e247df5bc5ce2b8ef3299e` |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | `d8e90a66b442e24f513f2fdf38404deac9fa90f5` |
| `ios/Frameworks/qfli_git.xcframework/Info.plist` | `b9ae575cd0eb8cee0d689870b6887262530ed65b` |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/Info.plist` | `acad0726e372c8bc5a91263f08c58d79b0c90b11` |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/Info.plist` | `acad0726e372c8bc5a91263f08c58d79b0c90b11` |
| `native_libs.lock.json` | `1a7428add5902ce7d4ae48106bdf24a732aae48c` |
| `assets/cacert.pem` | `4a38c72a9e1a35c4c24459989b18fd455be1b78e` |
| `pubspec.yaml` | `d04a94802be6bcca21c1a57e83e23e4b62605520` |
| `example/pubspec.yaml` | `5a8b49571ae315ea1e6db0cb63d4c0a88c52e678` |

No native payload, lock, plist, CA, or package manifest changed. This plugin has no core dependency; this review does not claim to validate or promote sibling app/core pins.

## Pending hosted PR evidence

Read-only command:

```text
gh run view 46728535035 --repo azurekiln2333/qflistudio-git --json databaseId,event,headSha,headBranch,status,conclusion,url
```

Observed metadata:

- Run: [46728535035](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46728535035).
- Event: `pull_request`.
- Head branch: `ci/product-rollout-pr-validation`.
- Reported run `headSha`: `d730a544cd63d9ce26bed820620a8cfe4755c748`.
- Status: `queued` — **pending**, not success.
- Conclusion: empty.

The coordinator owns subsequent hosted status/log inspection, any repairs, merge, final-main evidence, branch closure, and worktree recycling. This report is not permission to merge pending CI.

## Execution boundary

The check peer used only source/text reads and read-only Git/GitHub metadata inspection. No local test, analyzer, formatter, build, installation, dependency restore, artifact/SDK download, native import, Git mutation, file deletion, or worktree move was performed. Existing unrelated workspace content was preserved. The sole authored path for this receipt is `.trellis/tasks/12-02-product-rollout/research/review.md`; the coordinator commits it.
