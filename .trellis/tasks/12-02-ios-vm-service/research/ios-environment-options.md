# Research: Hosted iOS environment and Flutter log-reader readiness

- Query: Identify a supported runner/runtime pair and a targeted remedy for repeated iOS simulator VM Service discovery timeouts.
- Scope: Mixed; repository source plus official Flutter and GitHub runner-image sources.
- Date: 2026-12-02

## Findings

### 1. Current configuration

| File | Relevant contract |
| --- | --- |
| `.github/workflows/native.yml:27` | Stable Flutter channel; line 30 selects `3.41.x`. |
| `.github/workflows/native.yml:209` | Native iOS producer uses `macos-15`. |
| `.github/workflows/native.yml:360` | Example iOS consumer uses `macos-15`; Flutter setup reads the shared version at lines 375–376. |
| `.github/workflows/native.yml:391` | Boot selection sorts runtime identifiers descending, then chooses the first iPhone; it is not tied to the selected Xcode SDK. |
| `.github/workflows/native.yml:410` | Integration step is bounded to 16 minutes. |
| `.github/workflows/native.yml:461` | Both metadata probes have 60-second deadlines; lines 483–486 retain the 720-second Flutter deadline. |
| `.trellis/spec/backend/cloud-execution.md` | Hosted-only execution, unchanged native baseline, exact-SHA CI receipts, green PR before workflow merge. |
| `.trellis/spec/backend/integration-fixtures.md` | Preserve every clone, branch, conflict, merge and push assertion; a build or app launch alone is not test success. |

### 2. Official upstream evidence identifies a specific launch/logging race

Flutter issue **181771** reports intermittent `flutter test integration_test` hangs at VM Service discovery. A Flutter maintainer reproduced two failures in 20 hosted runs with Flutter 3.38.9. A later maintainer comment identifies `_IOSSimulatorLogReader` starting its process through an asynchronous `onListen` callback without waiting before launching the application. Issue **189059** reports the same symptom on GitHub macOS runners and is closed as a duplicate.

The accepted fix is Flutter PR **193142**, merged on **2026-10-15**, commit **`c3ed85ef987759ee54a6bce275490cde2a238dc1`**. Its commit message and diff explain that `log stream` discards events logged before its first output line. If the application emits its VM Service URI before the log stream becomes ready, Flutter never sees that URI. More time after launch does not recreate the lost message.

The upstream implementation:

1. Narrows `_logReaders` and `getLogReader` to `_IOSSimulatorLogReader` so startup can access its readiness future.
2. Gives each new log-stream listener its own `Completer<void>`.
3. Completes that future when stdout yields its first line, or when the log process exits.
4. Waits for that future immediately before `simctl launch`.
5. Emits a warning after 30 seconds while continuing to wait. The repository's enclosing 720-second process deadline would still bound this wait.
6. Adds regression tests for readiness before each launch, an already-listened reader, and slow stream startup.

This is a confirmed upstream Flutter tooling defect. Whether it explains each local run is a separate log-correlation question owned by `ios-failure-analysis.md`; this report does not infer causality merely from the same final timeout text.

### 3. No inspected stable Flutter release contains the fix

Read-only inspection of official source and GitHub refs gave these results on 2026-12-02:

| Ref | Result |
| --- | --- |
| `3.41.9`, `00b0c91f06209d9e4a41f71b7a512d6eb3b9c694` | `simulators.dart` has the original `DeviceLogReader` map and no readiness future. |
| `3.44.9` | Same original behavior; no readiness wait. |
| `3.47.9`, `c197ca5199e9ee5661e865596c9c07294dfab51c` | Same original behavior; no readiness wait. |
| `stable` / `3.50.1`, `ae9b586f34a8443573f82ef57c3bf914a908cbf7` | Same original behavior; stable commit dated 2026-11-19. |

GitHub comparison of the fix commit against `stable` reports diverged history (`ahead_by: 40`, `behind_by: 54`), so the merge into master is not proof of release inclusion. Current tag metadata lists `3.50.0` and `3.50.1`, and no `3.53` refs. **An iOS-only stable upgrade is not a verified remedy for this race.** A future candidate must be checked for the actual readiness code, not selected only by version number or release date.

### 4. Runner/runtime pairing is a useful control, not the proven root fix

Official `actions/runner-images` inventories for macOS 15 (Intel and Arm64) list:

- `/Applications/Xcode_16.4.app`, build `16F6`, as default.
- iOS and iOS simulator SDK **18.5** under Xcode 16.4.
- Installed **iOS 18.5** runtime with **iPhone 16**.
- Installed **iOS 26.2** runtime and corresponding SDK under Xcode 26.2/26.3.

A deterministic control can therefore keep `macos-15`, explicitly select Xcode 16.4, and choose `com.apple.CoreSimulator.SimRuntime.iOS-18-5` plus `iPhone 16`. Check the selected runtime and device against `simctl` JSON and fail visibly if absent; do not silently select a newer runtime or skip the test. Record the hosted image version and inventory, since a runner label does not pin an immutable image.

No official evidence found here establishes that **Xcode 16.4 + iOS 26.2 by itself** causes the present failure. Prior successful repository runs used that combination. Changing only device or runtime can change race timing without removing the race. Treat the paired environment as a controlled diagnostic or a subsequent simplification, not a substitute for log-reader readiness.

### 5. Recommended minimal cloud-only strategy

If the repository logs show the upstream ordering defect, retain global Flutter `3.41.x` for Android and Dart jobs, but use an **exact `3.41.9` iOS consumer SDK** with a narrowly scoped backport of PR 193142's log-reader readiness logic. Preserve the runner, runtime and test invocation in the first experiment to isolate the causal change.

The backport must be adapted: Flutter 3.41.9's `_IOSSimulatorLogReader` extends `DeviceLogReader`; the upstream fix was authored after it extended `SharedIOSDeviceLogReader`. Do not replace the whole upstream file or cherry-pick unrelated refactors. The relevant existing 3.41.9 regions are `simulators.dart:477` (discovery before launch), `:506` (launch), `:518` (wait), `:834` (async log startup), and `:859` (exit callback).

Implementation safeguards for review:

- Apply only in the ephemeral GitHub-hosted SDK, before the first Flutter build in `example-ios`; never modify or download an SDK locally.
- Assert the expected SDK revision and exact unique source anchors before replacement. Fail closed if any anchor or count differs.
- Transplant the six upstream readiness hunks, retaining process-exit completion and a fresh per-listener completer. Keep test failure propagation unchanged.
- Rebuild the Flutter tool snapshot on the runner after patching. Preserve displaced snapshot/stamp files under `RUNNER_TEMP` if invalidation is needed; do not rely on source mtime alone to guarantee that a cached snapshot uses the patch.
- Emit the SDK version, upstream fix SHA and patch result in the hosted log.
- Validate the modified tooling and existing full integration flow on hosted CI. Success still requires `remote verified`, `All tests passed`, and all applicable jobs successful at the exact PR SHA.
- Leave the two metadata deadlines, the 720-second command bound, process-group cleanup, all product assertions, baseline binaries, lockfile and app/core pins unchanged.
- Do not hide a failed attempt through `continue-on-error` or unbounded retry. If readiness is observed before launch but the VM URI still never appears, investigate startup/crash/log filtering rather than repeatedly lengthening the deadline.

An arbitrary sleep in Dart `main()` or app initialization is not a readiness barrier: the engine emits the VM Service address before ordinary test code controls its startup. A delay between separate CI steps likewise does not order Flutter's internal per-launch log reader. The accepted fix waits on the actual stream signal.

## External references

All sources below are first-party and were retrieved read-only; no SDK, dependency or build artifact was downloaded.

- Flutter issue: https://github.com/flutter/flutter/issues/181771
- Maintainer diagnosis: https://github.com/flutter/flutter/issues/181771#issuecomment-3891689120
- Duplicate hosted-run report: https://github.com/flutter/flutter/issues/189059
- Accepted fix and regression tests: https://github.com/flutter/flutter/pull/193142/files
- Immutable fix: https://github.com/flutter/flutter/commit/c3ed85ef987759ee54a6bce275490cde2a238dc1
- Existing tool source: https://github.com/flutter/flutter/blob/3.41.9/packages/flutter_tools/lib/src/ios/simulators.dart
- Other inspected source: https://github.com/flutter/flutter/blob/3.44.9/packages/flutter_tools/lib/src/ios/simulators.dart
- Other inspected source: https://github.com/flutter/flutter/blob/3.47.9/packages/flutter_tools/lib/src/ios/simulators.dart
- Current stable source: https://github.com/flutter/flutter/blob/ae9b586f34a8443573f82ef57c3bf914a908cbf7/packages/flutter_tools/lib/src/ios/simulators.dart
- macOS 15 Intel inventory: https://github.com/actions/runner-images/blob/main/images/macos/macos-15-Readme.md
- macOS 15 Arm64 inventory: https://github.com/actions/runner-images/blob/main/images/macos/macos-15-arm64-Readme.md

## Caveats / Not Found

- No fixed stable release was found among the inspected release lines. A master commit is not a supported-stable upgrade recommendation.
- The runner-image inventories are mutable documentation, not proof of the exact failing job's image; use each hosted job's image version for attribution.
- This report does not fetch or analyze repository job logs; the separate failure-analysis researcher owns that comparison.
- No local build, test, analyzer, install, artifact download, or Git mutation was performed. Only this research file was written.
