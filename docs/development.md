# QFLIStudio Git 开发说明

本文保留原 README 中的集成、API 和原生库说明。
用户介绍见[英文 README](../README.md)。

## 开发与验证规则

本地工作限于源码、文档和 Git 元数据。
构建、测试、格式检查、静态分析、依赖安装和产物下载都在 GitHub 托管 runner 上执行。
执行规则、PR 流程和原生库保留边界见[云端执行规范](../.trellis/spec/backend/cloud-execution.md)。
集成测试的仓库 URL、断言和运行标记见[测试夹具规范](../.trellis/spec/backend/integration-fixtures.md)。
本页中的命令和环境变量说明面向云端工作流维护者。

### iOS 模拟器的 Flutter 日志就绪修复

`example-ios` 固定使用 Flutter 3.41.9，并在首次构建前运行
[`patch_flutter_ios_log_reader.py`](../tool/ci/patch_flutter_ios_log_reader.py)。
补丁回移 Flutter 上游 PR #193142
（提交 `c3ed85ef987759ee54a6bce275490cde2a238dc1`）的日志就绪屏障。
它先等待模拟器日志流输出，再启动应用，防止 VM Service 地址在监听开始前丢失。
其他 job 继续使用原有的 Flutter `3.41.x` 设置。

脚本只接受 GitHub 托管的 macOS runner。
它在修改前检查 SDK 路径、精确 framework revision、源码 SHA-256 和全部替换位置。
初次应用时，脚本把旧工具 snapshot 和 stamp 移入 `RUNNER_TEMP` 的独立目录保留，
让下一次 Flutter 调用重新生成工具缓存。
再次执行时，只有完全匹配的补丁后源码才会被识别为已应用。

维护者通过 Actions 日志检查 `stream ready: first stdout line` 出现在应用启动之前，
随后确认 VM Service 地址、`remote verified` 和 `All tests passed`。
`log process exited before readiness` 表示日志进程提前退出，不是成功就绪。
测试仍受 720 秒期限限制，产品断言和原生库基线保持原样。
补丁脚本的回归测试由 hosted host-smoke job 执行。
完整输入、失败行为及验收要求见[云端执行规范第 9 节](../.trellis/spec/backend/cloud-execution.md#9-hosted-flutter-simulator-log-readiness)。

选定的受支持 SDK 包含上游修复，并通过同样的 PR 和 main 验证后，
移除此临时补丁及其工作流调用。不能仅凭版本号更新就认定修复已包含。

## 结构与平台

Dart 通过 `dart:ffi` 调用 C 接口。
C 层将 libgit2 和 Mbed TLS 静态链接进插件库。
仓库操作在后台 isolate 中执行，原生句柄在执行操作的 isolate 中打开和释放。

| 平台 | 库 | 打包位置 | 架构 |
|---|---|---|---|
| Android | `libqfli_git.so` | `android/src/main/jniLibs/<abi>/` | `arm64-v8a`、`armeabi-v7a`、`x86_64` |
| iOS | 动态 `qfli_git.framework` | `ios/Frameworks/qfli_git.xcframework` | 设备 `arm64`，模拟器 `arm64`、`x86_64` |
| OpenHarmony | `libqfli_git.so` | `ohos/libs/<abi>/` | `arm64-v8a`、`x86_64` |

iOS 最低版本为 13.0，设备和模拟器切片放在同一份 XCFramework 中。
`pubspec.yaml` 将三个平台声明为 `ffiPlugin`。
OpenHarmony 的 `path_provider_ohos` 依赖已在插件中声明。

本仓库保留已跟踪的原生库基线，具体文件和锁定要求见[原生库保留规则](../AGENTS.md#migration-only-native-baseline-exception)。
旧 README 中“三个目录只有 `.gitkeep`”的说明已失效。
库缺失或导出接口不匹配会导致打包或加载失败。

## 原生库来源

原生源码和构建定义位于 [`native/`](../native/)、[`third_party/`](../third_party/) 和 [`native.yml`](../.github/workflows/native.yml)。
上游版本、下载地址和 SHA-256 记录在 [`third_party/versions.json`](../third_party/versions.json)。

- libgit2 版本为 1.9.7。
- Mbed TLS 版本为 3.6.8，属于 3.6 LTS 系列。
- Mozilla CA 证书包采用 `curl.se/ca/` 的日期固定版本。

插件将证书包作为 `assets/cacert.pem` 分发。
三个移动平台使用同一份证书，不依赖各自的系统证书路径。
上游来源和许可证全文索引见[第三方说明](../third_party/README.md)。

## 云端产物与导入

原生工作流在推送 `main`、`integration/**` 或 `release/**` 分支、推送 `native-v*` 标签、向 `main` 发起 pull request，或手动触发 `workflow_dispatch` 时运行。
完整触发条件以 [`native.yml`](../.github/workflows/native.yml) 为准。
每个平台产物包含 `manifest.json`，记录上游版本、文件 SHA-256、大小和源提交 SHA。
发布 job 由 `native-v*` 标签触发。

现有云端导入脚本 [`tool/import_artifacts.py`](../tool/import_artifacts.py) 支持产物目录和 Release 两种来源。
脚本读取清单，检查文件哈希和原生接口契约，然后把库放入平台目录。
它还会重写 `native_libs.lock.json`。
旧 README 中“下载、导入后提交库和锁文件”的步骤属于历史流程。
当前基线保留和后续发布的审批边界见[云端执行规范](../.trellis/spec/backend/cloud-execution.md)。
该规范列出命令参数、来源校验、Release 兼容性和产物保留要求，本页不重复这些契约。

## Hosted validation record

元数据读取时间为 2026-12-05T19:50:45Z（UTC）。以下状态是该时点的 GitHub Actions 快照，本机不执行构建或测试。

### 工作流标识

工作流名称为 `Native libraries`，定义在 [`native.yml`](../.github/workflows/native.yml)。
`native.yml:4` 到 `native.yml:14` 声明三类触发：`push`（分支 `main`、`integration/**`、`release/**`，标签 `native-v*`）、`pull_request`（目标分支 `main`）、`workflow_dispatch`。

### Job 列表

九个 job，按 `native.yml` 中的定义顺序：

| Job id | 名称 | `native.yml` 行 |
|---|---|---|
| `host-smoke` | Host smoke test | 33 |
| `dart-checks` | Dart analyze and tests | 73 |
| `android` | Android (3 ABIs) | 112 |
| `ohos` | OpenHarmony (2 ABIs) | 161 |
| `ios` | iOS (device and simulator) | 207 |
| `native-lock` | Contract, bindings and native lock | 266 |
| `example-android` | Example Android APK | 324 |
| `example-ios` | Example iOS simulator build and test | 360 |
| `release` | Publish release artifacts | 493 |

### `Publish release artifacts` 在普通运行中跳过

`native.yml:500` 的条件为 `if: ${{ !cancelled() && startsWith(github.ref, 'refs/tags/native-v') }}`。
非 `native-v*` 标签的运行一律跳过该 job。已记录的三次运行均为 `skipped`。

### 产物为未签名或 debug 签名

按 `AGENTS.md`，仓库禁止存放签名密钥；正式签名由私有仓 `qflistudio-release` 负责，本仓库 CI 仅允许未签名或 debug 签名的包。
发布 job 只做打包和上传：`native.yml:508` 压缩每个平台的目录，`native.yml:517` 创建或更新 GitHub Release，流程中没有签名步骤。
这些产物用于验证，不是已签名的分发包。

### 本机不执行构建和测试

本地工作限于源码、文档和 Git 元数据。
构建、测试、格式检查、静态分析、依赖安装和产物下载都在 GitHub 托管 runner 上执行。
结果通过 `gh run list --branch main`、`gh run view <run-id> --json` 和 `gh api .../actions/runs/<run-id>/artifacts` 读取。

### 已记录运行

| 运行 | 触发 | 提交 | 状态 | 产物 |
|---|---|---|---|---|
| 47559209427 | `push` | `33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `completed` / `success`；8 个 job `success`，`Publish release artifacts` `skipped` | 4 个，2026-12-19 过期 |
| 47061514375 | `workflow_dispatch` | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `completed` / `success` | — |
| 45999798442 | `push` | `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `completed` / `success` | — |

运行 47559209427 的四个产物：

| 产物 | 产物 id | 过期时间 |
|---|---|---|
| `qfli-git-android-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | 15950055094 | 2026-12-19T19:26:44Z |
| `qfli-git-host-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | 15949386520 | 2026-12-19T19:23:27Z |
| `qfli-git-ohos-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | 15949217426 | 2026-12-19T19:26:44Z |
| `qfli-git-ios-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | 15948887983 | 2026-12-19T19:29:44Z |

运行 47559209427 在 `2026-12-05T19:51:11Z` 结束，`status` 为 `completed`，`conclusion` 为 `success`。
九个 job 中八个 `success`，`Example iOS simulator build and test`（`145798579751`）以 `success` 结束；`Publish release artifacts`（`145798581762`）为 `skipped`，这是 `push` 到 `main` 时 `refs/tags/native-v` 条件不满足的正常结果，不是发布证据。成功证据仅覆盖表中列出的提交。

## 引入插件

目录名采用 `qflistudio-git`，Dart 包名保持 `qfli_git`。
仓库放在应用目录旁时，路径依赖如下：

```yaml
dependencies:
  qfli_git:
    path: ../qflistudio-git
```

插件不发布到 pub.dev，`pubspec.yaml` 中的 `publish_to` 为 `none`。
QFLIStudio Core 使用 Git 依赖固定插件提交，应用通过 Core 引入插件。
更新消费者的固定提交属于单独协调的发布步骤。

## Dart 用法

先调用 `QfliGit.ensureInitialized()`，再创建或打开仓库。
初始化将证书包复制到应用支持目录，然后初始化原生库。
`GitRepository.open()` 仅保存绝对路径，首次仓库操作才打开原生句柄。

下面展示克隆、提交、分支、合并和推送的调用关系。
示例的仓库 URL、目录和凭据由调用方提供。

```dart
import 'package:qfli_git/qfli_git.dart';

const author = GitAuthor('QFLI', 'dev@example.com');

Future<void> run({
  required String url,
  required String path,
  required String baseBranch,
  required Future<void> Function(String path) editFiles,
  required Future<void> Function(List<String> paths) resolveConflicts,
  String? token,
}) async {
  await QfliGit.ensureInitialized();
  print('libgit2 ${QfliGit.libgit2Version}');

  final repo = await GitRepository.clone(
    url: url,
    path: path,
    username: 'git',
    token: token,
  );
  await repo.checkout(baseBranch);
  await repo.createBranch('topic');
  await repo.checkout('topic');
  await editFiles(repo.path);
  await repo.addAll();
  final oid = await repo.commit('feat: add notes', author);
  print('commit: $oid');

  await repo.checkout(baseBranch);
  final outcome = await repo.merge('topic', author);
  if (outcome == MergeOutcome.conflicts) {
    final paths = await repo.conflicts();
    await resolveConflicts(paths);
    await repo.addAll();
    await repo.commitMerge('merge: resolve conflicts', author);
  }

  final cancel = CancelToken();
  try {
    await repo.push(
      refspec: 'refs/heads/$baseBranch:refs/heads/$baseBranch',
      username: 'git',
      token: token,
      cancel: cancel,
    );
  } finally {
    cancel.dispose();
  }
}
```

`createBranch` 的可选 `from` 参数可以指定起始提交，例如 `from: oid`。
`clone` 的 `onProgress` 回调报告接收、解析和检出阶段的进度。

### 私有仓库与凭据

`clone`、`fetch`、`push` 接受 `username` 和 `token`。
`username` 留空时，C 层使用 `git`。
HTTPS 凭据只传给 libgit2 的凭据回调。
同一次操作第二次请求凭据时，回调失败，避免重复请求。
插件不把令牌写入文件、日志或异常消息。
仓库 URL 不接受内嵌凭据，凭据应通过独立参数传入。

### 取消

`CancelToken` 持有原生 `int32_t` 标志。
调用 `cancel()` 将标志设为非零，网络操作随后抛出 `GitException`。
该异常的 `code` 为 `qgECanceled`，`isCanceled` 为 `true`。
操作结束后调用 `dispose()`。
操作仍持有标志时，释放会延迟到最后一个操作结束。

### 错误与合并

失败时，API 抛出 `GitException`：

- `code` 是 libgit2 错误码，或 `qgECanceled`、`qgEConflict`、`qgEInvalid`。
- `klass` 对应 libgit2 的 `git_error_t` 类别，插件自身错误使用 0。
- `message` 是 UTF-8 错误文本。

`MergeOutcome` 包含 `upToDate`、`fastForward`、`merged` 和 `conflicts`。
返回 `conflicts` 时，索引和工作区保存冲突，`MERGE_HEAD` 已写入。
解决并暂存冲突后，调用 `commitMerge` 创建合并提交。
索引仍有冲突时，`commitMerge` 抛出 `qgEConflict`。

## API 索引

| 成员 | 作用 |
|---|---|
| `QfliGit.ensureInitialized()` | 准备证书并调用原生初始化。 |
| `QfliGit.libgit2Version`、`mbedtlsVersion`、`apiVersion` | 读取原生库和接口版本。 |
| `GitRepository.clone()`、`init()`、`open()` | 克隆、创建或按路径打开仓库。 |
| `GitRepository.addAll()` | 暂存全部改动，包括删除，相当于 `git add -A`。 |
| `GitRepository.stagePaths()`、`unstagePaths()` | 暂存或取消暂存指定路径。 |
| `GitRepository.commit()`、`commitMerge()` | 创建提交或合并提交，返回提交 ID。 |
| `GitRepository.createBranch()`、`checkout()` | 创建分支和安全检出分支。 |
| `GitRepository.merge()` | 合并分支并返回 `MergeOutcome`。 |
| `GitRepository.conflicts()` | 列出冲突路径。 |
| `GitRepository.status()`、`head()` | 读取工作区、索引和当前 HEAD。 |
| `GitRepository.diff()`、`log()` | 读取改动内容和提交历史。 |
| `GitRepository.branches()` | 列出本地和远程跟踪分支。 |
| `GitRepository.remotes()`、`setRemote()` | 读取远程仓库配置，创建或更新远程 URL。 |
| `GitRepository.fetch()`、`push()` | 抓取或推送，可传入 `CancelToken`。 |

完整签名和数据类型见 [`lib/src/repository.dart`](../lib/src/repository.dart)。

## 云端主机测试

`QFLI_GIT_LIBRARY` 指定主机测试使用的共享库路径。
工作流将它指向同一次运行产生的主机库。
原 README 中的 PowerShell 形式如下，维护者只能在获准的云端 runner 中使用：

```powershell
$env:QFLI_GIT_LIBRARY = "build/native/libqfli_git.so"
```

未设置此变量，且平台不是 Android、iOS 或 OpenHarmony 时，库加载器抛出 `UnsupportedError`。
这个入口用于主机测试，不是桌面应用分发包。

云端工作流运行 `flutter test`，覆盖 JSON 解析、错误映射、合并结果和原生结构布局。
`test/native_git_ui_test.dart` 还直接调用同次运行的主机库，覆盖真实仓库操作。
缺少主机库时，这组测试失败。
因此，旧 README 中“全部测试只跑纯 Dart”的说明已失效。
示例的 widget 测试和移动集成流程也由工作流执行。

## 许可证

项目采用 [GPL-3.0-or-later](../LICENSE)。
libgit2 使用 GPL-2.0-only 加链接例外，Mbed TLS 使用 Apache-2.0。
Mozilla CA 证书包使用 MPL-2.0。
完整第三方许可证见 [`third_party/licenses/`](../third_party/licenses/)。
