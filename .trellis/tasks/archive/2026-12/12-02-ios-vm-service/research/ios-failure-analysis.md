# Research: Hosted iOS VM Service discovery failures

- Query: Determine whether run 46819749688 attempts 1–3 fail in product assertions or hosted simulator/tooling startup, and identify an evidence-based repair.
- Scope: Mixed; repository source, GitHub-hosted job logs, official Flutter source and pull request.
- Date: 2026-12-02. All times below are UTC.
- Research mode: Read-only GitHub API/log queries and source inspection. No local build, test, analyzer, SDK installation, artifact download, or Git mutation.

## Findings

### Conclusion and confidence

The failures occur in **Flutter simulator VM Service discovery after a successful application launch**, before the integration test executes. They do not demonstrate a QFLI Git assertion, native compilation, or runtime metadata failure. The repository comparison from the last green main SHA `238577044c941444f6d704819f45cf08b37c773b` to failing SHA `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b` contains exactly one added file, `CLAUDE.md`, with eight lines; no application or workflow changes.

The leading cause is a **known Flutter 3.41.9 log-reader readiness race**, exposed by hosted startup timing. All three failure logs execute `simctl launch` before the matching `simctl spawn ... log stream` command. Flutter receives an application PID and then waits without discovering the VM Service URL until the existing 720-second command deadline. Official Flutter PR [193142](https://github.com/flutter/flutter/pull/193142) fixes this exact ordering defect by waiting for the log stream's first output before launching the app. Tag `3.41.9` still contains the vulnerable implementation.

This causal classification is strongly supported, not a claim that the old log captures the lost VM Service line. It does not: the failed logs show no `VM Service URL on device`, no `Dart VM service is listening`, and no flow-stage marker. A successful run on the same toolchain/environment proves the mismatch alone is not deterministic incompatibility. A hosted run with the readiness fix is the remaining causal validation.

### Run and environment comparison

| Run / attempt | Head | iOS example job | Result | Image version | Selected device/runtime |
|---|---|---:|---|---|---|
| 46793184573 / 1 | `8c86df12b75f1e1a7b60307b1859e1466a353fb0` | 143172768425 | success | macos-15-arm64 `20261123.0558.1` | iPhone 17 Pro, iOS 26.2 `23C54`, UDID `40A21894-B2EA-46E8-86C3-96B6C28B749F` |
| 46802603291 / 2 | `238577044c941444f6d704819f45cf08b37c773b` | 143218047527 | success | macos-15-arm64 `20261123.0558.1` | Same device/runtime and UDID |
| 46819749688 / 1 | `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b` | 143278955925 | failure / exit 124 | macos-15-arm64 `20261123.0558.1` | Same device/runtime and UDID |
| 46819749688 / 2 | Same failing SHA | 143299752925 | failure / exit 124 | macos-15-arm64 `20261123.0558.1` | Same device/runtime and UDID |
| 46819749688 / 3 | Same failing SHA | 143315443216 | failure / exit 124 | macos-15-arm64 `20261130.0572.1` | iPhone 17 Pro, iOS 26.2 `23C54`, UDID `7A2652BF-7906-405B-8874-BDCBE0DAEEE8` |

All five jobs report Xcode **16.4 / 16F6**. The successful main and failed attempts 1–3 resolve `FLUTTER_ROOT` to `stable-3.41.9-arm64/flutter`. The successful main and failed attempt 3 also expose the same framework `00b0c91f06`, engine `42d3d75a56`, and Dart `3.11.5` in the compile command. Successful main and failed attempt 3 report macOS **15.8.2 / 24H232**. Attempt 3 changes the hosted image revision, but reproduces the same failure, ruling out a defect unique to image `20261123.0558.1`.

### Exact lifecycle evidence

Failure 1, job `143278955925`:

- `07:23:51.685322Z`: Xcode 16.4 returned within the 60-second probe.
- `07:24:51.728846Z`: selected simulator metadata printed; Flutter starts at `07:24:51.730059Z`.
- `07:27:55.438280Z`: `simctl launch ... com.example.qfliGitExample`.
- `07:27:55.449977Z`: `simctl spawn ... log stream` begins after launch.
- `07:28:04.935675Z`: launch returns application PID **15130**.
- `07:28:05.016402Z`: waits for VM Service; `07:36:51.961171Z` reaches 720-second Flutter deadline.
- `07:36:52.287562Z`: `No tests ran`; wrapper exits 124.

Failure 2, job `143299752925`:

- `07:55:15.834088Z`: Xcode 16.4; `07:55:35.297306Z`: selected simulator metadata.
- `07:55:35.316868Z`: Flutter command starts.
- `07:59:30.258347Z`: `simctl launch`; `07:59:30.268668Z`: `simctl ... log stream`.
- `07:59:31.845117Z`: application PID **13907**; `07:59:31.854921Z`: waits for VM Service.
- `08:07:36.026938Z`: Flutter exceeds 720 seconds; `08:07:36.766968Z`: `No tests ran`; wrapper exits 124.

Failure 3, job `143315443216`:

- `08:41:33.870884Z`: Xcode 16.4; `08:42:16.168356Z`: selected simulator metadata.
- `08:45:11.896619Z`: `simctl launch`; `08:45:11.896892Z`: `simctl ... log stream`.
- `08:45:19.406343Z`: application PID **14603**; `08:45:19.438000Z`: waits for VM Service.
- `08:54:16.488578Z`: Flutter exceeds 720 seconds; cleanup invokes `simctl terminate`; `08:54:17.617953Z`: `No tests ran`; wrapper exits 124.

Successful main comparison, job `143218047527`:

- `04:40:11.253596Z`: `simctl launch`; `04:40:11.254003Z`: `simctl ... log stream`.
- `04:40:16.888441Z`: application PID **14722**.
- `04:40:16.898397Z`: waits for VM Service; **14 ms later**, `04:40:16.912110Z`, a VM Service URL is discovered.
- `04:40:17.726020Z`: test device attached; `04:40:19.913664Z`: `stage: remote verified`; `04:40:28.674093Z`: `All tests passed!`.

Successful PR comparison, job `143172768425`:

- `03:00:06.659373Z`: `simctl launch`; `03:00:09.268868Z`: waits for VM Service.
- `03:00:10.121114Z`: Dart Development Service connects to a VM URL.
- `03:00:12.772925Z`: `stage: remote verified`; `03:00:16.956648Z`: `All tests passed!`.

The successful main still exhibits launch-before-log-stream ordering; the race does not fail on every launch. The successful test body finishes within seconds after attachment. Adding minutes to the current 720-second wait does not repair a dropped one-time discovery event.

### Code patterns and relevant files

- `.github/workflows/native.yml:30`: Flutter version constraint is `3.41.x`, which resolved to 3.41.9 in the compared jobs.
- `.github/workflows/native.yml:362`: example integration job uses GitHub `macos-15`; job deadline is 60 minutes at line 365.
- `.github/workflows/native.yml:393`: chooses the first iPhone in reverse-sorted available runtime identifiers; the selection is not tied to the selected Xcode SDK.
- `.github/workflows/native.yml:405`: boots the selected UDID and waits for `bootstatus -b`, then exports that UDID.
- `.github/workflows/native.yml:410`: integration step deadline is 16 minutes.
- `.github/workflows/native.yml:461`: two metadata commands have 60-second deadlines, followed by JSON parsing and exact UDID validation.
- `.github/workflows/native.yml:483`: runs the actual integration test with the existing 720-second deadline, verbose output, and expanded reporter.
- `example/ios/Runner/AppDelegate.swift:5`: uses `FlutterAppDelegate` with the implicit engine delegate; line 13 registers plugins with the implicit engine.
- `example/ios/Runner/SceneDelegate.swift:4`: uses `FlutterSceneDelegate`.
- `example/ios/Runner/Info.plist:29`: declares the application scene manifest. Existing successful flows demonstrate that this unchanged lifecycle configuration can launch the test engine.
- `example/integration_test/flow_test.dart:21`: initializes the integration binding; line 60 begins the flow test; lines 63–144 emit stages through remote verification while checking clone/merge/push behavior.

Official Flutter **3.41.9** `packages/flutter_tools/lib/src/ios/simulators.dart`:

- Line **479** constructs `ProtocolDiscovery.vmService(getLogReader(...))`.
- Line **506** immediately awaits `_simControl.launch(...)`, with no log-readiness barrier.
- Line **518** logs the VM Service wait.
- Lines **834–838** asynchronously start unified logging and subscribe to stdout from the reader's `_start()` method.

Official PR **193142**, merged `2026-10-15T00:22:38Z`, merge commit `c3ed85ef987759ee54a6bce275490cde2a238dc1`, explicitly fixes issue **181771**. It keeps a readiness completer in the simulator log reader; the first log-stream stdout line or process exit completes it. `startApp` awaits readiness before calling `simctl launch`. Its tests cover both starting the reader within `startApp` and a reader already listened to by `flutter run`.

### Recommended repair and controlled hosted validation

1. Repair **Flutter tool log-stream readiness** first. Prefer the smallest supported stable Flutter version that includes upstream PR 193142; verify its source contains the readiness barrier before choosing a pin. This research does not establish a fixed stable version. If keeping 3.41.9 is required, a narrowly guarded hosted-only application of the official tool fix is a candidate, with exact version/hash checks and an explicit removal condition. Avoid silently patching an unknown future SDK.
2. Keep the existing native API-3 baseline, test target, flow assertions, 720-second command deadline, metadata validation, and nonzero exit propagation. A new simulator model, longer timeout, or repeated rerun can change timing but does not directly repair the demonstrated race.
3. Pinning an Xcode-compatible runtime is a separate reproducibility improvement. It should not be described as the proven root fix: the Xcode 16.4 / iOS 26.2 combination already passed with the same product source, Flutter version, and image.
4. In the hosted PR job, record the resolved Flutter framework/engine revisions and verify the command order becomes `log stream` ready **before** `simctl launch`; require a discovered VM URL, flow stages through `remote verified`, `All tests passed!`, and a successful job.
5. Require every applicable PR job to succeed before merge. Then confirm the exact merged main SHA's hosted workflow succeeds. Report actual run/attempt/job IDs; queued, skipped publisher, and a successful Xcode build are not integration-test acceptance.
6. If the repaired tool still fails, obtain bounded simulator log history and process/crash diagnostics on the runner before changing product code. The present logs do not distinguish a live app with a lost log line from an app that exited without its startup line being captured.

## External references

- [Failing run 46819749688](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46819749688), attempts 1–3 and the job IDs above.
- [Successful main run 46802603291, attempt 2](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46802603291/attempts/2).
- [Successful PR run 46793184573](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46793184573).
- [Repository change comparison](https://github.com/azurekiln2333/qflistudio-git/compare/238577044c941444f6d704819f45cf08b37c773b...e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b).
- [Flutter 3.41.9 simulator implementation](https://github.com/flutter/flutter/blob/3.41.9/packages/flutter_tools/lib/src/ios/simulators.dart#L479).
- [Flutter readiness fix PR 193142](https://github.com/flutter/flutter/pull/193142).

## Related specs

- `.trellis/spec/backend/cloud-execution.md`: hosted-only validation, protected native baseline, preserved bounded cleanup, exact-SHA acceptance.
- `.trellis/spec/backend/integration-fixtures.md`: deterministic fixture contract, phase markers, mobile runtime evidence.
- `.trellis/tasks/archive/2026-12/12-02-product-rollout/research/ci.md:55`: older identical-SHA rerun success for the same VM Service discovery symptom; distinct from metadata probe failures.
- `.trellis/tasks/archive/2026-12/12-02-product-rollout/research/ios-metadata-followup.md`: earlier 30-to-60-second metadata repair, a different failure boundary.

## Caveats / Not Found

- The failed logs do not contain the app's missed VM Service line or a crash report. Therefore they establish the discovery boundary and matching known tooling defect, not proof that the VM never started.
- `simctl launch` returning a PID proves launch acceptance, not that the process remains alive until timeout.
- macOS-image identity is not byte-for-byte machine-state identity. Hosted load and simulator startup timing still vary.
- GitHub log requests intermittently encountered TLS handshake timeouts; successful subsequent requests supplied the evidence above. No missing request is treated as a passing check.
- No workflow, source, spec, task status, commit, branch, or CI run was changed by this researcher.
