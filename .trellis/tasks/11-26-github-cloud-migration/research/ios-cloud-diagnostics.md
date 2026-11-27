# Hosted iOS integration diagnostics

## Status and observed evidence

2026-11-27: bounded diagnostic repair within the approved migration, awaiting
coordinator source review and publication. This is not a diagnosed product fix
or a successful runtime receipt. Only coordinator `w5T:p1` owns Git mutations,
CI actions, destination synchronization and final acceptance.

The existing checkpoint is
`0af4212c712209c714b79018f4ea0cbe432dca1b`, tree
`b9b110f007ff5ae705831f14cb81a49ea3c9fbea`. Its workflow run is
[45968663654](https://github.com/azurekiln2333/qflistudio-git/actions/runs/45968663654).
Per the coordinator's evidence in `publication-checkpoint.md`:

- Attempt 1, iOS example job `140404444881`, reached its 60-minute job limit
  and concluded cancelled at `2026-11-27T09:52:35Z`. The integration command's
  Xcode build completed at `09:02:37Z`, but no `[qfli-git-flow]` markers appeared
  before cancellation. A successful build is not execution of the assertions.
- Attempt 2 is the same source SHA, job `140436111472`, started at
  `2026-11-27T10:01:00Z`. The coordinator reported another prolonged wait;
  no terminal result is asserted here. This peer preserved the ongoing run,
  without cancellation, rerun or dispatch.
- Orphan `simctl` cleanup is not proof of a cause: a simulator log-stream
  process may normally remain during test execution. No plugin, initialization,
  simulator-install or launch root cause has been established.

The coordinator-supplied P3 official-source review of Flutter 3.41.9
[`simulators.dart`](https://github.com/flutter/flutter/blob/3.41.9/packages/flutter_tools/lib/src/ios/simulators.dart)
found that verbose logging prints commands before awaiting them, while simulator
install/launch have no `ProcessUtils` timeout. This motivates a command-level
outer deadline, not a per-test `--timeout`. It does not change the workflow's
existing Flutter `3.41.x` selection or establish the exact SDK of a future run.

## Exact change boundary

Only `.github/workflows/native.yml`, job `example-ios`, integration-test step
changes. The second assigned path is this research note. The gap is an opaque
wait that reaches whole-job cancellation before the existing annotation wrapper
can report a failure.

The integration step now runs inline Python 3.13 standard-library supervision
**inside** `tool/ci/run_annotated.sh`, retaining its `example-ios-test` title:

1. Run `xcodebuild -version` with a 30-second deadline and stream its output.
2. Run `xcrun simctl list -j` with a separate 30-second deadline. Parse its small
   JSON through a runner-local temporary file, match the **existing**
   `SIMULATOR_UDID`, and print the selected name/UDID plus runtime identifier,
   name, version and build. This does not select, install or boot another device.
   Missing/malformed metadata fails instead of silently skipping the probe.
3. Run the unchanged test target/device with expanded verbose diagnostics:

   ```text
   flutter --verbose test integration_test/flow_test.dart -d <existing SIMULATOR_UDID> --reporter expanded
   ```

   The entire Flutter command, including its build/install/launch/wait, has a
   **12-minute (720-second)** Python deadline. No per-test timeout replaces it.
4. Each child starts a new process session/group. On timeout, emit
   `example-ios-test-timeout`, retain exit **124**, and terminate the group.
   Cleanup also runs after ordinary completion/failure so same-group descendants
   cannot keep the annotation wrapper's pipe open. Send SIGTERM, wait at most
   10 seconds for the direct child, send SIGKILL to the group (including any
   remaining descendants), then reap the direct child with at most another
   10-second wait. A missing group is benign; a final reap timeout emits
   `example-ios-test-cleanup` and cannot return success. There is no unbounded
   `wait()`, `communicate()` or cleanup helper subprocess. Processes that detach
   into another group are not guaranteed to be terminated by this mechanism.
5. Preserve ordinary positive failure codes; map a signal result to `128 +
   signal number`. Python exits with that nonzero result, which the unchanged
   wrapper streams, annotates from its log tail and returns. No continue-on-error,
   assertion removal, retry or success fallback is added.

Flutter stdout/stderr remain inherited live streams into the existing wrapper's
merged `tee` pipeline; there is no captured integration-output buffer or read loop
that could hide output or defeat the deadline. Only simulator metadata JSON is
captured and its temporary file closes automatically on the hosted runner.

The integration step has a **15-minute** Actions backstop, below the unchanged
**60-minute** whole-job limit. A conservative additive bound for two probes,
the test and their two 10-second cleanup waits is
`2 * (30 + 20) + (720 + 20) = 840 seconds` (14 minutes), leaving one minute of
step margin. A failed probe exits immediately rather than running the test.
The earlier build/boot steps are unchanged; the new deadline is not a deadline
for the entire job or a claim that earlier steps cannot consume its time budget.

## Preserved behavior and exclusions

- Keep `macos-15`, the Flutter channel/version policy, action pins, same-run
  native import, existing build command, simulator selection order and boot
  policy, test file and all assertions/phase markers unchanged.
- No product/native source, tracked payload, lock, CA, app/core/plugin pin,
  release logic, other job or target-clone change.
- No new dependency, GNU timeout requirement, artifact upload, console-log
  collector, manual install, simulator erase/reboot or failure swallowing.
- Temporary producer artifacts remain on GitHub. Simulator-only/no-codesign
  evidence still does not prove signed device runtime or six-platform delivery.

## Source review and hosted validation gate

This peer reviewed the workflow diff, heredoc/indentation, wrapper's
`PIPESTATUS[0]` propagation, metadata-to-selected-UDID mapping, live stream
inheritance, timeout/exit paths and bounded kill/reap calls as source text only.
No product command, new diagnostic code, parser/analyzer, build, test, dependency
installation or artifact download was executed locally. The patch has not been
committed, pushed or validated in Actions by this peer; it does not alter either
old-SHA attempt's evidence.

The coordinator must review the code, preserve the ongoing run's actual result,
and bind any later publication/hosted result to its new full source SHA and
run/attempt/job IDs. Hosted acceptance should confirm:

- Exact Xcode version and selected simulator/runtime identity are visible;
  verbose output exposes the last command/phase before any wait.
- Normal test success/failure still reflects the real unchanged assertions.
- A stalled command produces the explicit timeout annotation and nonzero
  outcome before step/job cancellation; cleanup remains bounded. These timeout
  paths are source-reviewed, not yet exercised or proven here.
- No final runtime-success or signing claim is made from compilation alone,
  and any failed/skipped/prolonged result remains explicit in the handoff.

A later observed result belongs in the coordinator's receipt; this note makes
no completion or immutable-native-publication claim.
