# Repository hygiene and cloud hydration audit

Research only, 2026-11-26. Baseline: local `main` = `95cb99b`; locally available `origin/main` = `697291a` (11 commits ahead). Read files, Git metadata and GitHub release/artifact metadata only. No builds, tests, dependency installs, artifact downloads, merges, commits, pushes or deletions performed. Only this report was written.

## Decision

**Keep the intentional native payloads until a producer/consumer cloud hydration path works from a clean source checkout.** API v3 lock digests are required. Removing the tracked binaries first breaks current install checks and mobile packaging; moving them to LFS is not the requested source-only transition.

## Durable source and Trellis preservation

- `origin/main` already contains the newer native implementation, header, bindings, smoke coverage and source helpers missing from stale local `main`. Preserve these through integration, particularly `tool/ci/check_library.py`, `tool/ci/check_native_install.py`, `tool/ci/native_contract.json`, the Mach-O/export checker tests, `tool/import_artifacts.py`, `tool/ci/collect_artifacts.py`, `native/CMakeLists.txt`, `native/src/qfli_git.c`, `native/include/qfli_git.h` and `native/test/smoke.c`. They are source, not disposable build output.
- Preserve any additional missing native source/helper identified by source/app coordination before cleanup. Do not apply directory-wide removal to `native/`, `tool/`, platform source/configuration, headers, tests, templates or licenses. This audit did not establish an additional missing helper filename and does not invent one.
- Examined all 16 registered D-drive worktrees plus the known E-drive repository at `E:/MyNewProjects/QFLIProjects/qflistudio-git`.
- No ignored files under `.trellis/tasks/`, `.trellis/workspace/` or `.trellis/spec/` were found in those checkouts. No dirty tracked Trellis files were found. The current migration task and concurrently arriving planning/research artifacts are untracked in the main worktree: **main must explicitly stage the complete task after agents finish**.
- The remote-tracking main tree contains 26 task files, 17 spec files and all three workspace files: `.trellis/workspace/index.md`, `lcy/index.md`, `lcy/journal-1.md`. All Trellis-changing commits reachable from local refs are already ancestors of `origin/main`; older worktree versions of the backend index and implementation document are not missing progress to overwrite main with.
- Five local commits are not ancestors of `origin/main`: `26f719f` (`dv/pi-a`, `DEVICE_REPORT.md`) and `42c81d8`, `020236f`, `4f71d98`, `0572917` (`xc/pi-a..d`, each `CROSS_CHECK.md`). The four cross-check topics already have separate collected reports under `.trellis/tasks/11-19-git-ci-validation/research/cross-check/`; content identity was not established. Preserve each branch's original report/history rather than allowing same-name files to overwrite one another. The device report has no corresponding collected device report in the inspected research listing.
- `wt/pi-c` has untracked `assets/cacert.pem` and `pubspec.lock`. Its CA blob differs from `origin/main` (`7c6fab7…` versus `4a38c72…`): do not overwrite the current pinned CA bundle with it without provenance review. The old lockfile is not automatically authoritative. No other non-Trellis untracked paths appeared in the inspected worktree status snapshots.
- Other task research files were changing concurrently. This is a snapshot, not permission to delete anything outside the assigned report.

## Ignore rules, LFS and checkout completeness

- Root `.gitignore` already excludes native build/download trees, `dist/`, Dart/Flutter build state, OpenHarmony dependency/build caches, Python bytecode, logs and local properties. Platform-specific ignore files cover Gradle, CocoaPods, Xcode and Hvigor generated state.
- `.trellis/.gitignore` appropriately excludes developer identity, runtime pointers/sessions, agent runtime, temporary/backup files and Python caches. It does **not** exclude task PRDs/designs/plans/research, journals or specs. Keep that separation; do not add blanket `.trellis/`, `tasks/`, `workspace/` or `spec/` exclusions.
- Existing ignored files in the main checkout are identity/session runtime and Python caches, not hidden durable Trellis progress. Credential file contents were not inspected.
- No LFS filters appear in the inspected attributes; `git lfs ls-files` is empty and there is no tracked `.lfsconfig`. Current mobile libraries are ordinary Git blobs. Do not introduce LFS merely to hide generated outputs.
- No tracked symlinks (`120000`) or gitlinks/submodules (`160000`) were found across inspected local/remote refs. D and E set `core.symlinks=false`; this is not currently losing tracked links. Framework payloads here are regular files.
- Both repositories report non-shallow clones, no configured partial-clone/promisor mode, and no missing objects from `git rev-list --objects --all --missing=print` with lazy fetching disabled. D has no skip-worktree entries; neither inspected configuration enabled sparse checkout. This checks completeness for locally known refs, not undiscovered server refs.
- E is already at `697291a`, has no durable Trellis differences from `origin/main`, and has the three listed tags. Its only local branch is main; D holds the additional local branch histories. Preserving those refs/history remains a main-agent integration responsibility.

## Intentional native payload inventory

`origin/main` tracks seven native binaries (14,029,196 bytes), plus three generated XCFramework plists. These are deliberate CI imports, not stray build caches:

| Payload | Bytes |
|---|---:|
| `android/src/main/jniLibs/arm64-v8a/libqfli_git.so` | 1,819,248 |
| `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so` | 1,333,740 |
| `android/src/main/jniLibs/x86_64/libqfli_git.so` | 1,906,112 |
| `ohos/libs/arm64-v8a/libqfli_git.so` | 2,166,616 |
| `ohos/libs/x86_64/libqfli_git.so` | 1,944,568 |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | 1,587,768 |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | 3,271,144 |

No tracked native build directory, downloaded upstream source archive, JAR/AAR, HAP/HAR or similar generated artifact was found by the extension/path audit. Keep `.gitkeep` files, platform packaging source, `native/ios/Info.plist.in`, `third_party/versions.json`, licenses and `assets/cacert.pem`; the CA bundle is an intentional packaged, checksum-pinned text asset.

## Current artifact / lock / loading contract

- `native_libs.lock.json` on `origin/main` is schema 2, API v3, with ten file records, per-file SHA-256/size, per-platform checks and one source commit: `194a6c9dd70873a472e441b67875766541572372`.
- Native contract SHA-256: `d12d803c7ec7fc6d6ccb3d3abbb705b9748452da1873de86a699e37459c4486a`. The lock points to Actions run `44863517943`, not a release. Keep all payload/plist digests and contract/export checks; do not weaken them to make an empty checkout pass.
- GitHub metadata confirms the three API v3 run artifacts exist and were not expired at inspection, but expire on **December 5, 2026**. A run URL alone is not durable distribution.
- The only release returned by the GitHub releases API was `native-v0.1.1`, whose three asset names reference `85406ecf4e299c4ca0606b3b70540ca386dad6f0`, not the API v3 producer. Do not hydrate the current bindings from that older release.
- `collect_artifacts.py` creates checked manifests. `import_artifacts.py` verifies contract, source commit when supplied, file sizes and SHA-256, then copies platform payloads and **rewrites** the lock. iOS import replaces the XCFramework as a unit. Local-directory imports require a full commit and HTTPS producing-run provenance.
- Release import currently discovers an asset by platform prefix, and does not implement read-only lock hydration. It also does not apply `--commit` to the release-import path. A manifest's internally consistent digest is not a replacement for comparing against the committed API v3 lock.
- `check_native_install.py` currently requires every locked file on disk, all mobile payloads/checks, matching contract/header/Dart versions and the pinned CA bundle. Its current native-lock CI job assumes checkout contains the installed payloads.
- Android Gradle packages `src/main/jniLibs`; CocoaPods vendors `Frameworks/qfli_git.xcframework`; OpenHarmony uses `ohos/libs`. Runtime loading uses `libqfli_git.so`, the iOS framework path, or `QFLI_GIT_LIBRARY`. There is no runtime downloader or automatic mobile build fallback.
- Existing cloud example Android/iOS jobs already download and import same-run artifacts before packaging. Host FFI tests already consume the host library built in the same run. These are useful transition foundations, but not a durable downstream clean-checkout hydration contract.
- README contradicts itself: it says to commit libraries/lock, then says binaries are not committed. Correct it with the actual staged policy, rather than deleting working payloads to match obsolete prose.

## Minimal source-safe transition for main to implement

1. **Preserve/integrate first.** Retain native source/helpers, all branch/report history and the API v3 lock. Keep current tracked payloads throughout producer/consumer development.
2. **Make API v3 distribution durable in cloud.** Publish the exact checked API v3 artifacts to a durable release, or rebuild a deliberately chosen native revision in Actions and publish a reviewed new lock. Pin producer commit, contract, platform/ABI set and immutable asset identity; keep existing per-file digests. Do not silently substitute older release assets or merely extend an expiring Actions URL.
3. **Separate hydration from lock generation.** Add a consumer mode/helper that reads the committed lock, fetches only the pinned cloud artifacts, verifies provenance/contract and every required file's digest/size, stages extraction safely, and installs payloads without rewriting the lock. Preserve the existing importer as an explicit lock-generation workflow. Missing platform/ABI, mismatch, unavailable source and partial hydration must fail clearly.
4. **Wire cloud consumers before deletion.** Hydrate before native-install checks and every downstream mobile package build, including source/path dependency checkouts. Keep native producer jobs independent of checked-in payloads and keep same-run host/native contract checks. Verify from clean source-only checkouts in GitHub Actions; no local builds/tests or dependency installs.
5. **Gate removal on cloud success.** Only after working producer/consumer hydration is demonstrated, untrack the seven exact library paths above and the three generated plists under this one XCFramework. Keep source templates and `.gitkeep` markers. Do not erase history, tags or whole platform/native directories.
6. **Then add narrowly scoped root ignores:**

   ```gitignore
   /android/src/main/jniLibs/*/libqfli_git.so
   /ohos/libs/*/libqfli_git.so
   /ios/Frameworks/qfli_git.xcframework/
   ```

   Do not use global `*.so`, `*.a`, `*.zip` or `Frameworks/` ignore rules that can conceal unrelated intentional inputs. Existing `.gitattributes` binary/LF rules can remain; retain contract/lock/CA LF normalization and journal union merging.
7. **Document and retain recovery.** README must say source checkouts require cloud hydration, distinguish CI lock generation from consumer hydration, and identify the pinned durable artifact source. Keep the previous payload-bearing commit/release reachable as rollback; no cleanup should remove that recovery path.

## Handoff blockers

- No binary deletion before successful clean-checkout cloud hydration.
- No loss of missing native source/helper files during integration.
- No downgrade from API v3 or weakening/removal of lock digests.
- No migration-task artifacts, distinct branch reports or journals left only on local disk.
- No credentials/runtime caches included when staging durable Trellis history.
