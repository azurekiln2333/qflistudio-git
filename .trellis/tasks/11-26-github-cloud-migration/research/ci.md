# Plugin six-platform CI audit

Audit: 2026-11-26. Research only; no local build, test, dependency install, artifact download, Git mutation, or implementation performed. Only this report was written.

## Baseline and ownership

- Repository: `azurekiln2333/qflistudio-git`; GitHub API main and local `origin/main` both resolve to `697291a27818612ae9dc53d83d4f99fa5887908e`.
- Local main was `95cb99b538422de18e9a6dca906791f67294452e`, 11 commits behind. Findings use `git show origin/main:<path>`, not the stale working-tree workflow.
- Plugin owner supplies native libraries, FFI adapters, contract/manifests, and plugin/example validation. App owner `w65:p1` owns full six-platform `app-installers.yml` and distributable application installers.
- Preserve existing app/core pins until the replacement hydration contract is implemented and both producer and consumer cloud runs are green. Do not change consumers merely because new native artifacts exist.

## Existing coverage: not six-platform support

| Platform | Native output / ABI | Flutter adapter and packaging | Current cloud evidence |
| --- | --- | --- | --- |
| Linux | Host `libqfli_git.so`, runner x86_64 | No `linux/`, no plugin declaration; only `QFLI_GIT_LIBRARY` override | Host smoke, native contract, real FFI Dart tests pass; no desktop bundle |
| Windows | No supported build target / artifact | No `windows/`, no plugin declaration or default DLL loader | No Windows job or runtime evidence |
| macOS | CMake has Apple support, but host shell script is incomplete for dylib output | No `macos/`, podspec, plugin declaration, or default dylib loader | macOS runner builds iOS only; no macOS native/desktop job |
| Android | `libqfli_git.so`: arm64-v8a, armeabi-v7a, x86_64; Android API 24 | Declared `ffiPlugin`; Gradle carries `android/src/main/jniLibs/<abi>/` | All three libraries/exports/16-KiB alignment green; debug example APK build exists, no emulator integration job |
| iOS | Dynamic xcframework: device arm64; simulator arm64+x86_64; minimum iOS 13 | Declared `ffiPlugin`; CocoaPods embeds `ios/Frameworks/qfli_git.xcframework` | Library/metadata/export checks, simulator build and actual integration test green; no signed device IPA |
| OHOS | `libqfli_git.so`: arm64-v8a, x86_64; 16-KiB alignment | Declared `ffiPlugin`; HAR carries `ohos/libs/<abi>/` | Native cross-build/checks green; no cloud Flutter HAP build or runtime test |

Desktop adapters do **not** already exist: `git ls-tree` found none of `windows/`, `linux/`, `macos/` or their `example/` counterparts at any enumerated local/remote branch tip; `git log --all --` those paths returned no commits. A host library override is not a packaged desktop adapter.

Source anchors: `pubspec.yaml`, `lib/src/library.dart`, `android/build.gradle`, `ios/qfli_git.podspec`, `ohos/{build-profile.json5,oh-package.json5}`, `tool/build_native.sh`, `native/CMakeLists.txt` at the baseline SHA.

## Exact existing jobs and gates

Only one GitHub workflow was listed: `.github/workflows/native.yml` / **Native libraries** (workflow ID `423534266`).

- `host-smoke` / **Host smoke test**: Ubuntu 24.04; Python CI-script unittests, shell syntax, pinned source fetch, native build, export contract, C smoke; uploads the same-run Linux library.
- `dart-checks` / **Dart analyze and tests**: requires successful host job; Flutter 3.41.x stable, plugin format/analyze/tests with that library; example analyze/widget tests. These now include real FFI tests, contrary to the stale README.
- `android` / **Android (3 ABIs)**: NDK `28.2.13676358`; build, collect, manifest/export/alignment checks, upload.
- `ohos` / **OpenHarmony (2 ABIs)**: checksum-pinned public OpenHarmony 5.0 native SDK; build/check/upload only.
- `ios` / **iOS (device and simulator)**: macOS 15; framework builds, required plist keys, xcframework, export checks/upload.
- `native-lock` / **Contract, bindings and native lock**: header/Dart/contract agreement; schema-2 lock/payload hashes. A schema-not-2 warning/skip escape still exists although current lock is schema 2.
- `example-android` / **Example Android APK**: imports same-run Android libraries, installs included-build Maven init script, builds `flutter build apk --debug`; does not upload APK or execute integration test.
- `example-ios` / **Example iOS simulator build and test**: imports same-run framework; `flutter build ios --simulator --no-codesign`; boots iPhone simulator; executes `integration_test/flow_test.dart`; does not upload app archive.
- `release` / **Publish release artifacts**: native-v* tags only; needs android/ohos/ios, downloads all artifacts, zips each directory, publishes with job-scoped contents:write.

Triggers: pushes to main, integration/**, release/**; native-v* tags; manual dispatch. No pull-request trigger.

Important gate defect: mobile native jobs deliberately use `if: !cancelled()` after host; release likewise uses `!cancelled()` and only lists the three mobile producers. Release can run despite failed native dependencies and does not require host, Dart, lock, or example checks. Download-all can also pick up the host test artifact; use an explicit release-platform allowlist, not every artifact directory.

## Actual GitHub runs (API inspected, not locally reproduced)

| Run / UTC date | SHA / branch | Result and meaning |
| --- | --- | --- |
| `44872145265`, 2026-11-21 05:42 | `697291a`, main | **Failure only in Example Android APK / Build example APK**. Host, Dart, lock, Android native, OHOS native, iOS native and iOS simulator integration all passed; release skipped (not tag). |
| `44867887807`, 2026-11-21 04:48 | `697291a`, release/studio-git-ui-20261120 | **Success**: every non-release job above passed, including Android example and iOS integration; release correctly skipped. Same exact commit as failing main run. |
| `44865940447`, 2026-11-21 04:24 | `e6d0173`, release branch | Host library build failed; Dart skipped. Mobile native jobs and both example jobs passed. Subsequent baseline adds host `_GNU_SOURCE` visibility fix. |
| `44863517943`, 2026-11-21 03:55 | `194a6c9`, integration/clone-progress-native-20261121 | Overall failure: CI-script check, header/bindings contract check and iOS integration; all three native mobile producers passed. This is the provenance run recorded by the current committed payload lock. |
| `44514336239`, 2026-11-19 | `95cb99b`, main | Older success; does not establish current API-3 or desktop support. |
| `44512209676`, 2026-11-19 | `85406ec`, native-v0.1.1 tag | Successful tagged workflow; GitHub release/assets exist. Older release, not current contract. |

Latest Android failure annotation: Flutter included Gradle build could not resolve Kotlin **2.0.21** stdlib/plugin API/plugins BOM from Maven Central/plugin portal; plugin-loader configuration failed before app compilation. Same-SHA success supports a dependency-resolution/transient hypothesis, not a proven source regression. Retain the existing `tool/ci/android-maven-central.init.gradle`; first retry in cloud, preserve diagnostics, then consider a bounded dependency-resolution retry. Do not change Kotlin/Flutter blindly.

Host job has four failure-level annotations from intentionally failing collector unit-test fixtures (bad alignment, missing export, wrong ABI set, unwanted export), yet the job passed. Do not count annotation severity alone as four production failures; remove expected fixture annotation noise separately.

Evidence URLs: `https://github.com/azurekiln2333/qflistudio-git/actions/runs/<run-id>`; latest Android check annotations were read via `gh api repos/azurekiln2333/qflistudio-git/check-runs/136749389939/annotations`.

## Artifact lifecycle and hydration boundary

- Each mobile artifact carries schema-2 `manifest.json`: platform/ABIs, source commit, API version, exact exports/contract digest, upstream versions, file sizes/SHA-256, licenses and checks.
- `tool/import_artifacts.py` verifies contract and bytes, imports only android/ohos/ios, and writes `native_libs.lock.json`. Its platform allowlist, destination mapping, and `check_native_install.py` all need desktop extension; changing workflow matrix alone is insufficient.
- Current committed lock: API **3**, 29 required exports, source `194a6c9dd70873a472e441b67875766541572372`, provenance run `44863517943`; all three mobile libraries are tracked despite README claiming only .gitkeep files.
- Baseline successful run `44867887807` has host/Android/iOS/OHOS artifacts; metadata says unexpired and expiry **2026-12-05** (14-day retention). No example APK/app artifacts are uploaded. These are temporary CI outputs, not durable consumer pins.
- Only listed release: **native-v0.1.1**, published 2026-11-19; Android/iOS/OHOS zip assets named with source `85406ecf4e299c4ca0606b3b70540ca386dad6f0`, plus `SHA256SUMS`. No desktop libraries or application installers. It predates API 3; do not hydrate current bindings from it.
- New producer contract should retain exact source SHA, API/contract digest, platform+ABI, hashes/licenses and provenance; add stable six-platform release asset names and an explicit consumer-supported schema. Consumer must reject wrong SHA/API/ABI/missing platform, and verify packaged payload hashes.
- Coordinate schema/platform names with `w65:p1`; prove producer release and consumer hydration/package checks green before updating app/core pins. Prefer immutable release provenance over expiring run-artifact references.

## Minimal ordered implementation plan (recommendations only)

1. Advance plugin work from origin/main, preserving concurrent branch work. Keep mobile jobs and the `_GNU_SOURCE` host fix; add PR coverage and a required final success gate.
2. Extend native builders for Linux x64, Windows x64 and macOS (declare arm64/x86_64 scope explicitly). Keep Linux same-run host FFI validation; add Windows/macOS native+FFI jobs, not merely an OS label matrix.
3. Fix concrete portability boundaries: host script hardcodes `.so` in strip/report paths although Apple CMake emits `.dylib`; smoke RPATH is ELF `$ORIGIN` rather than Apple `@loader_path`. Add per-platform filenames and loader paths.
4. Windows needs real compiler/toolchain work: build script/CMake use GCC/ELF flags; non-Apple linker branch assumes ELF; mbedTLS build and compile-time check require pthread locking; C smoke uses pthread/unistd/mkdtemp. `_WIN32` dllexport already exists in the public header, but this does not solve build/thread/temp/runtime dependency portability. Choose and cloud-validate MinGW+pthread compatibility or a native Windows threading implementation; do not disable TLS locking to get green.
5. Add native prebuilt-carrying adapters `linux/`, `windows/`, `macos/`, corresponding pubspec `ffiPlugin` declarations, and default loader branches for bundled `.so`/`.dll`/`.dylib`. Linux/Windows CMake bundled-library declarations and macOS podspec must package imported outputs without compiling native sources on consumer machines. Add example desktop runners in cloud; test without `QFLI_GIT_LIBRARY` to catch broken adapter packaging.
6. Extend `collect_artifacts.py`, `import_artifacts.py`, `check_library.py`, `check_native_install.py` together: Linux ELF (no mobile alignment requirement), macOS thin/universal Mach-O, Windows PE/export inspection; consistent manifests/destinations, all six required payloads, no format silently skipped. `check_library.py` currently accepts ELF/thin Mach-O only, not PE or fat-Mach-O magic.
7. On cloud runners: compile/contract-check each native library; execute real FFI tests per desktop OS; execute existing flow fixture on iOS, add Android emulator, and desktop integration (Linux needs virtual display). This fixture is local file:// clone/branch/conflict/merge/push, not proof of authenticated HTTPS/concurrent TLS; add a separate controlled HTTPS gate if required. C smoke HTTPS portion is optional and workflow supplies no URL.
8. Add OHOS Flutter packaging on a pinned Flutter-OHOS + compatible full SDK/hvigor toolchain; existing installer extracts only native SDK, not an app builder. Inspect HAP contents and contract symbols in cloud. Report unsigned-package success separately from signed installation/runtime success.
9. Upload bounded example smoke packages/logs if useful; let app owner handle complete installers. Gate native release on every required build/test/contract result, explicitly require producer success, publish only declared platform artifacts plus hashes, and remove schema-not-2 success escape after migration.

## Signing and remaining blockers

- GitHub Actions repository secrets API returned **0 repository secrets**; environment/organization secrets and external signing services were not inventoried. Do not claim production signing is configured.
- Android example debug APK needs no production secret; even its release build type currently uses debug signing. Production AAB/APK signing/keystore belongs to the app workflow.
- iOS simulator needs no distribution credentials and is proven green. Installable device IPA requires app-specific signing identity/private key, provisioning profile, team/bundle ID and export configuration; example has no DEVELOPMENT_TEAM. Native xcframework success is not device-install evidence.
- macOS unsigned test app can validate adapter loading; distributed notarized app/DMG needs the app owner's signing/notarization setup. Windows portable test bundle can be unsigned; trusted signed installer likewise needs app-owned signing configuration. No installer exists here for either.
- OHOS example declares signingConfig `default` but `signingConfigs: []`, HarmonyOS compatible SDK 5.1/API 18, versus current native CI OpenHarmony 5.0 SDK. Full compatible app SDK/toolchain and signing profile/certificate/key material remain unresolved.
- Historical tracked OHOS research proves only a tiny spike library was included in an **unsigned HAP**; no OHOS device was available and signing blocked installation. It is not a cloud run, not current full-library runtime evidence, and not a six-platform acceptance pass.
- Honest final status: three mobile native producers plus Linux host tests exist; Windows/macOS desktop and all desktop adapters are implementation gaps; Android example latest run needs cloud retry/diagnosis; OHOS cloud app/runtime and production signing remain blockers. Do not label six-platform install validation complete.
