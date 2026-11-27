# Branch and registered-worktree audit

Snapshot: **2026-11-26 19:06:54 +08:00**, with initial inventory at 18:48 +08:00. Read-only Git/file inspection and GitHub branch API; no fetch, build, test, dependency installation, merge, commit, push, deletion, or artifact download. This report is the sole repository write by this researcher. Concurrent task/report edits by the coordinator are expected.

## Decision summary

- **16 local branches / 16 registered worktrees; all paths exist and were inspected.** No tracked modifications, staged changes, in-progress merge/rebase/cherry-pick, worktree locks, or stashes found. Exactly two worktrees have nonignored untracked files: primary `main` and `wt/pi-c` (details below).
- Baseline `refs/remotes/origin/main` = `697291a27818612ae9dc53d83d4f99fa5887908e`. Local `main` = `95cb99b538422de18e9a6dca906791f67294452e`, **11 behind / 0 ahead**, so a fast-forward is possible after preserving concurrent task files.
- **Five local branch tips are not ancestors of origin/main:** `dv/pi-a`, `xc/pi-a`, `xc/pi-b`, `xc/pi-c`, `xc/pi-d`; each has exactly one ancestry-unique, documentation-only commit. The other 11 tips are already ancestors/equal. No unmatched remote branch tip.
- `dv/pi-a` contains the genuinely missing **cancelled-device-check record**. The four `xc/*` reports are **byte-identical to reports already relocated into Trellis** by `68327e311b33ad0f996febe23c782d2db48a46e2`, but their original commit identities are not in main ancestry. Naive consecutive merges conflict because all four add different root `CROSS_CHECK.md` files.
- Clean shared Studio worktree is already at the exact origin/main tip. Do not reset or change its checked-out branch while other Studio work may use it.

## Exact local refs, ancestry and worktrees

Every ref in this table has prefix `refs/heads/`. `B/A` means commits behind/ahead of the pinned origin/main (`git rev-list --left-right --count origin/main...<ref>`), not file differences. Worktree aliases: `ROOT` = `D:/MyNewProjects/qfli_git`; `WT` = `D:/MyNewProjects/_wt/qfli_git`; `STUDIO` = `D:/MyNewProjects/_wt/studio-git-integration/qfli_git`.

| Ref | Exact tip | B/A | Worktree | Nonignored status |
| --- | --- | --- | --- | --- |
| `main` | `95cb99b538422de18e9a6dca906791f67294452e` | 11/0 | `ROOT` | Current task files untracked |
| `dv/pi-a` | `26f719f05387ed3e4dcf43d73d603f90fe1b2e8d` | 11/1 | `WT/dv-a` | Clean |
| `fx/pi-a` | `4ebbefcbaa79be14e7403f9d7ee7e1a359bcbde3` | 45/0 | `WT/fx-a` | Clean |
| `fx/pi-b` | `9dfd09eacc569dc8278e927b0597266e31fdbf3d` | 49/0 | `WT/fx-b` | Clean |
| `fx/pi-c` | `29195f87111e9be25468d7e57ebb74f148cfe19b` | 49/0 | `WT/fx-c` | Clean |
| `fx/pi-d` | `cff1edb66d909eb27d5952901e18abcf735a4340` | 47/0 | `WT/fx-d` | Clean |
| `integration/git-ci` | `89e656bd2c9f879c4fc7e6a0a343e17dc7d0f84a` | 9/0 | `WT/integration` | Clean |
| `wt/pi-a` | `c5bd21991d800be87b1b3b2871fe751e1bc92721` | 79/0 | `WT/pi-a` | Clean |
| `wt/pi-b` | `6d18e9f30578448f5ed60f1f4485a273c4461ae5` | 73/0 | `WT/pi-b` | Clean |
| `wt/pi-c` | `362d2521401f5b58d56e2b58c073e6d57410463a` | 78/0 | `WT/pi-c` | Two untracked files |
| `wt/pi-d` | `d5097f4dc157504ac5c633f81e7dbe11c2522f19` | 79/0 | `WT/pi-d` | Clean |
| `xc/pi-a` | `42c81d86b91664fb3a1b5642deff47b33d003402` | 58/1 | `WT/xc-a` | Clean |
| `xc/pi-b` | `020236f4c6232def180eabb2974e15f7669e2ea1` | 58/1 | `WT/xc-b` | Clean |
| `xc/pi-c` | `4f71d98dd4d02c122ed1fe464f2be34a92ef5a73` | 58/1 | `WT/xc-c` | Clean |
| `xc/pi-d` | `057291768808f86d07614da7a688a5f08c595fa9` | 58/1 | `WT/xc-d` | Clean |
| `release/studio-git-ui-20261120` | `697291a27818612ae9dc53d83d4f99fa5887908e` | 0/0 | `STUDIO` | Clean |

Only `main` has an upstream configured (`origin/main`). All worktrees share the same common Git directory, `ROOT/.git`, and same single remote; there are no per-worktree remotes/config.worktree files found. The 15 linked-worktree administrative directories were checked for operation/lock state.

## The five unmatched commits

### Cancelled Android device check — genuinely missing

`26f719f05387ed3e4dcf43d73d603f90fe1b2e8d` (`dv/pi-a`), subject `docs: record the cancelled Android device check`, adds only `DEVICE_REPORT.md`: **97 lines, 5,574 bytes**, blob `3fc00cf82948d50d74d8992f8e1c5f431b210272`. No identical blob exists anywhere in origin/main's tree; `git cherry -v origin/main dv/pi-a` reports `+`.

The record explicitly says the local-device verification was cancelled when the **2026-11-19 no-local-build/test/emulator/adb rule** took effect. It distinguishes historical steps 1/2/5 from **unverified steps 3/4** and must not be represented as complete validation. It contains a device identifier and references `evidence/android/*` logs/screenshots. That evidence directory is **absent** from `WT/dv-a`, and no evidence files were committed by this branch. Preserve the report as historical progress, not as proof that the missing UI/remote-flow checks passed. No new device work is recommended.

### Four cross-check reports — content already included, ancestry missing

Each commit adds only root `CROSS_CHECK.md`. `git cherry -v origin/main <branch>` reports `+` for all four because relocation changes the patch paths; this is **not** evidence that their report content is missing. Exact blob equality proves the copied content already exists in origin/main under `.trellis/tasks/11-19-git-ci-validation/research/cross-check/`:

| Original commit / branch | Existing destination | Identical blob | Bytes |
| --- | --- | --- | --- |
| `42c81d86b91664fb3a1b5642deff47b33d003402` / `xc/pi-a` | `a-checks-dart.md` | `0d37c2bdbddcc0cc4d8220de996c516ea01e37a6` | 8,737 |
| `020236f4c6232def180eabb2974e15f7669e2ea1` / `xc/pi-b` | `b-checks-example.md` | `a708285eeec33bf89a0400cb8431cdb7022d1974` | 11,292 |
| `4f71d98dd4d02c122ed1fe464f2be34a92ef5a73` / `xc/pi-c` | `c-checks-native.md` | `2c4cc4bb26521dd85052dccc5726a1cfb7a17e3f` | 13,702 |
| `057291768808f86d07614da7a688a5f08c595fa9` / `xc/pi-d` | `d-checks-ci.md` | `b467d3d172602da8ec287de90f652b4e9ae8b969` | 9,543 |

They were imported together by `68327e311b33ad0f996febe23c782d2db48a46e2` (`docs: record round 2 cross-check reports`), not conventional path-identical cherry-picks. None has unique code changes.

## Dirty worktrees — exact nonignored files

No tracked file is modified anywhere. At the final snapshot, `ROOT` has the following **untracked** task files (relative to ROOT):

| File | Bytes at snapshot |
| --- | ---: |
| `.trellis/tasks/11-26-github-cloud-migration/check.jsonl` | 0 |
| `.trellis/tasks/11-26-github-cloud-migration/implement.jsonl` | 0 |
| `.trellis/tasks/11-26-github-cloud-migration/prd.md` | 5,227 |
| `.trellis/tasks/11-26-github-cloud-migration/research/coordination.md` | 1,994 |
| `.trellis/tasks/11-26-github-cloud-migration/task.json` | 768 |

This `research/branches.md` is an additional expected untracked file after writing. The coordinator is editing the task concurrently; recheck rather than assuming this remains exhaustive.

`WT/pi-c` has exactly:

- `?? assets/cacert.pem` — **182 bytes**, SHA-256 `9221053344d8bbbf568d0bc0fd30952dac9cabd8c767f55df2a0b94158ba4910`. Read content explicitly says it is a local analyzer/test **placeholder**, replaced during builds, and **“Do not commit this file.”** It differs from the actual tracked CA asset in origin/main. Do not copy it over main's asset; advancing this old worktree may encounter an untracked-file collision.
- `?? pubspec.lock` — **8,554 bytes**, SHA-256 `e4615dfae25a37265b9ec53d25fbf8a33affab2e95aab5f17dfad28e9a80ae05`. Same bytes as ignored lockfiles in `fx-c`, `fx-d`, `integration`, and `xc-a`; newer main intentionally ignores `pubspec.lock` for Flutter/flutter_ohos differences. Preserve in place; not missing source.

All other 14 worktrees, **including STUDIO**, have empty normal porcelain status.

## Ignored source/progress and generated state

Ignored paths were enumerated in **every** registered worktree with `git ls-files --others --ignored --exclude-standard --directory`; directories were not recursively sized. “Clean” above does not mean an empty/disposable directory. Compact inventory (all paths relative to their worktree):

| Worktree | Ignored inventory / preservation significance |
| --- | --- |
| `ROOT` | `.trellis/.developer`, `.trellis/.runtime/`, `.trellis/scripts/common/__pycache__/`. Runtime contains two small session-pointer JSON files; machine/session state, not missing task prose. No ignored task/journal/report file surfaced. |
| `dv-a` | Example Dart/Gradle/build caches, Flutter generated Android/iOS/OHOS registrants/config, Android wrapper files, local properties, OHOS `node_modules`, `package.json`, `package-lock.json`, `example/pubspec.lock`. Referenced device `evidence/android/` absent. |
| `fx-a` | `native/build/`: **contains non-binary local helpers/progress**, not just outputs: `run_android_smoke.sh` (1,373 bytes); `tmp_patch/full.patch` (10,255 bytes), `tmp_patch/split_patch.py` (977 bytes), `tmp_patch/split/`; also native source/stage/build directories. Keep until their scratch/patch provenance is resolved; this audit does not certify every ignored patch as already integrated. |
| `fx-b` | `tool/__pycache__/`, `tool/ci/__pycache__/`. |
| `fx-c` | `.dart_tool/`, `build/`, `example/.dart_tool/`, root/example `pubspec.lock`. |
| `fx-d` | Root/example Dart caches/lockfiles; example build, Flutter generated Android/iOS/OHOS files/config, local properties and OHOS Node dependencies/package metadata. |
| `integration` | Union of Dart/example/Gradle/build caches, generated registrants/config, Android wrappers, local properties, OHOS Node/package metadata, root/example lockfiles, tool Python caches. |
| `pi-a` | `dist/`, `native/build/`. **Local source helpers exist**: `native/build/run_android_smoke.sh` (1,374 bytes), `commit-msg.txt`, `tmp-cmake/probe.cmake` (325 bytes), `probe2.cmake` (584 bytes); also downloads, upstream sources, stage, CMake probe and Android/OHOS output trees. Smoke helper is explicitly local-only and invokes CMake/adb; **read only, never run** under CLOUD ONLY. |
| `pi-b` | None. |
| `pi-c` | `.dart_tool/`, `build/`; two nonignored files detailed above. |
| `pi-d` | Flutter generated Android/iOS/OHOS registrants/config, Android wrappers/local properties/`.iml`, OHOS Node/package metadata. |
| `xc-a` | Root/example Dart caches, `build/`, root/example lockfiles. |
| `xc-b` | None. |
| `xc-c` | None. |
| `xc-d` | `tool/__pycache__/`, `tool/ci/__pycache__/`. |
| `STUDIO` | `.dart_tool/`, `native/build/` (top level `ci/artifacts/`), tool Python caches. |

The ignored OHOS `example/ohos/package.json` (127 bytes) and `package-lock.json` (649 bytes) are identical across `dv-a`, `fx-d`, `integration`, `pi-d`; explicitly excluded by `example/ohos/.gitignore` lines 14–15. Do not blanket-add generated/dependency trees to preserve progress. Conversely, do not classify ignored native helper scripts/patches as disposable caches. No ignored contents were changed or removed.

## Remotes, GitHub branches, tags, stashes and submodules

Only remote: `origin`, fetch and push URL **`https://github.com/azurekiln2333/qflistudio-git.git`**, fetch refspec `+refs/heads/*:refs/remotes/origin/*`. `gh api repos/azurekiln2333/qflistudio-git/branches --paginate` confirmed exactly these four server branches, all reported `protected: false`, matching local tracking refs:

| Exact tracking ref | Exact tip | B/A | Relation to origin/main |
| --- | --- | --- | --- |
| `refs/remotes/origin/main` | `697291a27818612ae9dc53d83d4f99fa5887908e` | 0/0 | Equal |
| `refs/remotes/origin/release/studio-git-ui-20261120` | `697291a27818612ae9dc53d83d4f99fa5887908e` | 0/0 | Equal |
| `refs/remotes/origin/integration/clone-progress-native-20261121` | `194a6c9dd70873a472e441b67875766541572372` | 2/0 | Ancestor |
| `refs/remotes/origin/integration/git-ci` | `36faeb7260359971ad0b4dd180f747afe593e466` | 10/0 | Ancestor |

`refs/remotes/origin/HEAD` also resolves to `697291a27818612ae9dc53d83d4f99fa5887908e`. No `refs/stash`, notes, replace refs or other refs appeared in the complete ref inventory; `git stash list` empty in all 16 worktrees. `git submodule status --recursive` empty; all 16 indexes and origin/main tree have **zero mode-160000 gitlinks**, and no root `.gitmodules` exists. No submodule history needs separate synchronization.

Local annotated tags (tag object → peeled commit; all peeled commits already ancestors of origin/main):

- `refs/tags/native-v0.1.0`: `ef6f3f52debf7c0e907f7b0217eb17379a777f8e` → `d2f532d5cb9f78840928da54ecae9655b5917a29`.
- `refs/tags/native-v0.1.1`: `f7822dff529b085774144004af90af28a77dce87` → `85406ecf4e299c4ca0606b3b70540ca386dad6f0`.
- `refs/tags/v0.1.0`: `85414d4d6465ff3e7769f56d62bd08d12d13e02f` → `95cb99b538422de18e9a6dca906791f67294452e`.

## Safe consolidation order — coordinator only, not executed

1. Preserve/review concurrent untracked migration-task files; recheck refs and all dirty states immediately before mutation. Use the pinned origin/main tip as baseline, not stale local main. **Fast-forward main to `697291a27818612ae9dc53d83d4f99fa5887908e`**; this already includes all `wt/*`, `fx/*`, integration and release code histories. Do not replay those older branches or overwrite newer API/cloud changes.
2. Merge `dv/pi-a` with an ordinary ancestry-preserving merge to retain `26f719f...`. Its only added path is the presently absent `DEVICE_REPORT.md`; expected no content conflict on this snapshot (not merge-tested). Coordinator may then relocate the record into the existing validation task's research hierarchy, keeping the cancelled/unverified caveats and missing-evidence disclosure. Consider device-identifier exposure before publishing.
3. For **each** of `xc/pi-a`, `xc/pi-b`, `xc/pi-c`, `xc/pi-d` (alphabetical order convenient, no dependency), explicitly preserve original commit ancestry **without reinstating the duplicate root report**. Since the one-commit diffs are report-only and destination blobs are identical, a documented **history-only `-s ours` merge per branch** is an appropriate coordinator option. This uses the *merge strategy*, not `-X ours`; do not apply it to code-bearing/unreviewed branches. Ordinary sequential merges would add then conflict over root `CROSS_CHECK.md`. Squash/cherry-pick would not satisfy the request to retain every branch's original ancestry.
4. After coordinator merges, require every local/remote branch tip in the tables to pass ancestry inclusion into resulting main; the four relocated reports must remain intact, the cancelled-device record must be retained, and no placeholder CA or local helper should overwrite production source. Commit task progress/reports only after their owners finish. **All builds/tests belong to cloud CI**; this audit ran none.

Limits of the initial audit above: no destructive cleanup, no merge simulation, no recursive cache/output size walk, no inspection outside this repository's registered worktrees. The authorized sibling-directory follow-up below expands that original scope. The initial audit establishes five missing commit identities, four already-preserved report contents, one genuinely missing historical report, and exact worktree preservation risks.

## Out-of-tree preservation addendum — 2026-11-26

Bounded follow-up inventory at **19:16–19:39 +08:00**. All relative paths in this addendum start at **`D:/MyNewProjects/_wt/qfli_git/`**, not at a Git worktree root. The named sibling handoff/briefs/tools/evidence/spike trees are outside this repository's registered worktrees, so normal repository `git status`/branch consolidation does **not** protect them. Current `origin/main` remained `697291a27818612ae9dc53d83d4f99fa5887908e`. No copying, archiving, cleanup, project-script execution, build/test, or archive opening occurred.

### Important correction: device evidence is present in a sibling tree

The earlier report correctly found no `dv-a/evidence/android/`, but the four referenced evidence files **do exist at sibling `evidence/android/`**. Keep them with the cancelled-device record; do not describe all evidence as lost. The old `briefs/device-android.md` explicitly directed screenshots to that sibling location.

| Precise path | Bytes | Preservation meaning |
| --- | ---: | --- |
| `evidence/android/step1_integration_test.log` | 998 | Historical log ends with `All tests passed!`; links to the pre-ban integration-test account, not new execution. |
| `evidence/android/step2_build.log` | 129 | Historical APK build-success log; does not itself show the separate install result. |
| `evidence/android/lockscreen_probe.png` | 8,162 | Keep as historical visual evidence, not an application-success screenshot. |
| `evidence/android/home_probe.png` | 1,690,041 | Keep as historical visual evidence; original device report says it is the lockscreen, not app UI. Image not reinterpreted in this follow-up. |

**4 files / 1,699,330 bytes.** Preserve cancellation and unverified-steps-3/4 caveats; review screenshots/device identifiers for publication/privacy. The stale handoff's statement that worktrees can be cleaned is not a cleanup authorization.

### Small sibling docs/scripts/provenance that need preservation

| Candidate paths (relative to sibling root) | Exact count / bytes | Disposition before any cleanup |
| --- | ---: | --- |
| `HANDOFF-next-agent.md` | 1 / 2,704 | Durable dated handoff; absent as an exact blob from origin/main. Its main SHA, unpushed-integration claim, pane IDs and cleanup guidance are historical, not current instructions. Do not follow its external memory-directory reference. |
| `briefs/common.md`, `cross-check.md`, `device-android.md`, `fix-round2.md`, `pi-a.md`, `pi-b.md`, `pi-c.md`, `pi-d.md` | 8 / 23,361 | Preserve complete dispatch/risk-allocation history. `common.md` records CLOUD ONLY; older device/fix briefs contain superseded local execution requests. Label historical and keep the current prohibition authoritative. |
| `tools/wait_ci.sh`, `wait_dv.sh`, `wait_fx.sh`, `wait_pis.sh`, `wait_xc.sh` | 5 / 7,929 | Preserve scripts as historical coordination source, **do not run**. Four `wait_*` worker scripts can send prompts to stale `w6F` pane IDs; `wait_dv.sh` could revive the cancelled device task. `wait_ci.sh` is an old API polling helper, not present in origin/main. |
| `tools/jobs.json`, `tools/main_run.json` | 2 / 35,463 | Small saved public GitHub API responses, not executable source. Preserve as dated CI provenance if full progress history is required. `jobs.json`: 7 jobs for `27cc315082ae1f85b2e197e015fc11af7bf2cdad`, including cancelled/skipped jobs; `main_run.json`: 1 successful historical workflow run for `95cb99b538422de18e9a6dca906791f67294452e`. Neither proves current CI status. |
| `spike/commit-msg.txt` | 1 / 740 | Historical example/research commit draft; preserve as provenance, not an instruction to commit. |
| `spike/native/build_spike_lib.ps1`, `spike/native/qfli_git_spike.c` | 2 / 1,156 | Essential small packaging-experiment source; the C library is only a stub returning API 1. Script has a local SDK path and invokes clang; preserve but **never run locally** or substitute its libraries for production. |
| `spike/screenshots/android-device-state.png`, `android-spike-plugin-libs.png` | 2 / 2,873,192 | Historical packaging/device evidence, not disposable compiled output; retain with research and apply privacy review before publication. |

Exact-blob comparison against the complete origin/main tree found **no copies** of the handoff, all eight briefs, all seven `tools/*` files, native spike C source, or checked smoke/probe helper scripts. Their absence from Git status does not mean they are backed up. Paths/pane IDs/old commands inside documents are records, not newly approved operational instructions.

### Spike plugin: bounded preservation whitelist, not its dependency/build tree

Under **`spike/spike_plugin/`**, the bounded source/config/resource inventory yields **81 files / 83,001 bytes**. Keep this small experiment skeleton (including template/license/provenance files and small launcher/resource images) pending archival placement. No claim is made that all 81 were hand-authored.

| Relative scope within `spike/spike_plugin/` | Files / bytes | Candidate contents |
| --- | ---: | --- |
| Root | 8 / 7,601 | `.gitignore`, `.metadata`, `CHANGELOG.md`, `LICENSE`, `README.md`, `analysis_options.yaml`, `ffigen.yaml`, `pubspec.yaml` |
| `android/` | 4 / 1,527 | `.gitignore`, `build.gradle`, `settings.gradle`, `src/main/AndroidManifest.xml` |
| `lib/` | 2 / 6,544 | `spike_plugin.dart`, `spike_plugin_bindings_generated.dart` (small generated binding retained alongside its header/ffigen config) |
| `ohos/` | 6 / 773 | `.gitignore`, `build-profile.json5`, `hvigorfile.ts`, `oh-package.json5`, `src/main/cpp/index.d.ets`, `src/main/module.json5` |
| `src/` | 3 / 2,393 | `CMakeLists.txt`, `spike_plugin.c`, `spike_plugin.h` |
| `example/` | 58 / 64,163 | `lib/main.dart`, `pubspec.yaml`, README/analysis/ignore files; Android Gradle/wrapper-text/manifest/Kotlin/resource files; OHOS AppScope/build/package/hvigor files, entry `.ets`/module/resources, and `ohosTest` source/resources. Apply exclusions below rather than copying the directory wholesale. |

The experiment's important custom pieces were read: `example/lib/main.dart` opens `libqfli_git.so` and asserts API 1; `android/build.gradle` deliberately disables native compilation and uses prebuilt `jniLibs`; `ohos/build-profile.json5` has no `externalNativeOptions`. These are **historical packaging-spike source**, not current production implementations. Origin/main's `.trellis/tasks/11-19-git-ci-validation/research/ohos-ffi-packaging.md` already describes this out-of-Git spike and references its source/screenshots, so preserving only the prose would leave those referenced inputs behind.

**Six additional small lockfiles / 17,547 bytes** are optional-but-useful exact dependency-version provenance, without the dependencies themselves: `pubspec.lock`, `example/pubspec.lock`, `ohos/oh-package-lock.json5`, `example/ohos/oh-package-lock.json5`, `example/ohos/entry/oh-package-lock.json5`, `example/ohos/package-lock.json`. Preserve as historical research data if desired; do not impose these old locks on production main.

Whitelist exclusions / generated-state boundaries:

- Entire known dependency/cache/build roots were pruned from the bounded source inventory: `.dart_tool/`, `example/.dart_tool/`, `example/.idea/`, `example/android/.gradle/`, `example/build/`, `example/ohos/.hvigor/`, `example/ohos/entry/build/`, `example/ohos/entry/oh_modules/`, `example/ohos/node_modules/`, `example/ohos/oh_modules/`, `ohos/build/`, `ohos/oh_modules/`.
- Also exclude generated `example/ohos/entry/src/main/resources/rawfile/flutter_assets/` (compiled snapshots/kernel/assets), rather than mistaking files under `src/` for authored source.
- Outside those pruned directories, **19 further files / 110,372 bytes** are omitted from the 81-file whitelist: four `.so` files under `android/src/main/jniLibs/{arm64-v8a,x86_64}/` and `ohos/libs/{arm64-v8a,x86_64}/`; `example/android/gradle/wrapper/gradle-wrapper.jar`; four `.iml` files; three `local.properties`; `example/.flutter-plugins-dependencies`; Java/ETS `GeneratedPluginRegistrant` files; `ohos/BuildProfile.ets`; `example/ohos/entry/src/main/resources/rawfile/buildinfo.json5`; `example/ohos/package.json`; and `example/flutter_01.log`. These are generated/machine-specific, not missing application source. The 6,026-byte `example/flutter_01.log` may optionally be retained separately as a historical diagnostic log, not required source.
- Small `.png` launcher/resource inputs inside the whitelist are distinct from generated binaries/caches and must not be excluded merely by binary-file extension.

### Verify-example source comparison

**`spike/verify-example/` has 6 source/config candidates / 23,381 bytes**: `analysis_options.yaml` (1,420), `integration_test/flow_test.dart` (5,031), `lib/flow.dart` (6,582), `lib/main.dart` (8,051), `pubspec.yaml` (456), `test/widget_test.dart` (1,841). Retain those as an old verification fixture; optional `pubspec.lock` adds 1 file / 10,173 bytes. Omit `.dart_tool/`, `build/`, and generated `.flutter-plugins-dependencies` (3,023 bytes).

All **four Dart files are line-ending-normalized copies of committed `wt/pi-d:example/<same path>`**, and `wt/pi-d` is already an ancestor of current origin/main. `test/widget_test.dart` is still an exact blob match on origin/main. The other three have since received real fixes on main (conflict setup, URL cleaning/cancel/worktree safety and file-URL integration fixture); do **not** restore older fixture code over current example code. The local `pubspec.yaml` differs from main by its **absolute `qfli_git` path to `.../pi-c`** instead of `../`; preserve as dated provenance, not portable configuration. No unique unmerged implementation was found in these four Dart copies.

### Generated spike outputs: not required source preservation

- `spike/out/{arm64-v8a,x86_64}/libqfli_git.so`: **2 files, 11,720 + 9,848 = 21,568 bytes**. Reproducible stub outputs from the two native spike inputs above; keep source instead of treating these as production artifacts.
- `spike/unpack-hap/`: already-extracted generated HAP payload, **not an authored-source tree**. Shallow inspection found `ets/modules.abc` (1,123,304 bytes), `ets/sourceMaps.map` (778,283), `libs/{arm64-v8a,x86_64}/`, generated `resources/`, and four root metadata/index files (`module.json` 1,399; `pack.info` 539; `pkgSdkInfo.json` 376; `resources.index` 1,069). Do not bulk-import it into Git. Counts/sizes below those generated subtrees were intentionally not expanded. If package metadata is needed as evidence, preserve the small JSON/info separately after review; no need to retain an unpacked runtime tree for source completeness.
- Builds, downloaded dependencies, prebuilt `.so`/APK/HAP/HAR outputs, Gradle wrapper JAR and native stage/source copies are cleanup candidates **only after** explicit coordinator retention decisions. No cleanup is authorized or performed here.

### Ignored native scratch: patch equivalence resolved

Under **`fx-a/native/build/tmp_patch/`**: **22 files / 23,928 bytes** = `full.patch` (10,255), `split_patch.py` (977), and **20** `split/p01_...diff` through `p20_...diff` (12,696 total). Preserve them as compact development provenance before removing build trees, but they do **not** represent missing fixes:

- `full.patch` is byte-identical after line-ending normalization to `git diff 755bdc1^ fx/pi-a -- native/include/qfli_git.h native/src/qfli_git.c native/test/smoke.c`.
- Its postimage blob prefixes `912be3b`, `3ab7a24`, `b130afc` match those three committed files at `fx/pi-a`; that branch is an ancestor of origin/main. Current main has subsequent API/native/smoke changes, so whole-file blob equality is neither expected nor a reason to replay it.
- All added contiguous code/comment blocks from the **20 hunks** still appear verbatim in the corresponding origin/main files. The split files are exact normalized one-hunk partitions of `full.patch`; **20/20** match the output that the small splitting script describes. No script or patch was executed/applied.

Additional **5 helper/draft files / 4,373 bytes** to retain as historical scratch source:

| Precise relative path | Bytes | Meaning |
| --- | ---: | --- |
| `fx-a/native/build/run_android_smoke.sh` | 1,373 | Local-only CMake/adb helper; differs from pi-a copy only by ROOT path and final newline. Never run locally under CLOUD ONLY. |
| `pi-a/native/build/run_android_smoke.sh` | 1,374 | Same historical helper for pi-a. |
| `pi-a/native/build/tmp-cmake/probe.cmake` | 325 | Small `find_library` cache-variable diagnostic, contains placeholder local paths; not a production build input. |
| `pi-a/native/build/tmp-cmake/probe2.cmake` | 584 | Mbed TLS `find_path/find_library` diagnostic with an absolute local stage path. |
| `pi-a/native/build/commit-msg.txt` | 717 | Native implementation's historical commit-message draft. |

`pi-a/native/build/probe/` itself contains `CMakeCache.txt` (25,321 bytes), `CMakeFiles/`, and a generated `libgit2/` build subtree. Those are **generated diagnostic build state**, not the small hand-written probes in `tmp-cmake/`; dependency/build subtrees were not recursively inspected. Preserve the two `.cmake` inputs, not a cache mistaken for source.

### Preservation gate before any cleanup

The explicit sibling whitelist above is **119 candidate files / 4,777,977 bytes**, including the six spike lockfiles, verify-example lockfile, and six evidence PNG/log files, but excluding optional Flutter diagnostic log and unpacked-HAP metadata. Native scratch adds **27 files / 28,301 bytes**. These are bounded candidate inventories, **not an archive/copy and not permission to delete anything**.

Before cleanup, coordinator should choose durable repository research locations for unique docs/briefs/scripts/source; decide Git versus an approved evidence store for screenshots/logs; keep original-path/provenance mapping; review absolute paths, stale pane commands and device identifiers; and verify preservation before touching sibling or ignored build trees. Source code already in ancestry should be documented as duplicate/superseded, not replayed. Current Git branches and cloud CI alone do not preserve the out-of-tree files listed here.
