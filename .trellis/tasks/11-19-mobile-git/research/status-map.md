# Status map: 11-19-mobile-git / 11-19-git-ci-validation

Read-only mapping of the child PRD's promises to evidence on disk. No build, test, install, or commit.

Parent `11-19-mobile-git` is `planning`, `children: ["11-19-git-ci-validation"]`. Child `11-19-git-ci-validation` is `in_progress`, `branch: main`, `base_branch: main`. The parent `research/` holds one file, `HANDOFF-git-mobile.md` (7806 bytes), and contained no status material before this file.

## Evidence base

The run cited below is the newest evidence recorded in this repository, and it is the **stem SHA `33170bb`**, not `d3bb8fd`:

- Verbatim GitHub read-back, `gh run view 47559209427 --json status,conclusion,updatedAt,jobs`: `status=completed conclusion=success updatedAt=2026-12-05T19:51:11Z head=33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`. Eight jobs `success`; `Publish release artifacts` `skipped` (the `refs/tags/native-v` guard on a `push` to `main`). Zero failures, zero pending.
- Job list verbatim: Host smoke test `success`; Contract, bindings and native lock `success`; iOS (device and simulator) `success`; Android (3 ABIs) `success`; Dart analyze and tests `success`; OpenHarmony (2 ABIs) `success`; Example Android APK `success`; Example iOS simulator build and test `success`; Publish release artifacts `skipped`.
- `docs/development.md` L132, corrected in `004cf66`: `| 47559209427 | `push` | `33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `completed` / `success`；8 个 job `success`，`Publish release artifacts` `skipped` | 4 个，2026-12-19 过期 |`
- `research/ci-disposition.md` §"Final state - run 47559209427": same completed verdict, with the per-job table showing eight `success` and one `skipped`.

Run `47559209427` at `33170bb` is therefore **the last completed run**, superseding `47061514375` at `d3bb8fd` (`success`, 8 jobs, release `skipped`). `47061514375` remains a distinct exact-SHA receipt for its own commit; it is no longer the newest completed run.

The improvements attributed to `47559209427` were therefore checked against what the workflow actually does at `HEAD`:

- `.github/workflows/native.yml:113` — job `Android (3 ABIs)`.
- `.github/workflows/native.yml:162` — job `OpenHarmony (2 ABIs)`, which builds and collects libraries only; no HAP, no signing, no device.
- `.github/workflows/native.yml:208` — job `iOS (device and simulator)`, plus `:241` `Create xcframework`.
- `.github/workflows/native.yml:324` `example-android` → `:358` `flutter build apk --debug`. That is a build, not an install or a run.
- `.github/workflows/native.yml:360` `example-ios` → `:394` `flutter build ios --simulator --no-codesign`, then `:488` `flutter test integration_test/flow_test.dart`. The one integration test that exists (`example/integration_test/flow_test.dart:60`, `testWidgets('clone, branch, conflict merge, merge commit, push')`) runs **only on the iOS simulator**.

## Six verdicts

| # | Promise (child PRD) | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Three-ABI libgit2 build (R2, A1) | DONE-EVIDENCED | All four ABI sets are tracked in the tree: `android/src/main/jniLibs/{arm64-v8a, armeabi-v7a, x86_64}`, `ohos/libs/{arm64-v8a, x86_64}`, `ios/Frameworks/qfli_git.xcframework/{ios-arm64, ios-arm64_x86_64-simulator}`. CI: run `47061514375` jobs "Android (3 ABIs): success", "OpenHarmony (2 ABIs): success", "iOS (device and simulator): success" (`ci-disposition.md`, verbatim job list). Command shape: `native_libs.lock.json` schema-2/API-3 with ten `files` records (`.trellis/spec/backend/cloud-execution.md:118-123`). Note the scope: the "three ABIs" are Android's; OHOS has two and iOS two slices. |
| 2 | Flutter FFI clone/commit/merge/push (R6.2, A5) | PARTIAL | The flow exists and is tested, but only on the iOS **simulator**: `native.yml:488` runs `example/integration_test/flow_test.dart`, whose single test is `clone, branch, conflict merge, merge commit, push`. Run `47559209427` reports `Example iOS simulator build and test (145798579751): success`, so the flow is hosted-verified on the simulator. No Android device run, no OHOS device run. `AGENTS.md` / `cloud-execution.md:126` state "Linux host FFI is not desktop packaging", and no receipt claims the FFI flow completed on a mobile device. |
| 3 | OHOS device run (A4) | OPEN | Nothing exists. The OHOS job (`native.yml:162`) builds libraries only. `ci-disposition.md` §"Receipt verdict" and §"Artifact inventory": no HAP build, no signed HAP, no device evidence. `research/reconciliation.md` §"Left open (12)" records "§5 OpenHarmony device end-to-end | Run `47061514375` job `OpenHarmony (2 ABIs)` builds libraries only; no cloud HAP build, signed HAP or device run." The child PRD's own external-dependency note states `hdc list targets` is empty. |
| 4 | Android device run (A3) | OPEN | Nothing exists. `example-android` (`native.yml:358`) runs `flutter build apk --debug` and stops there. `reconciliation.md`: "§5 Android device end-to-end | Run `47061514375` job `Example Android APK` builds a debug APK only; no device install or screenshot evidence." No screenshot file exists anywhere under this task's `research/`. |
| 5 | Size report (A6) | OPEN | No file exists. `Test-Path .trellis/tasks/11-19-git-ci-validation/research/size-report.md` → `False`; parent-level → `False`; repo-wide `Get-ChildItem -Recurse -Filter '*size*report*'` → no results. `reconciliation.md`: "§5 record package sizes in `research/size-report.md` | `Get-ChildItem -Recurse` of the task directory lists no `size-report.md`." A6 requires per-ABI `.so` uncompressed and zip sizes plus the example package delta before/after the plugin; none is recorded. |
| 6 | Spec update (R5 conventions, parent acceptance) | OPEN | `.trellis/spec/` contains 18 files across `backend/`, `frontend/`, `guides/` (see findings below). No native-build or FFI-plugin convention document exists. `reconciliation.md`: "§6 update `.trellis/spec/` with native build and FFI conventions | `.trellis/spec/` contains only generic `backend/`, `frontend/` and `guides/` files; no native-build or FFI-plugin convention document exists." Still true at `HEAD`. |

Score: 1 DONE-EVIDENCED, 1 PARTIAL, 4 OPEN.

## Spec findings (check 2)

`grep` for `FFI|ffiPlugin|libgit2|mbedTLS|ABI|jniLibs|xcframework|native build|native_libs` across all 18 spec files returns hits in **two** files only:

- `.trellis/spec/backend/cloud-execution.md` — 6 hits, all in §3 "Contracts", subsection "Current native baseline versus deferred publication" (line 116 onward): line 118 `native_libs.lock.json` schemaVersion 2 / apiVersion 3; line 122 "Its ten `files` records (`path`, `platform`, `abi`, `bytes`, `sha256`)"…; line 123 the seven baseline payloads plus three XCFramework plists; line 126 "ABIs, OHOS two, iOS device/simulator slices; Linux host FFI is not desktop packaging"; line 137 "all required platforms/ABIs, contract/export/hash/license verification and immutable…"; line 177 wrong-case rejection of "wrong SHA/API/ABI/hash, missing platform and partial hydration".
- `.trellis/spec/backend/index.md` — 1 hit, the index row for that same file.

`.trellis/spec/backend/cloud-execution.md` full heading list (10 sections):

```
1  # Cloud execution and publication
11 ## 1. Scope / Trigger
27 ## 2. Signatures
56 ## 3. Contracts
58 ### Historical migration source publication gate
89 ### Preservation, privacy and target parity
116 ### Current native baseline versus deferred publication
143 ## 4. Validation & Error Matrix
155 ## 5. Good / Base / Bad Cases
165 ## 6. Verification / Tests Required
182 ## 7. Wrong vs Correct
184 ### Migration receipt and CI disposition
213 ## 8. Post-migration development and PR validation
277 ## 9. Hosted Flutter simulator log readiness
372 ## 10. Hosted validation and evidence
```

`.trellis/spec/backend/integration-fixtures.md` (`# Native Git integration fixtures`, `## Scope`, `## URL contract`, `## Runtime evidence`) is the closest adjacent document, but it specifies URLs and runtime-evidence rules, not how to build the native libraries or how a Flutter FFI plugin should be structured.

Verdict on check 2: the child PRD's requested spec content is **absent**. What exists is (a) a preservation/deferral contract for the already-tracked payloads and lock, in `cloud-execution.md` §3 "Current native baseline versus deferred publication", and (b) execution/validation policy in `cloud-execution.md` §8/§10. Neither states the conventions the PRD asks for: pinned upstream versions and SHA-256 verification, ABI matrix, 16 KB page alignment, `qg_`-only exported symbols, disabled SSH/GSSAPI/NTLM/iconv, the `qfli_git.h` surface, `ffiPlugin` platform declaration, background-isolate requirement, bundled CA, and token non-persistence. Those remain unwritten.

## Two contradictions worth flagging

1. **The run state contradicted the snapshot, and has since resolved.** `47559209427` was recorded as `in_progress` with an empty conclusion while it was still running. It has since finished: `status=completed conclusion=success updatedAt=2026-12-05T19:51:11Z`, eight jobs `success`, `Publish release artifacts` `skipped`. The final result supplies the completed green run at `33170bb` whose absence this section previously flagged. The Android 3-ABI, OpenHarmony 2-ABI, iOS device+simulator, Example Android APK and Example iOS simulator job names are confirmed as real workflow jobs (`native.yml:113, 162, 208, 324, 360`) and all five ended `success` in that run.
2. **Parent and child disagree on base branch.** Parent `task.json` has `"base_branch": "master"` and `"branch": null`; child has `"branch": "main"`, `"base_branch": "main"`. No `master` ref exists in the repository (`git for-each-ref` shows `refs/heads/main` only).
