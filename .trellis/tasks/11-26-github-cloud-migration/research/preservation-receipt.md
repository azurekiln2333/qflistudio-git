# Bounded source/support preservation receipt

Completed: **2026-11-27 15:21:44 +08:00**. Existing approved task: `11-26-github-cloud-migration`; task metadata is `in_progress`. Ownership was limited to `research/preservation/`, this receipt, and private `D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/support/`. Other agents' files, original sources, branches and worktrees were not changed.

## Actual retained/public/private counts

| Classification | Files | Bytes | Result |
| --- | ---: | ---: | --- |
| Bounded addendum inputs | **146** | **4,806,278** | All 119 sibling + 27 scratch inputs individually copied; all source/private SHA-256 pairs verified |
| Additional sensitive dv report | **1** | **5,574** | Private-only; separate provenance/digest record, no raw public copy |
| Total retained source-file entries / private original copies | **147** | **4,811,852** | All exact originals retained under private `support/originals/` |
| Public historical payload copies | **140** | **233,793** | 136 byte-exact, 4 sanitized; scripts/configurations/patches/prior tests archived as `.txt` |
| Private-only source entries | **7** | **4,578,096** | Six raw logs/screenshots plus the sensitive dv report; overlap with private-original total, not additional copies |
| Public archive including nine control/report files | **149** | — | 140 payloads + README, progress, attributes and six JSON records |
| Public owned files including this sibling receipt | **150** | — | Candidate files only; no staging/commit/publication performed by this peer |
| Private support tree including seven metadata/readme files | **154** | — | 147 originals + inventory/manifests/three worktree snapshots/README/verification |

The count of 147 is distinct source paths, not a claim of 147 unique contents. This peer's counts exclude the coordinator-owned sibling `dv-pi-a/` history backup, which was observed but not changed.

### Bounded coverage

- Sibling handoff/briefs/tools/native spike/evidence: 25 files / 4,643,875 bytes, 19 public and 6 raw-evidence private-only.
- Spike plugin: exactly 81 source/config/resource inputs + 6 historical locks = 87 files / 100,548 bytes.
- Verify-example: exactly 6 source/config inputs + 1 historical lock = 7 files / 33,554 bytes.
- Native scratch: exactly 22 patch/splitter inputs + 5 helper/draft inputs = 27 files / 28,301 bytes.
- Additional report: `dv-a/DEVICE_REPORT.md`, source commit `26f719f05387ed3e4dcf43d73d603f90fe1b2e8d`, private SHA-256 `4fe7fbac51b05b5b099bdc9692e02765521fa4febb4b73328a6f52a4b64782cc`. The existing `dv-pi-a-sanitized.md` remains the public conclusion; cancellation and unverified UI/remote-flow limitations are not changed.

## Provenance, byte verification and sanitation

`preservation/manifest.json` has all 146 original relative paths/extensions, original bytes/SHA-256, private backup destinations/digests, public destinations/bytes/digests, sanitation and ancestry dispositions. `private-device-report.json` records the additional private report without exposing its contents. Every original was individually copied, then final source/backup hashes were re-read. Public hashes were re-read after all changes.

Four public copies were sanitized while exact originals stayed private:

1. `HANDOFF-next-agent.md`: private Windows username-profile path.
2. `briefs/device-android.md`: device identifier.
3. `briefs/fix-round2.md`: device identifier.
4. `tools/main_run.json`: personal author/committer email metadata.

The saved GitHub API response retains public account/URL provenance; HTTP `/users/` URLs are not local Unix profile paths. Inert project/toolchain paths remain explicitly historical. Bounded content review found no remaining known device/private-profile/provider-token/private-key/credential-URL/personal-email match in this archive. Literal example.com test identities are fixtures. This is **not** a full publication/privacy certification: unchanged-main findings in `full-candidate-scan.md` remain coordinator-owned and require the final immutable-candidate scan.

All raw device evidence remains private: the two Android logs, two Android probe screenshots and two packaging/device screenshots. The eight public PNGs are small launcher/resource inputs, each an exact current-main blob. No evidence image was republished or reinterpreted as validation.

Digest summaries (`verification.json`):

- Public payload inventory: `b7863cc97b27fac352f49c41970c5b77d8f4f7a1ea9eecb1a64a2985f99181eb`.
- Private original inventory: `74454e3524e8c421589e12b30ff8278ac0803ae2b0c686646c09e53a08b30e66`.
- Public manifest: `bc4eb8cd99db8e316043112b61ea99e0902226d4457eabba8327cda48c9fe6e8`.

Inventory digest format: sorted relative path, TAB, decimal bytes, TAB, lowercase SHA-256; UTF-8 LF-separated lines with a final LF. Scoped `.gitattributes` disables text conversion for `files/**`; all 140 archived payloads have `text: unset`, preserving documented byte digests across checkout. No global attributes/ignore rule was changed.

## Duplicates and historical tests

- `ancestry-duplicates.json` lists **51 exact candidate-blob matches** in main ancestry: **48 current-main** and **3 older ancestral** matches. All useful inputs were retained despite duplication. The other 95 bounded inputs have no exact/LF-normalized blob match; that is not evidence of 95 missing implementations.
- Verify-example's four Dart files are historical committed fixtures: three match older main-ancestry blobs and `test/widget_test.dart` matches current main. They are preserved as `.dart.txt`, never run or restored over subsequent fixes.
- The prior audit already resolved `full.patch` and its 20 split hunks against the committed fx/pi-a fixes and main. That semantic-equivalence finding is carried forward; no splitter/script/patch was executed or applied.
- All four `xc/pi-*` root report blobs were rechecked against canonical `.trellis/tasks/11-19-git-ci-validation/research/cross-check/` paths. They match exactly (`xc-already-main.json`); **no merge or duplicate report copy is needed**. Preserve their local branches.

## All 16 worktrees: normal status and ignored Trellis

Checked **15:08:25–15:09:12 +08:00**, using `git -c core.fsmonitor=false --no-optional-locks` with normal porcelain status and `ls-files --others --ignored --exclude-standard -- .trellis`. No broad drive scan or dependency-tree walk. `preservation/worktree-recheck.json` contains each exact HEAD/status and the ignored-state classification; raw session filenames remain private.

| Worktree | Normal status | Ignored Trellis |
| --- | --- | --- |
| ROOT (`D:/MyNewProjects/qfli_git`) | 25 expected policy/task/spec overlay entries at snapshot, including concurrent coordinator work | 22: 1 developer identity, 2 session pointers, 19 bytecode files; no durable prose |
| `dv-a` | Clean | None |
| `fx-a` | Clean | None |
| `fx-b` | Clean | None |
| `fx-c` | Clean | None |
| `fx-d` | Clean | None |
| `integration` | Clean | None |
| `pi-a` | Clean | None |
| `pi-b` | Clean | None |
| `pi-c` | Only known CA placeholder and old lock | None |
| `pi-d` | Clean | None |
| `xc-a` | Clean | None |
| `xc-b` | Clean | None |
| `xc-c` | Clean | None |
| `xc-d` | Clean | None |
| STUDIO (`D:/MyNewProjects/_wt/studio-git-integration/qfli_git`) | Clean | None |

Fourteen normal statuses are empty. `pi-c/assets/cacert.pem` remains 182 bytes / SHA-256 `9221053344d8bbbf568d0bc0fd30952dac9cabd8c767f55df2a0b94158ba4910`; it explicitly says not to commit and was not copied over production. Its `pubspec.lock` remains 8,554 bytes / `e4615dfae25a37265b9ec53d25fbf8a33affab2e95aab5f17dfad28e9a80ae05`, already classified as old duplicated environment state. Neither is new source progress. **No newly discovered unique ignored Trellis prose** requires preservation beyond the coordinator's existing main task/spec changes.

ROOT's snapshot precedes these archive writes; later status necessarily adds our 150 owned candidate files and may include concurrent agent changes. This is not an assertion that the shared root is clean.

## Small template-icon gate soft allows

The archive retains **eight template/resource PNGs, 24,551 bytes total**. All eight are byte-identical to existing current-main resource blobs, not device screenshots or compiled payloads. If the gate flags binary/image research paths, the coordinator should use only these exact-path soft allows, with reason: **historical packaging-spike template/resource input, exact existing-main blob; not raw device evidence**. No gate was run and no allow request was written by this peer.

Prefix every path below with `.trellis/tasks/11-26-github-cloud-migration/research/preservation/`:

| Public relative path | Bytes | SHA-256 (original = public) |
| --- | ---: | --- |
| `files/spike/spike_plugin/example/android/app/src/main/res/mipmap-hdpi/ic_launcher.png` | 544 | `6a7c8f0d703e3682108f9662f813302236240d3f8f638bb391e32bfb96055fef` |
| `files/spike/spike_plugin/example/android/app/src/main/res/mipmap-mdpi/ic_launcher.png` | 442 | `c7c0c0189145e4e32a401c61c9bdc615754b0264e7afae24e834bb81049eaf81` |
| `files/spike/spike_plugin/example/android/app/src/main/res/mipmap-xhdpi/ic_launcher.png` | 721 | `e14aa40904929bf313fded22cf7e7ffcbf1d1aac4263b5ef1be8bfce650397aa` |
| `files/spike/spike_plugin/example/android/app/src/main/res/mipmap-xxhdpi/ic_launcher.png` | 1,031 | `4d470bf22d5c17d84edc5f82516d1ba8a1c09559cd761cefb792f86d9f52b540` |
| `files/spike/spike_plugin/example/android/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png` | 1,443 | `3c34e1f298d0c9ea3455d46db6b7759c8211a49e9ec6e44b635fc5c87dfb4180` |
| `files/spike/spike_plugin/example/ohos/AppScope/resources/base/media/app_icon.png` | 6,790 | `53ce1f45f81705a84f05aa0d6956a64180d1fd6984a79b7a784f3931a311bd6f` |
| `files/spike/spike_plugin/example/ohos/entry/src/main/resources/base/media/icon.png` | 6,790 | `53ce1f45f81705a84f05aa0d6956a64180d1fd6984a79b7a784f3931a311bd6f` |
| `files/spike/spike_plugin/example/ohos/entry/src/ohosTest/resources/base/media/icon.png` | 6,790 | `53ce1f45f81705a84f05aa0d6956a64180d1fd6984a79b7a784f3931a311bd6f` |

## Exact exclusions and execution limits

Reused the prior addendum's exact pruned roots before recursive enumeration: `.dart_tool/`, `example/.dart_tool/`, `example/.idea/`, `example/android/.gradle/`, `example/build/`, `example/ohos/.hvigor/`, `example/ohos/entry/build/`, `example/ohos/entry/oh_modules/`, `example/ohos/node_modules/`, `example/ohos/oh_modules/`, `ohos/build/`, `ohos/oh_modules/`, and generated `example/ohos/entry/src/main/resources/rawfile/flutter_assets/`.

Exactly 19 generated leaf files were omitted as audited: four `.so` payloads, wrapper JAR, four `.iml`, three `local.properties`, generated plugin-dependency metadata, Java/ETS registrants, `ohos/BuildProfile.ets`, generated buildinfo, generated `example/ohos/package.json`, and optional `example/flutter_01.log`. Generated `spike/out/`, `spike/unpack-hap/` and native upstream/stage/build trees were not copied. No compiled payload, dependency/build tree, installer, SDK, APK/HAP/HAR or new artifact was retained.

Scratch public destinations use `files/native-scratch/{fx-a,pi-a}/` instead of an inherited ignored `native/build/` path. Original source paths stay in the manifest. All 140 public payload paths are nonignored; executable/configuration/patch/test sources have `.txt` suffixes and original extensions in the manifest. Archived ignore files are inert `.gitignore.txt`. Nothing was executed.

Final read-only baseline remains local main `697291a27818612ae9dc53d83d4f99fa5887908e`, tree `6770986e10d5865eb2dec187c1bc577697a409b6`. No Git mutation, commit/push/fetch, CI dispatch, build/test/analyzer/install/download, WSL or device command, archived-script execution, cleanup, or delegation occurred. Only assigned preservation copies/text were written. The coordinator still owns candidate review/publication, any privacy disposition, three-way target parity and handoff. **Keep all original support trees, refs and worktrees intact.**
