# User README review

The added section-5 scope is implemented in four separately committed files:

| Path | Commit | Lines |
|---|---|---:|
| docs/development.md | 22b02845a4e35e078649bf80022fb559d7848f0f | 216 |
| README.md | ec8b7beb8c18cd35a5ab4c2d7cc869838ec54cdf | 50 |
| docs/README.zh-CN.md | 7b7f2a4a4e76266429c40e3ada68f15db751eb55 | 52 |
| docs/README.zh-TW.md | 22eab1e8928e57c569eeee4c8874ee5a7d9a479d | 52 |

The implementer read the external ste-zh SKILL.md and writing-rules reference,
used 中文-顺 for Chinese and preserved the approved library-specific structure.
All three READMEs use QFLIStudio Git, the exact language switches, eight existing
capabilities, real consumers, mobile platform scope, one adjacent-repository
dependency snippet, two unsupported distribution targets, related links and
license/developer links. No old root-level translations existed to move.

Independent native trellis-check reviewed the four drafts against source and
the prior README. Result: PASS, no actionable findings. The Chinese versions use
matching facts/sections and Taiwanese vocabulary (儲存庫、檔案、外掛、網路、共用元件).
The API example matches existing signatures and explicitly supplies token/input
and edit/conflict callbacks. Development notes retain prior API, platform,
dependency, certificate, credentials, cancellation, error and licensing details.
They correct obsolete claims about tracked native payloads, historical local
artifact imports, and pure-Dart-only tests using current source evidence.

The real consumers are QFLIStudio Core and QFLIStudio through Core. Main source
supports Android, iOS and OpenHarmony, and does not provide browser or packaged
desktop libraries. Core consumer pins were inspected only, never modified.

All review was source/text and Git metadata inspection. No local lint, tests,
analyzers, builds, installs or downloads were run. Hosted CI remains the validation
gate.

## Publication and CI status

The initial publication attempt encountered local connection errors caused by
socket exhaustion. This was a local port-exhaustion issue, not a GitHub or model
429 response. After connectivity recovered, all four document commits were
pushed to `origin/main` individually:

| Path | Commit on `origin/main` |
|---|---|
| `docs/development.md` | `22b02845a4e35e078649bf80022fb559d7848f0f` |
| `README.md` | `ec8b7beb8c18cd35a5ab4c2d7cc869838ec54cdf` |
| `docs/README.zh-CN.md` | `7b7f2a4a4e76266429c40e3ada68f15db751eb55` |
| `docs/README.zh-TW.md` | `22eab1e8928e57c569eeee4c8874ee5a7d9a479d` |

Read-only ancestry verification against `origin/main` at
`1ea7cc6de75f784f2ac2d174c4f4bc6d82522afe` ran
`git merge-base --is-ancestor <commit> origin/main` for each listed SHA; all
four commands returned exit code 0.

Hosted CI is not yet green on final `main`. Main run [46787173579](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46787173579)
at `b62fc2eacd798422fa21eaae1e35475b17f70fd8` failed in the example iOS
simulator integration job: the simulator metadata probe's `xcodebuild -version`
command exceeded its 30-second timeout. The later workflow repair is in open
PR [#1](https://github.com/azurekiln2333/qflistudio-git/pull/1), head
`8c86df12b75f1e1a7b60307b1859e1466a353fb0`, run
[46793184573](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46793184573).
At this read-only status check that PR run remained `queued`; its example iOS
simulator job was queued, although the host smoke, native contract/lock, Dart,
platform native-library and Android example jobs shown in the run had succeeded.
The latest `main` run, [46793165816](https://github.com/azurekiln2333/qflistudio-git/actions/runs/46793165816)
for `1ea7cc6de75f784f2ac2d174c4f4bc6d82522afe`, was also queued. Final-main CI
therefore remains pending; no green conclusion is recorded here.

## Cross-app toolchain scope note

The sibling task `.trellis/tasks/12-02-cross-app-toolchains/task.json` remains
`planning`, and its contract is not frozen. Its PRD explicitly scopes work to
the 11 language repositories plus `next` and `core` (`qflistudio-next/.trellis/tasks/12-02-cross-app-toolchains/prd.md:14–17`).
The responsibilities section assigns extension APKs, CI artifacts and
capability declarations to the 11 language repositories, while `core` owns
shared protocol/API work (`prd.md:70–79`). `qflistudio-git` is not in that list.

This repository supplies a Flutter FFI Git library, not a language compiler or
runtime: `android/build.gradle:24` applies the Android library plugin, and
`native/CMakeLists.txt:138` builds the `qfli_git` shared library. The direct
consumer is `qflistudio-core`, which pins this plugin at
`697291a27818612ae9dc53d83d4f99fa5887908e` in `pubspec.yaml:29–32` and adapts
its API through `lib/git/native_git_backend.dart:129–135`. The mobile backend
factory routes Android, iOS and OHOS Git operations to that adapter
(`lib/git/git_backend.dart:41–45`). Therefore this repository should retain its
existing plugin dependency; it does not need a toolchain extension APK or a
cross-app language capability declaration under the current planning scope.
