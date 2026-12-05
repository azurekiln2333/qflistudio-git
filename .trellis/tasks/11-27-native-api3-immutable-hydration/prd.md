# API 3 immutable native publication and cloud hydration

## Status, dependency, and goal

**Planning only.** This follow-up was created by the approved 2026-11-27 decision at `D:/MyNewProjects/_orchestra/decisions/qflistudio-git.md`. It is not implementation authorization and must not be activated as part of the migration.

Execution depends on `.trellis/tasks/11-26-github-cloud-migration/`: complete its GitHub publication, final source/GitHub/destination parity and `w6N:p1` handoff first, then use that verified final baseline. This dependency is explicit, not implied by a parent/child relationship. The migration does **not** wait for this follow-up's delivery.

The goal is a durable immutable API 3 native asset set and a read-only cloud hydration contract, followed by exact producer **and downstream consumer** evidence before any production pin promotion or tracked-payload removal. Desktop/plugin/app/runtime gaps below are deferred work to scope with their owners, not completed features or migration acceptance gates.

## Requirements

- Identify each candidate by fixed producer source SHA, run ID/attempt, immutable release/tag and manifest/CLI contract. Preserve source/API/ABI/minimum-OS/toolchain identity, dependency closure, licenses, required exports, archive and per-file SHA-256, and packaged-path verification.
- Support deterministic clean-checkout hydration on GitHub-hosted runners. Hydration must not rewrite a checked-in lock, install an SDK locally, or silently accept a missing/expired/wrong-source/API/ABI asset. Fail closed with explicit diagnostics.
- Review the required producer/plugin and downstream core/app validation matrix with owners. Scope Windows/Linux/macOS adapter/producer gaps and mobile packaging/runtime gaps explicitly; neither a host override nor an OS-labelled runner is packaged platform support.
- Keep production pins and tracked payloads intact throughout candidate validation. Require producer **and** downstream consumer cloud receipts bound to the exact candidate lock/assets and source/consumer SHAs before reviewing a separate promotion/removal change.
- Keep signing, installer packaging, simulator/unsigned results and installed-device/runtime acceptance distinct. App installer/signing workflows remain app-owner work coordinated through Herdr.
- Record durable retention, immutable publication, required-success gating and rollback requirements. The API 3 Actions artifacts below are temporary evidence, not a durable consumer dependency; `native-v0.1.1` predates API 3 and is not a substitute.

## Protected compatibility baseline

Do not change the historical baseline merely because newer archives exist: app `c5f4bc3afe9c81ba488fd3f544d43c3dac061512` pins core `476a30acee21dc486ee2849dd8064a7be665e4d5`, which pins plugin `697291a27818612ae9dc53d83d4f99fa5887908e`. Reverify current owner receipts before any later change.

Retain the schema-2/API-3 lock, public CA, all seven tracked native libraries and three locked XCFramework plist records. The lock's payload source is `194a6c9dd70873a472e441b67875766541572372`, provenance run `44863517943`, `release=null`; it specifies 29 required exports and exact file sizes/hashes. Do not substitute the API-older `native-v0.1.1`, repin to a same-sized archive, or remove the only working consumer payload path.

## Existing evidence and exact platform gaps

Copied from migration `research/unified-cloud.md` (2026-11-27 metadata snapshot) and its `ci.md`/`coordination.md` sources. These are historical baseline findings, **not** current consumer inspection or new follow-up validation. Superseding current facts (reconciled 2026-12-05, see `../11-19-git-ci-validation/research/reconciliation.md`): `main` is the only local and remote branch at `d3bb8fd`, equal to `origin/main`; `Native libraries` run `47061514375` on `d3bb8fd` is `success` with `Publish release artifacts` `skipped`. The runs cited below predate that baseline. Latest recorded run `44872145265` at full plugin SHA `697291a27818612ae9dc53d83d4f99fa5887908e` failed only in Example Android APK; prior same-SHA run `44867887807` passed all eight non-release jobs. Run `44863517943` supplied the committed mobile payloads; the overall run failed other checks. All release jobs in those runs were skipped.

| Platform | Plugin/native baseline | Flutter/example/runtime boundary | App-owned deliverable, not established here |
| --- | --- | --- | --- |
| Windows | No Windows producer/library artifact; portability work remains | No desktop adapter/default DLL loader or Windows job | Windows bundle/installer and production signing |
| Linux | Ubuntu x86_64 host `.so`, C smoke, real FFI Dart tests succeed | `QFLI_GIT_LIBRARY` override only; no Linux adapter/desktop package | Linux application/distribution package |
| macOS | Apple CMake support is not a macOS producer; runner builds iOS | No macOS adapter/podspec/default dylib loader or macOS runtime job | macOS app/DMG, signing and notarization |
| iOS | XCFramework: device arm64; simulator arm64+x86_64; minimum iOS 13 | Adapter, metadata/export checks and simulator integration pass; no uploaded example app archive | Signed device IPA, provisioning and device-runtime acceptance |
| Android | `.so`: arm64-v8a, armeabi-v7a, x86_64; API 24; 16-KiB checks pass | Adapter exists; current `d3bb8fd` run `47061514375` builds the example debug APK successfully (the dated APK failure is historical, see signing/runtime limits); no emulator integration or APK upload | Production APK/AAB, release signing and installed runtime |
| OHOS | `.so`: arm64-v8a, x86_64; 16-KiB checks pass | Adapter/HAR packaging configuration exists; no cloud Flutter HAP build/runtime | Compatible full SDK/toolchain, signed HAP and device runtime |

This establishes **three mobile native producers plus Linux host validation**, not six packaged adapters, six installers or six installed-runtime passes. A macOS runner building iOS does not count as macOS plugin support.

Signing/runtime limits from the same snapshot:

- Repository Actions secrets metadata returned zero repository secrets; organization/environment secrets and external signing services were not inspected. Production signing is not established by that count.
- Android debug builds are not production signing. The 2026-11-27 failure was Kotlin 2.0.21 dependency resolution in Flutter's included Gradle build before app compilation; prior same-SHA success supports, but does not prove, a transient cause. No fix/retry is certified from those runs. On the current baseline, run `47061514375` job `Example Android APK` built the example debug APK successfully; that is still a debug build, not production signing or installed-runtime acceptance.
- iOS `--simulator --no-codesign` is not a signed device IPA. Existing file-URL integration is not authenticated HTTPS/concurrent-TLS runtime proof.
- OHOS native CI used OpenHarmony 5.0 native SDK while the example targets HarmonyOS 5.1/API 18 with empty signing configuration. A historical unsigned spike HAP is not current plugin/device-runtime acceptance.
- Windows installer trust, macOS signing/notarization and full app installers remain app-owner/unverified. Latest native artifacts are not uploaded APK/app/HAP installer packages.

## Exact artifact expiry: 2026-12-05

The source snapshot reported every row `expired=false`, with **14-day retention**. All listed artifacts expire on **2026-12-05**, at the exact UTC times below. Do not infer continuing availability after that date or download them locally. Archive metadata/digests are not a revalidation of archive contents, signatures or runtime behavior.

| Run | Artifact ID | Exact artifact name | Bytes | Expiry UTC |
| --- | --- | --- | ---: | --- |
| `44872145265` | `14693808716` | `qfli-git-host-697291a27818612ae9dc53d83d4f99fa5887908e` | 1952086 | 2026-12-05 05:43:30Z |
| `44872145265` | `14693764023` | `qfli-git-android-697291a27818612ae9dc53d83d4f99fa5887908e` | 5226940 | 2026-12-05 05:45:06Z |
| `44872145265` | `14694381836` | `qfli-git-ohos-697291a27818612ae9dc53d83d4f99fa5887908e` | 4270234 | 2026-12-05 05:45:27Z |
| `44872145265` | `14694411841` | `qfli-git-ios-697291a27818612ae9dc53d83d4f99fa5887908e` | 5007185 | 2026-12-05 05:45:28Z |
| `44867887807` | `14691844204` | `qfli-git-host-697291a27818612ae9dc53d83d4f99fa5887908e` | 1952086 | 2026-12-05 04:49:15Z |
| `44867887807` | `14692678134` | `qfli-git-android-697291a27818612ae9dc53d83d4f99fa5887908e` | 5226940 | 2026-12-05 04:50:44Z |
| `44867887807` | `14692523536` | `qfli-git-ios-697291a27818612ae9dc53d83d4f99fa5887908e` | 5007185 | 2026-12-05 04:51:05Z |
| `44867887807` | `14692463804` | `qfli-git-ohos-697291a27818612ae9dc53d83d4f99fa5887908e` | 4270234 | 2026-12-05 04:51:12Z |
| `44863517943` | `14691205430` | `qfli-git-android-194a6c9dd70873a472e441b67875766541572372` | 5226940 | 2026-12-05 03:57:03Z |
| `44863517943` | `14690798370` | `qfli-git-ios-194a6c9dd70873a472e441b67875766541572372` | 5007185 | 2026-12-05 03:57:17Z |
| `44863517943` | `14690599001` | `qfli-git-ohos-194a6c9dd70873a472e441b67875766541572372` | 4270234 | 2026-12-05 03:58:03Z |

Only release listed in any inspected baseline is `native-v0.1.1`, published 2026-11-19 11:12:14Z at `85406ecf4e299c4ca0606b3b70540ca386dad6f0`: Android/iOS/OHOS zips plus `SHA256SUMS`, no desktop or app installers. `gh release list` on 2026-12-05 still returns only `native-v0.1.1`. A durable immutable API 3 release/read-only clean-checkout hydration is not demonstrated: `Native libraries` run `47061514375` on `d3bb8fd` is `success` overall, but its `Publish release artifacts` job is `skipped`, so nothing was published. Artifact expiry is a follow-up risk, not authorization to promote pins or delete tracked fallback payloads.

## Acceptance criteria

- [ ] The migration dependency has a verified final SHA/tree and target handoff receipt; follow-up requirements/design/execution plan are reviewed before activation.
- [ ] Candidate assets and checked-in lock/manifest bind exact source/API/ABI, run/attempt, immutable release/archive/file identities, required exports, licenses and dependencies. Missing/expired/mismatched inputs fail closed.
- [ ] Read-only hydration works from a clean source checkout on GitHub-hosted runners without rewriting the lock or relying on locally downloaded/generated outputs.
- [ ] Required producer checks **and downstream core/app consumer checks** pass for the exact candidate contract and respective source SHAs, with explicit job/run/artifact evidence. Old same-SHA green runs, skipped jobs or publication alone are insufficient.
- [ ] Each agreed platform is evaluated against the gap table; signing, installer, simulator/unsigned and device/runtime evidence are labelled independently. Unavailable evidence remains an explicit unmet platform criterion, not a blanket six-platform success.
- [ ] Only after both producer and consumer evidence is green is a separate exact pin-promotion/payload-removal change reviewed with app/core owners and rollback/revalidation requirements. This planning task does not itself authorize promotion.

## Constraints and non-goals

All builds/tests/analyzers/restores/SDK installs/emulators/native compilation/downloads/hydration remain GitHub-hosted only. Preserve other agents' edits and app/core installer/pin ownership. No implementation, native asset download, Git mutation, CI dispatch, pin change, payload removal or completed status is authorized by this PRD reconciliation. Complete technical design and execution sequencing later within this task's planning phase; historical research remains intact and must be refreshed when execution is approved.
