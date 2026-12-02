# English README review (QFLIStudio Git)

Conclusion: PASS, zero modifications. `README.md` complies with the approved
product-rollout section 5 for a library repository. Every check below cites the
delivered text and an independent source anchor. No rewrite is justified, so none
was made.

Reviewed revision: `e2f04df84a4cd95f52391d6afba761cf894fc615`, file blob
`2651d74c115282ae79ec075a2787f17d565e1c37`, 50 lines. `git diff
origin/main -- README.md` is empty, so the reviewed text equals published
`origin/main` at `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b`.

## Section 5 requirement matrix

| # | Requirement | Result | Evidence |
|---|---|---|---|
| 1 | Title is the UI name, not the package name | Pass | `README.md:1` is `QFLIStudio Git`; PRD 5.2 sets that literal title. `pubspec.yaml:1` keeps the package name `qfli_git` out of the title. |
| 2 | Language switch on the line after the title | Pass | `README.md:2` is exactly `English \| [简体中文](docs/README.zh-CN.md) \| [繁體中文](docs/README.zh-TW.md)`. |
| 3 | Same title in all three languages | Pass | `docs/README.zh-CN.md:1` and `docs/README.zh-TW.md:1` both use `QFLIStudio Git`; the product name is untranslated. |
| 4 | One-line introduction states what it is and who it is for | Pass | `README.md:4` names Git version control, the consumer class (Flutter apps) and the user outcome (save changes, share history). |
| 5 | No screenshot section | Pass | No README screenshot asset is tracked; `git ls-files` returns only example app icons under `example/`, so omitting the section follows "existing screenshots only". |
| 6 | Capabilities written as user actions | Pass | `README.md:6-15` lists eight imperative capabilities. Each maps to a public API: init/open `lib/src/repository.dart:656,696`, clone with progress `:599`, staging `:699,714`, commit and log `:759,953`, branch create/checkout `:786,806`, merge and conflicts `:828,861`, status and diff `:904,923`, remotes plus fetch/push/cancel `:1003,1039,1072,344`. |
| 7 | Library-specific structure: "Used by" and "How to use" replace sections 4 to 6 | Pass | `README.md:17-32` holds exactly those two sections, as the exception in PRD 5.3 requires. |
| 8 | Real consumers only | Pass | `README.md:19` matches `qflistudio-core/lib/git/native_git_backend.dart:5` (`import 'package:qfli_git/qfli_git.dart' as plugin;`) and its adapter use at `:800-820`. `README.md:20` matches `qflistudio-next/pubspec.yaml:17-18`, which depends on `qfli_studio_core` by sibling path. Both remotes resolve to `github.com/azurekiln2333`. |
| 9 | Platform facts | Pass | `README.md:22` states Android, iOS and OpenHarmony. `pubspec.yaml:28-33` declares `ffiPlugin: true` for exactly those three, and `lib/src/library.dart:37-42` opens the library only for those three. |
| 10 | "Not supported" is direct and at most five lines | Pass | `README.md:34-37` gives two items. `lib/src/library.dart:43-46` throws `UnsupportedError` for every other OS, and no web platform is declared. |
| 11 | Related projects link the app and Core | Pass | `README.md:39-42` links `qflistudio-next` and `qflistudio-core` with role text. |
| 12 | License name plus LICENSE link | Pass | `README.md:44-46` states `GPL-3.0-or-later` and links `LICENSE`. `LICENSE:1-2` is GPL v3, and `native/src/qfli_git.c:7` grants the "any later version" option. |
| 13 | Third-party licenses in one sentence with a link | Pass | `README.md:48` links `third_party/README.md`, whose table at `:13-15` records libgit2, Mbed TLS and the Mozilla CA bundle, matching the README sentence. |
| 14 | Last line points to developer documentation | Pass | `README.md:50` is `Developer documentation: [docs/development.md](docs/development.md)`; the target exists. |
| 15 | Body length 40 to 100 lines | Pass | 50 lines by `Get-Content` count. |
| 16 | No build, test, analyze or lint commands | Pass | `README.md` contains no `flutter`, `dart run`, `node`, `python` or `.ps1` invocation. Only the `pubspec.yaml` dependency snippet appears, which section 5.3 requires for a library. |
| 17 | No CI, GitHub Actions, Trellis, spec or workflow paths | Pass | No occurrence of `workflow`, `Actions`, `Trellis`, `spec`, `AGENTS` or `.yml` anywhere in the 50 lines. Those topics live in `docs/development.md:47-59`. |
| 18 | No acceptance, evidence, gate or audit material | Pass | No occurrence of evidence, gate, audit or verification vocabulary. `docs/development.md:60-75` keeps that content. |
| 19 | No signing, keystore, profile or `hap-sign-tool` | Pass | Absent from `README.md`; the pipeline subject appears only in `docs/development.md:47-59`. |
| 20 | No environment variables, report paths, internal scripts or codenames | Pass | `README.md` names no variable, script path or internal codename. `QFLI_GIT_LIBRARY` stays in `lib/src/library.dart:8` and in the developer document. |
| 21 | No unreleased features or "in progress" claims | Pass | Every listed capability exists on `origin/main` at the cited anchors. No forward-looking wording appears. |
| 22 | No internal version numbers or vendor details | Pass | Only the license facts at `README.md:46-48` name upstream projects, which section 5.4 permits. The `0.1.0` package version is absent. |
| 23 | No defensive phrasing | Pass | The banned patterns (does not represent, does not mean, only proves, not yet, may not include) do not appear. Statements are direct, for example `README.md:36-37`. |
| 24 | English follows STE: active voice, present tense, sentences of 25 words or less | Pass | The longest sentence is `README.md:4` at 18 words. `README.md:15` counts 12 words after its list commas, and `README.md:48` holds two sentences of 11 and 3 words. All verbs are active or imperative; no passive construction appears. |
| 25 | Terms defined on first use | Pass | `README.md:8` defines repository inline as "the folder where Git keeps a project's history". `README.md:26` ties the snippet to `pubspec.yaml` without assuming prior knowledge. |
| 26 | Navigation links resolve | Pass | `docs/README.zh-CN.md`, `docs/README.zh-TW.md`, `LICENSE`, `third_party/README.md` and `docs/development.md` all exist in the tree. The `../` prefix rule is not needed here because `README.md` sits at the root. |
| 27 | Developer content moved, not dropped | Pass | `docs/development.md` covers structure and platforms `:14-32`, native sources `:34-45`, cloud artifacts and import `:47-59`, integration `:61-75`, Dart usage `:76-140`, credentials `:141-149`, cancellation `:150-157`, errors and merge `:158-170`, API index `:171-191`, cloud host tests `:192-210`, license `:211`. |

## Observations that do not require a change

- `README.md:19-20` are consecutive lines without a blank line. CommonMark joins
  them into one rendered paragraph. Both sentences stay readable and the facts
  stay correct, so this is presentation only, not a defect.
- `README.md:36-37` are noun phrases rather than full sentences. Section 5.3
  shows the same shape (`No breakpoint debugging.`) as the accepted pattern.
- No GitHub Releases link appears under `README.md:22`. The repository does have
  `native-v0.1.1` (native library zips plus `SHA256SUMS`). Section 5.3 attaches
  the release link to the application "Platforms" section, which the library
  exception replaces with "Used by" and "How to use". The published native
  payloads are developer artifacts, and section 5.4 excludes signing and internal
  version detail from a user README. Adding the link would contradict 5.4, so it
  stays out.
- The Chinese files are out of scope for this review. `docs/README.zh-CN.md:4`
  reads `为 Flutter 应用管理版本` and drops the word Git that the English line
  carries. It is a wording difference inside the Chinese review owner's scope,
  not a finding against the English file.

## Method and limits

All work was read-only text and Git metadata inspection: file reads, line
numbering, `git rev-parse`, `git ls-files`, `git diff --stat` and
`gh release view`. No build, test, analyzer, dependency install, artifact
download, lint or local script ran. Line numbers come from the exact revision
above. Claims about rendering follow CommonMark rules, not a rendered preview.
Hosted CI remains the only validation gate, and this report makes no CI claim.
