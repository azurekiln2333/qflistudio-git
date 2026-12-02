# Independent review: hosted iOS log readiness

Conclusion: **PASS for static review; no blocking finding. Hosted validation is
pending.** Reviewed the completed helper, its 11 regression tests, the five-line
workflow addition and exact iOS SDK version replacement on 2026-12-02. No product,
native baseline or integration assertion changed.

## Findings (fixed)

- No code correction was required. The implementation owner made the existing
  no-SDK-cache behavior explicit with `cache: false`; the main agent documented
  why enabling cross-job SDK caching requires another provenance review.
- This reviewer wrote only this report. No commit, push, CI dispatch or product
  execution was performed.

## Findings (not fixed)

- No blocking code/spec finding remains in the reviewed implementation.
- Hosted execution remains the required merge gate. Python source inspection is
  not a Python test result, and patch-shape assertions are not execution of the
  Dart listener lifecycle. The iOS job must compile the patched Flutter tool and
  establish actual readiness-before-launch plus the complete passing flow.

## Reviewed contracts

| Contract | Review evidence |
|---|---|
| Exact upstream adaptation | Compared `REPLACEMENTS` with official Flutter PR 193142 and Flutter 3.41.9 `simulators.dart`. The six relevant readiness hunks match; the later `SharedIOSDeviceLogReader` refactor is not imported. |
| Subscription and launch ordering | Flutter 3.41.9 `ProtocolDiscovery._` subscribes synchronously. The patched `_start` assigns and captures its completer before its first `await`; `startApp` awaits that reader after discovery subscribes and before `simctl launch`. |
| Listener isolation and exit handling | Stdout and exit callbacks use captured `ready`, not a later `_ready`. The first stdout line and process exit complete it once; existing parsing/stream cleanup remains. Exit has a distinct trace and does not claim successful readiness. |
| Fail-closed preflight | `patch_sdk` requires hosted macOS environment, matching resolved SDK paths, tool-cache containment, external temporary preservation directory, exact framework revision and exact original/reversible postimage bytes. All anchor/path/cache checks precede source/cache mutation. |
| Cache invalidation | First application moves existing snapshot and stamp into a unique `RUNNER_TEMP` directory before writing the source. Repeated exact postimage recognition retains a rebuilt cache. No files are overwritten in the unique preservation directory. |
| Cache provenance boundary | Pinned `subosito/flutter-action` defaults `cache` to false and invokes `actions/cache` only for true. This workflow explicitly keeps false. Its fresh hosted SDK and helper write ordering make every helper-produced postimage follow invalidation; arbitrary restored source/snapshot mixtures are outside this contract. |
| Workflow scope | Only `example-ios` pins Flutter 3.41.9, disables SDK caching explicitly and adds the one-minute patch step before the first Flutter build. Global 3.41.x and other jobs remain unchanged. |
| Failure/timeout contract | CLI misuse returns 2; helper preflight/IO/subprocess errors return 1 with an annotation. The existing 60-second metadata probes, 720-second Flutter deadline, 16-minute integration step, process-group cleanup and failing exit statuses remain intact. |
| Protected baseline | `git diff e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b -- native_libs.lock.json android/src/main/jniLibs ohos/libs ios/Frameworks assets/cacert.pem third_party/versions.json example/integration_test/flow_test.dart` returned no changes. |
| Documentation | Cloud-execution section 9 and developer documentation describe exact SDK/source identity, cache preservation, readiness versus exit traces, unchanged assertions, removal conditions and hosted acceptance. |

## Test coverage reviewed

The 11 standard-library tests use representative source excerpts independent of
the replacement table. They cover subscription/wait/launch ordering, per-listener
capture and cleanup, exact postimage idempotency, altered postimage/original
rejection, missing/duplicate anchors, environment/revision/source/path/cache
preflight failures without mutation, preservation of both cache files and repeat
invocation after rebuilding the cache. The existing host-smoke unittest discovery
already includes the new file.

The actual SDK hash, all source anchors and Dart compilation are exercised by the
hosted iOS job, not by a vendored SDK or local execution. Before merge, inspect the
same revision's two successful iOS validations for `stream ready: first stdout
line` before `simctl launch`, VM Service discovery, `remote verified` and
`All tests passed`. Require all eight applicable PR validation jobs and then the
exact merged main workflow to succeed.

## Verification

- Git whitespace metadata: `git diff --check` returned 0 for tracked changes.
  The two new Python files were untracked during this review and were read in
  full; main must include them in its staged diff check before committing.
- Lint/type-check: not executed locally under the repository's hosted-only rule.
- Tests: not executed locally; hosted Python/iOS results remain pending.
- Source/API review: official Flutter source/PR and pinned action source were read
  through `gh api`; no SDK, dependency or artifact was downloaded.

## Primary source anchors

- Flutter PR 193142, `packages/flutter_tools/lib/src/ios/simulators.dart` diff;
  commit `c3ed85ef987759ee54a6bce275490cde2a238dc1`.
- Flutter 3.41.9 `simulators.dart`, discovery/launch at 477 onward and reader
  startup/exit handling at 834 onward; `protocol_discovery.dart` constructor.
- `subosito/flutter-action` commit
  `1a449444c387b1966244ae4d4f8c696479add0b2`, `action.yaml` cache default/guard and
  `setup.sh` SDK path rooted under `RUNNER_TOOL_CACHE`.
