# Unified cloud migration: refreshed producer evidence

Planning-only research, 2026-11-27; initial metadata snapshot 08:40:24 +08:00 (UTC date 2026-11-27). Owner: research peer, `w5T:p3`.
Scope: this report only; no migration execution, task activation, dispatch, Git mutations, builds/tests/analyzers, installs, artifact downloads, WSL, or push-gate request. No consumer repository read.
Reused `research/ci.md` and `research/hygiene.md`; refreshed GitHub GET metadata and inspected already-present Git text. Platform implementation details below inherit those audits unless explicitly refreshed.

## Refreshed baseline, not new migration validation

- GitHub main remains `697291a27818612ae9dc53d83d4f99fa5887908e`; tree `6770986e10d5865eb2dec187c1bc577697a409b6`. GET branch metadata reports `protected=false`.
- Local HEAD remains `95cb99b538422de18e9a6dca906791f67294452e`; existing `origin/main` matches API main. Initial status showed only the untracked migration task; this is not a final shared-worktree cleanliness claim.
- Only workflow: **Native libraries**, ID `423534266`, `.github/workflows/native.yml`, active; API reports 25 total runs. Latest remains run #25 below; no new migration run was triggered or observed.
- Run `44872145265`, main, 2026-11-21 05:42:44Z, SHA `697291a...`: completed **failure**; Android example alone failed. Seven other non-release jobs succeeded; release skipped.
- Run `44867887807`, release/studio-git-ui-20261120, 2026-11-21 04:48:37Z, identical full main SHA: completed **success**, eight non-release jobs passed; release skipped.
- Run `44863517943`, integration/clone-progress-native-20261121, 2026-11-21 03:55:16Z, SHA `194a6c9dd70873a472e441b67875766541572372`: completed **failure**, but all three mobile native producers passed. This, not latest main, is committed payload provenance.
- Latest Android failure annotations still show Kotlin `2.0.21` stdlib/plugin API/plugins BOM resolution failure in Flutter's included Gradle build, before app compilation. Same-SHA prior success supports, but does not prove, transient dependency resolution. No retry or fix performed.

## Latest job identities and historical provenance

| Job | Latest run 44872145265 job ID / result | Provenance run 44863517943 job ID / result |
| --- | --- | --- |
| Host smoke test | `136748824492` success | `136721975602` failure: Check CI scripts |
| Contract, bindings and native lock | `136748824809` success | `136721975878` failure: header/bindings validation |
| Dart analyze and tests | `136749026754` success | `136722043857` skipped |
| Android (3 ABIs) | `136749026748` success | `136722042400` success |
| OpenHarmony (2 ABIs) | `136749026764` success | `136722042468` success |
| iOS (device and simulator) | `136749026775` success | `136722042387` success |
| Example Android APK | `136749389939` failure: Build example APK | `136722437584` success |
| Example iOS simulator build and test | `136749499946` success | `136722494731` failure: integration test |
| Publish release artifacts | `136749501331` skipped | `136722677521` skipped |

Historical iOS annotations explicitly report **native API 3, Dart expected 2** during setup; teardown then failed because fixture root was uninitialized. Do not mislabel this as a failed native-library build. Latest and same-SHA prior simulator jobs now pass. Historical host collector annotations include deliberately invalid test fixtures; do not interpret each annotation as an actual packaged payload defect.

## Six-platform responsibility and evidence boundary

Plugin owns native source/builds, FFI adapters, manifests/lock, hydration and plugin/example checks. Existing `ci.md` assigns full `app-installers.yml` and distributable installers to app owner `w65:p1`; that consumer-side state was **not independently inspected** here.

| Platform | Plugin/native baseline | Flutter/example/runtime boundary | App-owned deliverable, not established here |
| --- | --- | --- | --- |
| Windows | No Windows producer/library artifact; portability work remains | No desktop adapter/default DLL loader or Windows job | Windows bundle/installer and production signing |
| Linux | Ubuntu x86_64 host `.so`, C smoke, real FFI Dart tests succeed | `QFLI_GIT_LIBRARY` override only; no Linux adapter/desktop package | Linux application/distribution package |
| macOS | Apple CMake support is not a macOS producer; runner builds iOS | No macOS adapter/podspec/default dylib loader or macOS runtime job | macOS app/DMG, signing and notarization |
| iOS | XCFramework: device arm64; simulator arm64+x86_64; minimum iOS 13 | Adapter, metadata/export checks and simulator integration pass; no uploaded example app archive | Signed device IPA, provisioning and device-runtime acceptance |
| Android | `.so`: arm64-v8a, armeabi-v7a, x86_64; API 24; 16-KiB checks pass | Adapter exists; debug APK build latest fails, prior same SHA passes; no emulator integration or APK upload | Production APK/AAB, release signing and installed runtime |
| OHOS | `.so`: arm64-v8a, x86_64; 16-KiB checks pass | Adapter/HAR packaging configuration exists; no cloud Flutter HAP build/runtime | Compatible full SDK/toolchain, signed HAP and device runtime |

Thus: **three mobile native producers plus Linux host validation**, not six packaged desktop/mobile adapters, not six application installers, and not six installed-runtime passes. A macOS runner building iOS does not count as macOS support.

## Run-artifact inventory (GET metadata only)

All rows reported `expired=false`; retention is 14 days. Names below are exact. Sizes are API archive bytes, not installed payload sizes. Metadata availability/digests do not prove downloaded archive bytes, manifest contents or package runtime; none were downloaded.

| Run | Artifact ID | Name | Bytes | Expiry UTC |
| --- | --- | --- | ---: | --- |
| 44872145265 | `14693808716` | `qfli-git-host-697291a27818612ae9dc53d83d4f99fa5887908e` | 1952086 | 2026-12-05 05:43:30Z |
| 44872145265 | `14693764023` | `qfli-git-android-697291a27818612ae9dc53d83d4f99fa5887908e` | 5226940 | 2026-12-05 05:45:06Z |
| 44872145265 | `14694381836` | `qfli-git-ohos-697291a27818612ae9dc53d83d4f99fa5887908e` | 4270234 | 2026-12-05 05:45:27Z |
| 44872145265 | `14694411841` | `qfli-git-ios-697291a27818612ae9dc53d83d4f99fa5887908e` | 5007185 | 2026-12-05 05:45:28Z |
| 44867887807 | `14691844204` | `qfli-git-host-697291a27818612ae9dc53d83d4f99fa5887908e` | 1952086 | 2026-12-05 04:49:15Z |
| 44867887807 | `14692678134` | `qfli-git-android-697291a27818612ae9dc53d83d4f99fa5887908e` | 5226940 | 2026-12-05 04:50:44Z |
| 44867887807 | `14692523536` | `qfli-git-ios-697291a27818612ae9dc53d83d4f99fa5887908e` | 5007185 | 2026-12-05 04:51:05Z |
| 44867887807 | `14692463804` | `qfli-git-ohos-697291a27818612ae9dc53d83d4f99fa5887908e` | 4270234 | 2026-12-05 04:51:12Z |
| 44863517943 | `14691205430` | `qfli-git-android-194a6c9dd70873a472e441b67875766541572372` | 5226940 | 2026-12-05 03:57:03Z |
| 44863517943 | `14690798370` | `qfli-git-ios-194a6c9dd70873a472e441b67875766541572372` | 5007185 | 2026-12-05 03:57:17Z |
| 44863517943 | `14690599001` | `qfli-git-ohos-194a6c9dd70873a472e441b67875766541572372` | 4270234 | 2026-12-05 03:58:03Z |

Historical API-reported archive SHA-256: Android `6b5176e879037e0c3b91c9361ac37353933712d4d2b57e67c5ab2ac094d4af9f`; iOS `71eb72592b0844ace14138992372e4e38677a40c4d36025f68ee720977c73b72`; OHOS `54938b99f1a4be2d72cced3438a629e4a557e9cd643c21eee6558ab8081541c1`. These are **archive**, not lock-file payload digests.

## Durable release currently available

Only listed release: ID `451234691`, `native-v0.1.1`, published **2026-11-19 11:12:14Z**, not draft/prerelease. Annotated tag object `f7822dff529b085774144004af90af28a77dce87` resolves to commit `85406ecf4e299c4ca0606b3b70540ca386dad6f0`; its Git tag verification reports unsigned. That is not an installer-signing assessment.

| Asset ID | Exact release asset name | Bytes |
| --- | --- | ---: |
| `767375407` | `qfli-git-android-85406ecf4e299c4ca0606b3b70540ca386dad6f0.zip` | 2475469 |
| `767375406` | `qfli-git-ios-85406ecf4e299c4ca0606b3b70540ca386dad6f0.zip` | 2285309 |
| `767375405` | `qfli-git-ohos-85406ecf4e299c4ca0606b3b70540ca386dad6f0.zip` | 1805220 |
| `767375412` | `SHA256SUMS` | 383 |

No desktop/app-installers assets exist in this release listing. It predates current API 3 and is not an eligible substitute for the committed lock. Release immutability and archive-level signatures/attestations were not established; existing release job permits asset `--clobber`.

## Current API-3 lock identity: preserve, do not silently repin

- At API main, `native_libs.lock.json` Git blob is `1a7428add5902ce7d4ae48106bdf24a732aae48c`, 11314 bytes; API content ID matches local `origin/main` text. Schema **2**, API **3**, **29 required exports**, ten file records (seven libraries and three generated plists).
- Contract SHA-256: `d12d803c7ec7fc6d6ccb3d3abbb705b9748452da1873de86a699e37459c4486a`; contract Git blob `1b45ab766a23fffb4f549bce37911d6f251e97bc`.
- Source is commit `194a6c9dd70873a472e441b67875766541572372` for Android/OHOS/iOS, run `44863517943`, `release=null`; upstream libgit2 **1.9.7**, mbedTLS **3.6.8**, CA bundle **2026-11-05**.
- All per-file sizes/SHA-256 and platform checks remain authoritative. Newer `697291a` artifact names do **not** authorize replacement, even where archive sizes match. Exact locked bytes must remain reproducible, or an explicit reviewed new lock is needed.
- Existing importer verifies manifests but rewrites the lock; release import is not read-only lock hydration and does not enforce its `--commit` argument there (inherited hygiene audit). No durable API-3 release/clean-checkout hydration was demonstrated.
- Unified coordinator forbids generated native payloads in new migration commits; hygiene audit says removing them first breaks current packaging. This is an unresolved **planning dependency**, not permission to keep forbidden payloads in the final migration or to delete them now: prove durable producer/consumer hydration before planned untracking, preserve source/templates/lock and recovery provenance.

## Signing/runtime caveats and future migration evidence required

- Refreshed repository Actions secrets metadata: **0 repository secrets**. Environment/organization secrets or external signing services were not inspected; production signing cannot be declared configured or absent globally.
- Android debug build is not production signing; prior audit says example release also uses debug signing. iOS `--simulator --no-codesign` proves no device IPA. macOS notarization and Windows installer trust remain app-owned/unverified.
- OHOS native CI uses OpenHarmony 5.0 native SDK; example configuration targets HarmonyOS 5.1/API 18 with empty signingConfigs (inherited audit). Historical unsigned spike HAP is neither current full-plugin nor device-runtime evidence.
- Existing iOS integration exercises local file:// Git flow, not authenticated HTTPS/concurrent TLS. No new device/emulator execution or packaged-library loading was established by this metadata refresh.
- Workflow text refresh confirms no PR trigger; mobile producers can run after host failure via `!cancelled()`. Tag release needs only the three mobile jobs and does not explicitly require their success, host/Dart/lock/examples; download-all may include host artifacts. Do not treat release publication as all-checks-green validation.
- **Future, not performed:** durable exact/API-reviewed assets + strict read-only lock hydration; cloud clean-source checks before payload removal; Windows/Linux/macOS producers/adapters/package loading; Android runtime and OHOS cloud packaging/runtime; app-owner six installers and signing evidence; new post-migration SHA/run/job/artifact/expiry records.
- All refreshed runs above precede this migration. No migration push, clean-source run, E-drive HEAD/tree comparison, target handover ACK, or six-platform final acceptance was performed by this peer. Do not promote baseline rows into new migration-validation results.

## Evidence locator / unverified boundary

Fresh read-only `gh api` endpoints under `repos/azurekiln2333/qflistudio-git`: `branches/main`, `commits/main`, `releases`, tag ref/object, `actions/workflows`, `actions/workflows/native.yml/runs`, each listed run plus `/jobs` and `/artifacts`, failed check `/annotations`, `actions/secrets` count, and main lock content metadata. Local text: `git show origin/main:{.github/workflows/native.yml,native_libs.lock.json,tool/ci/native_contract.json}`; ref/status only, no fetch.
No archive content, signatures, current consumer pins/workflows, device state, or target checkout was independently verified. Existing `ci.md`/`hygiene.md` retain detailed source anchors and implementation proposals; this report is their bounded current-state/provenance supplement.
