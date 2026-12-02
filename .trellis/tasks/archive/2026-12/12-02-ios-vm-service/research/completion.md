# Hosted iOS recovery receipt

## Change and diagnosis

The previous main revision `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b`
failed run `46819749688` three times after simulator launch but before VM Service
discovery. Product code was unchanged from the previously passing revision.
The observed ordering matched Flutter's log-stream readiness race, addressed by
upstream PR 193142, commit `c3ed85ef987759ee54a6bce275490cde2a238dc1`.

Implementation commit `8fe855a` applies the guarded backport only to the hosted
Flutter 3.41.9 example-ios SDK. Exact revision/source/anchor checks precede writes;
old tool snapshot/stamp files are preserved before rebuilding. Global SDK settings,
engine, runner selection, native baseline, consumer pins and product assertions
stay unchanged. The Flutter command still has a 720-second deadline.

## PR validation and merge

- PR: #2, `fix/ios-simulator-vm-service` into `main`.
- Exact reviewed head: `8186bcf80f49e1bca7ea5628487756562ced1029`.
- Actual tested PR merge: `c04307663225e19f7084db655c3d86ac6ca2db56`.
- Hosted run: `46912411763`, attempts 1 and 2 completed/success.
- Main merge: `53a32c58a53b0aa52ffae272b40143a98a252922`, merged
  2026-12-02T16:15:43Z (2026-12-03 Asia/Shanghai).

All eight validation jobs succeeded before merge. Host smoke ran 71 Python tests,
including the 11 new SDK-helper regression tests. Attempt 2 reran only example-ios;
the other seven results were retained, not counted as a second execution.
The native-tag-only publisher was skipped as expected.

| Validation | Attempt 1 job | Conclusion |
|---|---:|---|
| Host smoke | 143571111908 | success |
| Contract, bindings and native lock | 143571112779 | success |
| Dart analyze and tests | 143571532043 | success |
| Android, three ABIs | 143571532073 | success |
| OpenHarmony, two ABIs | 143571533504 | success |
| iOS device and simulator | 143571531952 | success |
| Example Android APK | 143572852510 | success |
| Example iOS build and test | 143584627878 | success |

## Two independent iOS executions

Both runs verified framework `00b0c91f06209d9e4a41f71b7a512d6eb3b9c694`,
patched source SHA-256
`b04859e862080d62fa7991146ac50096ab1c723334543de2488dce3c901f8f2e`,
cache preservation and an actual `Building flutter tool...` rebuild.
Both used Xcode 16.4 and iPhone 17 Pro / iOS 26.2, with different hosted images.

All timestamps below are 2026-12-02 UTC.

| Evidence | Attempt 1, job 143584627878 | Attempt 2, job 143598603138 |
|---|---|---|
| Runner image | 20261130.0572.1 | 20261123.0558.1 |
| First stdout readiness | 15:47:13.306996 | 16:07:35.486812 |
| simctl launch | 15:47:15.140104 | 16:07:36.381337 |
| VM Service URL discovered | 15:47:18.356441 | 16:07:40.320564 |
| remote verified | 15:47:22.623923 | 16:07:45.460980 |
| All tests passed | 15:47:27.417812 | 16:07:52.923677 |
| Job conclusion | success | success |

Each complete log had one first-stdout readiness marker and zero
exit-before-readiness markers. Clone, branch divergence, conflicting merge,
conflict resolution, merge commit, push and remote verification all ran.
These executions verify the repaired launch ordering and complete product flow;
they do not establish an unlimited runner reliability guarantee.

## User documentation and toolchain scope

Four workspace Pi agents delivered independent reports: p2 English, p3 Simplified
Chinese, p4 Traditional Chinese, and p5 cross-app-toolchains scope. All README
reviews passed with zero user-document edits. Their original separate delivery
commits remain ancestors of main:

- `README.md`: `ec8b7beb8c18cd35a5ab4c2d7cc869838ec54cdf`.
- `docs/README.zh-CN.md`: `7b7f2a4a4e76266429c40e3ada68f15db751eb55`.
- `docs/README.zh-TW.md`: `22eab1e8928e57c569eeee4c8874ee5a7d9a479d`.

Git remains an in-process Flutter FFI plugin. It is outside the eleven-language
toolchain APK scope; no application capability or package was added. The recorded
Core consumer pin remains `697291a27818612ae9dc53d83d4f99fa5887908e`.

## Preservation and final gate

The protected native payloads, lock, XCFramework metadata, CA, third-party pins
and integration test have no Git diff from `e5fc32d`. No local build, test,
analyzer, dependency install or artifact download ran.

After the green PR merge, the implementation worktree was detached and moved to
`E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-ios-vm-service-20261202`.
The feature branch was removed locally and remotely. Only main/origin-main remain;
the open PR list is empty. Source files and temporary evidence are preserved.

Main merge SHA `53a32c58a53b0aa52ffae272b40143a98a252922` completed run
`46923913552` with all eight validation jobs success and the tag publisher skipped.
Its example-ios job `143615613537` again produced stdout readiness at
16:31:54.647948Z, launch at 16:31:57.110496Z, VM Service discovery at
16:32:02.793837Z, remote verification at 16:32:07.363743Z and `All tests passed`
at 16:32:14.276582Z on 2026-12-02 UTC.

The subsequent archive/journal commit receives its own exact-SHA workflow check
and pane receipt, without a recursive commit solely to name its own run.
