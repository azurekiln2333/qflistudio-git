# Design: Hosted iOS VM Service discovery repair

## Evidence and boundary

The three failed attempts of run 46819749688 launch the simulator app before
Flutter's unified-log stream is ready. They return a PID, then discover no VM
Service URL before the unchanged 720-second deadline. Successful runs on the same
Flutter 3.41.9, Xcode 16.4 and iOS 26.2 configuration expose the same unordered
launch path but happen to discover the URL. Product source is identical.

Flutter PR 193142 (commit c3ed85ef987759ee54a6bce275490cde2a238dc1) fixes this
tooling race. Inspected stable sources, including 3.41.9 and 3.50.1, do not contain
the fix. Read the two research reports for exact job/timestamp/source evidence.
The old logs cannot prove a lost URL event directly; the hosted patched run must
verify readiness precedes launch and the complete flow executes.

## Selected approach

Keep the current runner, Xcode, selected runtime and engine as the first controlled
experiment. Pin only the example-ios Flutter setup to 3.41.9 and apply a guarded
backport to its ephemeral hosted SDK. Global 3.41.x stays in place for Android and
Dart compatibility. No local SDK is acquired or patched.

Add tool/ci/patch_flutter_ios_log_reader.py to apply the six relevant upstream
readiness edits to packages/flutter_tools/lib/src/ios/simulators.dart. Adapt only
the older DeviceLogReader declaration/context; do not import the later upstream
SharedIOSDeviceLogReader refactor. Record the upstream URL and commit in the
helper and developer documentation.

## Contracts

1. The helper's mutation entry point requires GitHub Actions on a hosted macOS
   runner and an explicit SDK path from FLUTTER_ROOT. Resolve and check paths.
2. Require the exact Flutter framework revision
   00b0c91f06209d9e4a41f71b7a512d6eb3b9c694 (3.41.9), the expected unpatched source
   hash, and unique expected replacement anchors. Validate every condition before
   writing; an unexpected SDK, source, duplicate/missing anchor, or malformed
   environment fails nonzero. An already patched source is recognized only by its
   exact expected postimage and must still have invalidated/rebuilt cache state.
3. Give each log-stream listener its own readiness completer. Complete it at the
   first stdout line or process exit. Await it after ProtocolDiscovery subscribes
   and immediately before simctl launch. Keep the upstream 30-second warning;
   the existing outer 720-second deadline remains the absolute bound.
4. Retain the per-listener captured completer so a previous process cannot
   complete a newer listener's wait. Preserve existing log parsing and cleanup.
5. Emit bounded trace markers before readiness waiting and when readiness is
   satisfied, so hosted logs can prove launch ordering. Do not emit credentials.
6. Preserve displaced Flutter tool snapshot and stamp files under RUNNER_TEMP,
   with no overwrite. The next Flutter invocation rebuilds the patched tool.
   A changed SDK file alone does not invalidate shared.sh's revision-based cache.
7. Integrate the patch step before the first example-ios Flutter build and bound
   that step. All other commands, timeouts, process-group cleanup, failure status
   and flow assertions stay unchanged.
8. Update cloud-execution.md and docs/development.md with the affected version,
   upstream issue, exact scope, hosted-only behavior and removal condition:
   remove the backport when the chosen supported SDK demonstrably contains the
   readiness fix and passes the same PR/main validation.

## Verification design

Add focused standard-library Python tests under tool/ci, executed by the existing
host-smoke job only. Test preflight rejection before writes, exact source-anchor
replacement, per-listener readiness and exit handling, idempotent postimage
handling, and cache preservation. Use representative source snippets for unit
tests without vendoring the Flutter SDK. The actual pinned upstream file's hash,
all anchors and tool compilation are exercised by the hosted iOS job.

Review all changes against protected baseline blobs. Obtain all eight PR job
successes, then rerun the iOS job once on that same PR revision to provide a
second launch check before merge. A repeated pass adds evidence but does not
claim a mathematically eliminated failure rate. Main must subsequently pass all
applicable workflows at its exact final SHA.

If the repaired tool logs readiness before launch but still fails discovery, read
bounded simulator log history and process/crash evidence on the runner and refine
the repair on the PR. Do not silently retry assertion failures or increase the
720-second wait. A compatible Xcode16.4/iOS18.5 pair remains an explicit diagnostic
control, not the selected initial fix.

## Parallel documentation work

Pi p2, p3 and p4 own research/readme-en.md, readme-zh-cn.md and readme-zh-tw.md.
Pi p5 owns research/cross-app-toolchains.md. Those reports distinguish accepted
existing delivery from concrete required fixes. Any README fixes are limited to
verified findings and committed separately per document. No sibling repository
or application capability implementation is part of this task.

## Rollout and rollback

Use fix/ios-simulator-vm-service in the approved Temp worktree. Push each reviewed
logical commit and validate through a PR to main. Merge only after the complete
PR check gate passes. Revert the bounded patch/helper integration via a new PR if
it proves incorrect; never merge an unverified candidate. Finish task/spec/journal
records before the final-main validation; do not create recursive receipt commits.
Detach and recycle the worktree only after integration and validation, then remove
the merged feature refs.
