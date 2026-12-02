# Traditional Chinese README review (QFLIStudio Git)

Conclusion: PASS, zero modifications. `docs/README.zh-TW.md` satisfies the approved
product-rollout section 5 for a library repository. Every requirement below cites
the delivered text and an independent source anchor. No rewrite is justified, so
none was made and the file is untouched.

Reviewed revision: file blob `6c08cd4c00dff28b0fa4e335fe0636c149ef4a17`, 52 lines,
1748 bytes, introduced by `22eab1e8928e57c569eeee4c8874ee5a7d9a479d`
(`docs(readme): add Traditional Chinese README`). The same blob is present at
`origin/main` (`e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b`), at the task worktree
HEAD `0783bf51666fa08bb52ae2489ee00e6f0c669fea`, and in the worktree file, so the
reviewed text equals the published text. `git status --porcelain --
docs/README.zh-TW.md` is empty after this review.

Source of requirements: `qflistudio-next/.trellis/tasks/12-02-product-rollout/prd.md`
section 5, lines 196–282. Writing skill: `E:\MyNewProjects\Skill\asd-ste100-skill-zh\SKILL.md`,
tier 中文-顺. All line numbers below refer to `docs/README.zh-TW.md` unless another
path is named.

## Section 5 requirement matrix

| # | Requirement | Result | Evidence |
|---|---|---|---|
| 1 | File lives at `docs/README.zh-TW.md` in Taiwan usage | Pass | Path exists with 52 lines. No root-level `README.zh-TW.md`, `README.zh-Hant.md` or `README.zh-CN.md` was ever added (`git log --all --diff-filter=A` over those three paths returns nothing), so the `git mv` step in PRD 5.1 had no input. |
| 2 | Language switch on the line after the title, exact string | Pass | Line 2 is byte-exact `[English](../README.md) \| [简体中文](README.zh-CN.md) \| 繁體中文`; comparison against PRD line 213 with case-sensitive equality returned true. |
| 3 | `docs/` files reach siblings through `../` | Pass | Line 2 uses `../README.md`; line 47 uses `../LICENSE`; line 50 uses `../third_party/README.md`. Same-directory targets (`README.zh-CN.md`, `development.md`) correctly omit `../`. |
| 4 | Traditional Chinese, not character-by-character conversion | Pass | Taiwanese renderings are present: 儲存庫×4, 檔案×3, 外掛×3, 網路×1, 專案×4, 變更×4, 紀錄×1, 遠端×2, 憑證×1, 授權×4, 函式庫×1, 擷取×1, 暫存×1, 衝突×1, 應用程式×4, 透過×1, 支援×2. Terms also diverge from the Simplified file where Taiwanese usage differs, for example clone as 複製 (line 10) against 克隆 in `docs/README.zh-CN.md:10`, and fetch as 擷取 (line 16) against 抓取 in `docs/README.zh-CN.md:16`. |
| 5 | No Simplified-only characters left in prose | Pass | A scan of 100+ Simplified-only forms found one hit, `体` at line 2, inside the required label `简体中文`. PRD line 213 mandates that label verbatim, so it is correct there and appears nowhere else. |
| 6 | Title is the UI name, not the package name | Pass | Line 1 is `# QFLIStudio Git`. PRD line 221 fixes that literal for this repository. `pubspec.yaml:1` keeps the package name `qfli_git` out of the title. |
| 7 | Same title in all three languages, product name untranslated | Pass | Line 1, `README.md:1` and `docs/README.zh-CN.md:1` are all `QFLIStudio Git`. |
| 8 | One-line introduction states what it is and who it is for | Pass | Lines 4–5 name the product, the consumer class (Flutter apps) and the user outcome (save changes, share project history). |
| 9 | Screenshots only when the repository already has them | Pass | No README screenshot is tracked. The 34 tracked image files are `example/` application icons and `.trellis/` preservation fixtures, so omitting the section follows the rule. |
| 10 | Capabilities: 5 to 8 items, written as user actions | Pass | Lines 9–16 hold exactly eight bullets, all verb-initial. Each maps to a public source anchor: create/open `lib/src/repository.dart:656,696`; clone with progress `:599`; staging `:699,714`; commit and log `:759,953`; branch create and checkout `:786,806`; merge and conflicts `:828,861`; status and diff `:904,923`; remotes, fetch, push and cancel `:1003,1039,1072,344`. |
| 11 | Library structure: "Used by" plus "How to use" replace sections 4 to 6 | Pass | Lines 18–33 hold exactly those two sections, matching the library exception in PRD line 242. No Platforms, Getting started or Privacy heading appears (headings at lines 7, 18, 25, 35, 40, 45 are the six permitted ones). |
| 12 | Real consumers only | Pass | Line 20 names QFLIStudio Core; line 21 names QFLIStudio through Core. Both remotes resolve: `qflistudio-core.git` `refs/heads/main` = `3145f0bb4ea04b1dbb11741fd6d4b339ce32a32b`, `qflistudio-next.git` `refs/heads/main` = `a22773e89f6a04bfcb3006342c10da84fd1217cb`. |
| 13 | Platform facts are true | Pass | Line 23 states Android, iOS and OpenHarmony. `pubspec.yaml:27-33` declares `ffiPlugin: true` for exactly those three; `lib/src/library.dart:37-42` opens the library only for iOS, Android and `ohos`. |
| 14 | "Not supported": at most five direct statements | Pass | Lines 37–38 give two items. `lib/src/library.dart:43-46` throws `UnsupportedError` for every other operating system, and no `web/` directory exists, so browser applications are genuinely out of scope. |
| 15 | Related projects link the app and Core | Pass | Lines 42–43 link `qflistudio-next` and `qflistudio-core` with role text parallel to `README.md:41-42`. |
| 16 | License name plus LICENSE link | Pass | Line 47 states `GPL-3.0-or-later` and links `../LICENSE`; `LICENSE:1-2` is GPL Version 3 and `third_party/README.md:19` records the GPL-3.0-or-later grant. |
| 17 | Third-party licenses in one sentence plus a link | Pass | Lines 49–50 name libgit2, Mbed TLS and the Mozilla certificate bundle and link `../third_party/README.md`, whose table at `:13-15` lists exactly those three upstreams. |
| 18 | Last line translates the developer documentation pointer | Pass | Line 52 is `開發文件：[docs/development.md](development.md)。`; the target exists (9781 bytes). |
| 19 | Body length 40 to 100 lines | Pass | 52 lines. |
| 20 | No build, test, analyze or lint commands | Pass | No `flutter`, `dart run`, `node`, `python` or `.ps1` invocation appears. The only code block (lines 29–33) is the dependency snippet PRD line 242 requires for a library. |
| 21 | No CI, GitHub Actions, Trellis, spec documents or workflow paths | Pass | The single `spec` match is the filename `pubspec.yaml` at line 27. No `Actions`, `Trellis`, `AGENTS` or `.yml` appears. That material sits in `docs/development.md:9-14`. |
| 22 | No acceptance, evidence, gate or audit material | Pass | None of 證據邊界, 門檻, 審計包, 驗收 appears. |
| 23 | No signing, keystore, profile or `hap-sign-tool` | Pass | Absent. Line 49 names only upstream license holders, which PRD line 252 permits. |
| 24 | No environment variables, report paths, internal scripts or codenames | Pass | No variable, script path or codename appears. `QFLI_GIT_LIBRARY` stays in `lib/src/library.dart:8` and in `docs/development.md`. |
| 25 | No unreleased features, "in progress" or "pending integration" claims | Pass | Every listed capability has a source anchor present on `origin/main`. No forward-looking wording appears. |
| 26 | No internal version numbers or vendor detail beyond licensing | Pass | The package version `0.1.0` is absent; only license-relevant upstream names appear at lines 49–50. |
| 27 | No defensive phrasing | Pass | Zero occurrences of 尚未, 可能, 不代表, 不等於, 只證明 and 部分. Statements are direct, for example lines 37–38. |
| 28 | 中文-顺 structure rules | Pass | Zero `；`; zero `—`; zero passive `被`; zero nominalizing 進行/加以/作出/予以; zero marketing adjectives (無縫, 強大, 極致, 一站式, 賦能, 閉環); zero stock phrases (值得注意, 一定程度). Longest line holds 22 CJK characters, below the 40-character explanatory-sentence limit. Paragraphs carry at most six sentences. |
| 29 | Chinese punctuation and spacing | Pass | Zero occurrences of a space after `。` or `，`; zero full-width separators before CJK; zero CJK-to-Latin or Latin-to-CJK adjacency without a space. |
| 30 | Terms explained on first use for a first-time reader | Pass | Line 9 defines repository inline as `也就是 Git 儲存專案歷史的資料夾`; line 27 ties the snippet to a project's `pubspec.yaml`. |
| 31 | Ordinary-user four elements are all present | Pass | What it is: lines 4–5. What it does: lines 9–16. Which platforms: line 23. How to start: lines 25–33. |
| 32 | All links resolve | Pass | Relative targets verified on disk from `docs/`: `../README.md`, `README.zh-CN.md`, `../LICENSE`, `../third_party/README.md`, `development.md`. External targets at lines 20, 21, 42, 43 resolve to `github.com/azurekiln2333` repositories with live `main` refs. |
| 33 | Developer content moved rather than dropped | Pass | `docs/development.md` retains platform and native-library structure `:14-32`, upstream sources `:34-45`, cloud artifacts `:47-59`, integration tests `:61-75`, API usage `:76-140`, credentials `:141-149`, cancellation `:150-157`, errors and merge `:158-170`, API index `:171-191`, hosted tests `:192-210` and licensing `:211`. |

## Observations that do not require a change

1. Line 4 uses `程式` for Flutter applications, while lines 37, 38, 42 and 43 use
   `應用程式` for the same class of thing, and `docs/README.zh-CN.md:4` uses `应用`.
   Meaning and facts match, so PRD line 208 (identical facts) holds. If the
   coordinator later normalizes terminology, the one-word edit is line 4
   `為 Flutter 程式管理版本` → `為 Flutter 應用程式管理版本`; that also aligns this
   file with the Simplified file. This review does not require it, and this report
   makes no edit.
2. Lines 4–5 render the English "adds Git version control" as `管理版本`. The same
   paraphrase appears in `docs/README.zh-CN.md:4`, so it is a shared three-language
   decision rather than a Traditional Chinese defect. Changing it in this file alone
   would break parity.
3. The heading `使用方` at line 18 mirrors `docs/README.zh-CN.md:18`. It is
   understandable and does not need a Taiwanese variant.
4. `README.md:50` carries one CRLF line ending while lines 1–49 use LF. That file is
   outside this review's scope and is recorded only as an observation.

## Method and limits

Read-only inspection of the delivered file, the two sibling READMEs, `pubspec.yaml`,
`lib/src/repository.dart`, `lib/src/library.dart`, `LICENSE`, `third_party/README.md`,
`docs/development.md`, the PRD section 5 text, and Git metadata (`git log`,
`git rev-parse`, `git ls-files`, `git ls-remote --heads`). No local build, test,
analyzer, formatter, lint, dependency install or artifact download ran. No Git
mutation ran: no stage, commit, push, branch change or checkout. The only file
written by this review is this report. Hosted GitHub Actions remains the validation
gate for the repository.
