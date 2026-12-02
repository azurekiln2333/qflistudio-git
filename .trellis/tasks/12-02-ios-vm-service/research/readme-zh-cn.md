# 简体中文 README 复核（QFLIStudio Git）

结论：PASS，零修改。`docs/README.zh-CN.md` 满足 product-rollout PRD 第 5 节对库仓库的全部要求。
下面每条结论都给出 `file:line` 和独立来源。没有必须修改的问题，所以没有改 README。

复核对象：

| 项 | 值 |
|---|---|
| 复核 revision | `e2f04df84a4cd95f52391d6afba761cf894fc615` |
| 文件 blob | `2471d0c97f67178b680ca6a2169c4a0a73cc7a8e` |
| 行数 | 52（`Get-Content` 计数） |
| 与已发布 main 的关系 | `git rev-parse origin/main:docs/README.zh-CN.md` 同为 `2471d0c9…`，`git diff origin/main -- docs/README.zh-CN.md` 为空 |

`origin/main` 为 `e5fc32d504722e04f9d5fc9ab2cd6d766d05f35b`。工作区文件与已发布 main 逐字节相同，未作任何 Git 变更。

## 1. 普通用户四要素

PRD 第 5.3 节（`prd.md:225`）要求读者读完知道四件事：它是什么、能做什么、在哪个平台用、怎么开始用。

| 要素 | 结论 | 证据 |
|---|---|---|
| 是什么、给谁用 | 有 | `docs/README.zh-CN.md:4` 说明为 Flutter 应用管理版本；`:5` 说明用户保存改动、分享项目历史。对象是使用 Flutter 的调用方。 |
| 能做什么 | 有，8 条 | `docs/README.zh-CN.md:9-16` 共 8 条，落在 PRD 要求的 5 到 8 条区间上限内。每条都是用户动作，没有实现方式。 |
| 在哪个平台用 | 有 | `docs/README.zh-CN.md:23` 写明 Android、iOS 和 OpenHarmony。 |
| 怎么开始用 | 有 | `docs/README.zh-CN.md:27-33` 给出 `pubspec.yaml` 依赖片段。 |

库仓库例外也满足：PRD `prd.md:242` 要求 core 和 git 用 "Used by" 和 "How to use" 两节替代第 4 到 6 节。
`docs/README.zh-CN.md:18-23` 是「使用方」，`:25-33` 是「使用方法」，正好两节。

能力逐条对到现有 API，没有一条超出已交付功能：

| README 行 | 能力 | 来源 |
|---|---|---|
| `:9` | 创建或打开仓库 | `lib/src/repository.dart:656` `init()`，`:696` `open()` |
| `:10` | 克隆并查看进度 | `lib/src/repository.dart:599` `clone({onProgress})`，`:605` |
| `:11` | 选择文件提交或全部暂存 | `lib/src/repository.dart:699` `addAll()`，`:714` `stagePaths()` |
| `:12` | 提交并读历史 | `lib/src/repository.dart:759` `commit()`，`:953` `log()` |
| `:13` | 建分支、切换 | `lib/src/repository.dart:786` `createBranch()`，`:806` `checkout()` |
| `:14` | 合并、列冲突文件 | `lib/src/repository.dart:828` `merge()`，`:861` `conflicts()` |
| `:15` | 看改动和当前分支状态 | `lib/src/repository.dart:923` `diff()`，`:904` `status()`，`:1024` `head()` |
| `:16` | 管远程、抓取、推送、取消 | `lib/src/repository.dart:1003` `setRemote()`，`:1039` `fetch()`，`:1072` `push()`，`:344` `CancelToken`，`:389` `cancel()` |

## 2. QFLIStudio Git 名称

| 检查 | 结论 | 证据 |
|---|---|---|
| 标题用界面名，不用包名 | 通过 | `docs/README.zh-CN.md:1` 为 `QFLIStudio Git`；PRD `prd.md:218-220` 指定该字面标题。包名 `qfli_git` 只出现在依赖片段 `:31`，那是必需的键名，不是标题。 |
| 三种语言同一标题 | 通过 | `README.md:1`、`docs/README.zh-CN.md:1`、`docs/README.zh-TW.md:1` 全部为 `QFLIStudio Git`，产品名未翻译。 |
| 正文不出现旧名或变体 | 通过 | 全文没有 `qfli_git` 作为产品称呼，也没有 `QFLI Studio`、`QFLIStudioGit` 这类变体。 |

## 3. 事实一致性

| 事实 | 结论 | 证据 |
|---|---|---|
| 支持 Android、iOS、OpenHarmony | 一致 | `docs/README.zh-CN.md:23` 对 `pubspec.yaml:27-33`，三平台均为 `ffiPlugin: true`；`lib/src/library.dart:37-42` 只在这三个平台打开库。 |
| 浏览器不支持 | 一致 | `docs/README.zh-CN.md:37`；`pubspec.yaml:27-33` 没有 web 平台，`lib/src/library.dart:43-46` 对其他系统抛 `UnsupportedError`。 |
| 桌面原生库分发包不支持 | 一致 | `docs/README.zh-CN.md:38`；`lib/src/library.dart:43-46` 要求用 `QFLI_GIT_LIBRARY` 指向自建库，那是主机测试入口，不是分发形态。 |
| QFLIStudio Core 使用本插件 | 一致 | `docs/README.zh-CN.md:20` 对 `qflistudio-core/lib/git/native_git_backend.dart:5` 的 `import 'package:qfli_git/qfli_git.dart'`，以及 `qflistudio-core/pubspec.yaml:29-32` 的 Git 依赖。 |
| QFLIStudio 经 Core 使用 | 一致 | `docs/README.zh-CN.md:21`；`qflistudio-next/pubspec.yaml:17-18` 只依赖 `qfli_studio_core`，没有直接依赖 `qfli_git`。 |
| 许可证 GPL-3.0-or-later | 一致 | `docs/README.zh-CN.md:47`；`LICENSE:1-2` 为 GPL v3 全文，`native/src/qfli_git.c:7` 给出 "any later version" 选项。 |
| 第三方组件三个 | 一致 | `docs/README.zh-CN.md:49` 列 libgit2、Mbed TLS、Mozilla 证书包，对 `third_party/README.md:13-15` 的三行表格。 |
| 不写内部版本号 | 通过 | 全文没有 `0.1.0`、API 版本、ABI、iOS 最低版本等数字；这些事实留在 `docs/development.md:14-32`。 |

## 4. 链接

八个链接目标全部存在，路径相对关系符合 PRD `prd.md:200-216` 的 `../` 规则。

| `docs/README.zh-CN.md` 行 | 链接 | 目标存在性 |
|---|---|---|
| `:2` | `../README.md` | 存在 |
| `:2` | `README.zh-TW.md` | 存在，同目录 |
| `:20` | `https://github.com/azurekiln2333/qflistudio-core` | 公开仓库，默认分支 main |
| `:21`、`:42` | `https://github.com/azurekiln2333/qflistudio-next` | 公开仓库，默认分支 main |
| `:43` | `https://github.com/azurekiln2333/qflistudio-core` | 同上 |
| `:47` | `../LICENSE` | 存在 |
| `:50` | `../third_party/README.md` | 存在 |
| `:52` | `development.md` | 存在，同目录 |

语言切换互相指回：`README.md:2` 指向 `docs/README.zh-CN.md`；`docs/README.zh-TW.md:2` 指向 `README.zh-CN.md`。
三份文件的切换行与 PRD `prd.md:204-210` 给出的字面格式逐字相同。

## 5. 开发内容位置

README 正文没有出现构建、测试、CI、Trellis、spec、AGENTS、工作流路径、签名、密钥、环境变量、验收记录。
`pubspec.yaml` 依赖片段是 PRD 第 5.3 节要求的内容，不属于开发说明。

保留的具体项：

| 被排除的内容 | 现在的位置 |
|---|---|
| 平台库路径、架构表、iOS 最低版本 | `docs/development.md:14-32` |
| 原生库来源与上游版本 | `docs/development.md:34-45` |
| 云端产物、导入脚本、锁文件 | `docs/development.md:47-59` |
| Dart API 用法与索引 | `docs/development.md:76-191` |
| 主机测试与环境变量 | `docs/development.md:192-210` |
| 第三方许可证全文索引 | `docs/development.md:211` 与 `third_party/licenses/` |

仓库政策也对齐：`AGENTS.md:65` 规定 README 只写给用户，构建、测试、CI、签名和验收记录写进 `docs/development.md`。

## 6. 写法（中文-顺）

机械检查全部通过，未发现需要改写的句子。

| 规则 | 结论 | 检查结果 |
|---|---|---|
| 不用分号连接动作 | 通过 | 全文无 `；`。 |
| 中文句号后不加空格、中英之间加空格 | 通过 | 无全角空格，无中英文紧贴（`[\u4e00-\u9fff][A-Za-z0-9]` 无匹配）。 |
| 说明句不超过 40 字 | 通过 | 去掉 Markdown 标记后最长句为 `:49`，39 字；其余 8 到 37 字。 |
| 去虚动词 | 通过 | 无「进行」「加以」「作出」「予以」。 |
| 去套话与营销形容词 | 通过 | 无「需要注意的是」「在一定程度上」，无「无缝」「强大」「赋能」「闭环」「一站式」。 |
| 无防御性句式 | 通过 | 无「可能」「暂时」「仅供参考」「尚未」「不代表」「不等于」「只证明」。 |
| 一段不超过 6 句 | 通过 | 最长段落为能力列表，8 条列表项，不属于连续成段句子。 |
| 正文 40 到 100 行 | 通过 | 52 行。 |

## 7. 观察项（结论：不修改）

1. `docs/README.zh-CN.md:4` 写「为 Flutter 应用管理版本」。英文对应句 `README.md:4` 写 "adds Git version control"。
   中文句子已含产品名 QFLIStudio Git，语义不丢失。保留原文，不改成「提供 Git 版本控制」，因为改动属于同义替换，不修正任何事实。
2. `docs/README.zh-CN.md:20-21` 两行之间没有空行。按 CommonMark 会渲染成同一段。两句都含链接，事实正确，只影响排版密度。
3. `docs/README.zh-CN.md:49-50` 把第三方许可证拆成两句。英文 `README.md:48` 也是一句加一句的结构，两版一致。

以上三项都不改动：改动不增加信息，只会让已发布文本与繁中版、英文版产生新的措辞差异。

## 方法与本轮边界

全部工作是只读的文本与 Git 元数据检查：文件读取、`Get-Content` 行号、`git rev-parse`、`git hash-object`、
`git diff --stat`、`git grep`、`gh repo view`、`gh release list`。没有运行构建、测试、分析、lint、依赖安装，
没有下载产物，没有本地脚本执行，没有 Git 提交或分支操作。

行号取自上述 revision。渲染结论按 CommonMark 规则推断，未做渲染预览。CI 结论不在本报告范围，
由主 agent 在托管 runner 上读取。
