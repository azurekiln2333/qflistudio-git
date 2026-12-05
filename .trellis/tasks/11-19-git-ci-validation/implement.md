# 执行计划：CI 技术验证

先读 `prd.md`、`design.md`。参考文件（只读）：

- `D:\MyNewProjects\qfli_go\.github\workflows\native-runtime.yml`：CI 结构、Actions 锁定的 SHA、NDK 安装。
- `D:\MyNewProjects\qfli_go\tool\ci\install_ohos_sdk.ps1`：鸿蒙 SDK 下载和校验。
- `D:\MyNewProjects\qfli_c\ohos\entry\src\main\cpp\CMakeLists.txt`：鸿蒙链接参数。
- `D:\ProgramFiles\flutter_ohos\packages\flutter_tools\templates\plugin_ffi\`：FFI 插件模板（含 `ohos.tmpl`）。

## 0. 全体规则（写进每份派工说明）

> 2026-12-05 历史备注：本节与下面第 3 节的产物导入步骤是当时并行派工的原始规则，保留原文不改写。其中“不提交预编译库”的禁令只适用于那轮 Pi 分支产出；七个已跟踪的 API 3 库、锁和 XCFramework plist 由 `AGENTS.md`「Migration-only native baseline exception」按字节保留，并由 `.trellis/spec/backend/cloud-execution.md` 第 3 节「Current native baseline versus deferred publication」固定。该例外不许新增或重建二进制。

- 禁止 `git reset`、`git checkout --`、`git restore`、`git stash`、`git clean`、切换分支、改写历史。
- 只在自己的 worktree 和分支里工作。不改其他 Pi 负责的文件。
- 提交信息用 Conventional Commits，只写标题和正文。不加 `Co-Authored-By`，不加 Generated with。
- 不推送，不打标签，不提交预编译库（`*.so`、`*.xcframework`）。
- 不提交令牌、密钥、本机绝对路径。
- 完成后在 worktree 根目录写 `PI_REPORT.md`：改了什么、怎么验证、结果、遗留问题。然后提交。

## 1. 基线（大脑）

> 2026-12-05 按 `research/reconciliation.md` 的只读核对结果勾选；未勾选项只在核验过的证据前勾。

- [x] 写根目录 `.gitignore`。证据：已跟踪，`git log -- .gitignore` 首条为 `c1d73d1 chore: ignore pubspec lock files`。
- [x] 把默认分支设为 `main`，做初始提交（Trellis 脚手架 + 任务文件）。证据：`git log --reverse` 首条为 `77c3015 chore: bootstrap qfli_git with Trellis and mobile git plan`。
- [x] 添加远端 `origin` = `https://github.com/azurekiln2333/qflistudio-git.git`，推送 `main`。证据：`git remote -v` 只有 origin，fetch/push 均为该 URL；`git ls-remote --heads origin` 为 `d3bb8fd…refs/heads/main`。
- [x] 建集成分支 `integration/git-ci`。证据：`branches-disposition.md` 记为 `origin/main` 祖先；本机与远端现只余 `main`（`git ls-remote --heads origin` 单行）。
- [x] 为 4 个 Pi 建 worktree：`D:\MyNewProjects\_wt\qfli_git\pi-{a,b,c,d}`，分支 `wt/pi-{a,b,c,d}`，基于 `main`。证据：旧路径 `D:\MyNewProjects\_wt\qfli_git\pi-*` 已不存在；迁移后的三个 detached worktree 仍登记且已移到 `E:\MyNewProjects\Temp\ARecyclerBin\`（`git worktree list`）。

## 2. 第一轮：并行实现

| Pi | 窗格 | 负责的文件 | 本地验证 |
|---|---|---|---|
| A 原生层 | w6F:p2 | `third_party/`、`native/`、`tool/fetch_sources.py`、`tool/build_native.sh`、`assets/cacert.pem` | `fetch_sources.py` 校验通过。本机用 Android NDK 编出 arm64-v8a，用鸿蒙 SDK 编出 arm64-v8a。`llvm-readelf -lW` 显示 LOAD 对齐 0x4000。`llvm-nm -D --defined-only` 只有 `qg_*`。主机冒烟测试在 WSL（`qfli-java-build`）或其他 Linux 环境通过。 |
| B CI | w6F:p3 | `.github/workflows/native.yml`、`tool/install_ohos_sdk.sh`、`tool/ci/`、`tool/import_artifacts.py` | `python -m unittest discover -s tool/ci`。workflow YAML 能被解析。`import_artifacts.py` 用伪造产物目录测试校验失败和成功两种情况。 |
| C Dart 插件 | w6F:p4 | `pubspec.yaml`、`lib/`、`android/`、`ios/`、`ohos/`、`test/`、`LICENSE`、`README.md` | `flutter analyze` 无问题。`flutter test` 通过（纯 Dart 部分，如 JSON 解析、错误映射）。 |
| D 鸿蒙打包验证 + 示例应用 | w6F:p5 | `example/`、`research/ohos-ffi-packaging.md`（写在任务目录） | 先做打包验证：在 `D:\MyNewProjects\_wt\qfli_git\spike\` 建最小 ffiPlugin 和应用，`.so` 只导出 `int qg_api_version(void)`。用 flutter_ohos 构建 HAP，确认 `.so` 在 HAP 里，`DynamicLibrary.open` 成功。没有鸿蒙设备时，用模拟器或解包 HAP 检查。结论写进研究文件。再按 `design.md` 第 6 节写 `example/` 和 `example/integration_test/`。 |

依赖处理：

- B 调用 `tool/build_native.sh`，按 `design.md` 第 3 节的参数写。A 必须实现同样的参数。
- C 的绑定按 `design.md` 第 2 节写。A 必须实现同样的签名。
- D 的示例应用按 `design.md` 第 6 节调用 Dart API。C 必须实现同样的 API。
- 发现接口需要改动时，Pi 不自行改接口。Pi 在 `PI_REPORT.md` 写明原因，大脑决定。

完成检测：大脑运行一个后台脚本。4 个 worktree 都出现已提交的 `PI_REPORT.md` 后退出。期间大脑不轮询。

## 3. 大脑审查与集成

- [ ] 逐个审查 4 个分支的差异和 `PI_REPORT.md`。未勾：只能证明四个合入 SHA（`605ee31`/`8331a9d`/`63594f6`/`7c7f4be`）均为 `HEAD` 祖先；审查动作本身不产生可核验的仓库记录，不据此勾选。
- [ ] 按 A → C → B → D 顺序合入 `integration/git-ci`。未勾：四个 SHA 已全部在 `main` 历史上，但合并顺序无法从线性提交历史还原（`git merge-base --is-ancestor` 只证明包含关系）。
- [ ] 本机跑：`flutter analyze`、`flutter test`、`python -m unittest discover -s tool/ci`。未勾：用户要求不在本机运行分析或测试，改由 GitHub Actions（`native.yml` 的 `Dart analyze and tests` 任务）执行。
- [ ] 推送 `integration/git-ci`，手动触发 CI。CI 失败时，把失败任务和日志摘要派给对应 Pi 修复。未勾：该分支已不再存在（`git ls-remote --heads origin` 只返回 `refs/heads/main`），后续验证走 `main` 的 push 与 `pull_request` 触发的 `Native libraries`。
- [ ] CI 全绿后，下载产物，用 `import_artifacts.py` 导入，提交预编译库和 `native_libs.lock.json`。**已被下文取代，保留为历史**。未勾：这一步要求的“CI 全绿后下载并提交产物”已被 `AGENTS.md` 的 migration-only native baseline exception 取代——当时提交的七个库、锁和 plist 按字节保留，禁止再经此路径新增或替换二进制；且 run `47061514375`（`d3bb8fd`）的 `Publish release artifacts` 为 `skipped`，发布侧未验证。

> 未勾项的补证方式：`gh run list --branch main --json databaseId,workflowName,headSha,conclusion`。2026-12-05 该列表里只有 `Native libraries`，`d3bb8fd` 与 `53a32c5` 为 `success`；其余 workflow 是否触发未验证到此步。

回退点：集成分支每合入一个 Pi 打一个本地记录（提交 SHA 写进本文件末尾）。合入出错时，在新分支上重新合入，不改写历史。

## 4. 第二轮：交叉检查

| 检查者 | 被检查者 | 重点 |
|---|---|---|
| A | C | 绑定签名与 `qfli_git.h` 一致，内存释放，取消标志 |
| C | A | C 实现与接口约定一致，错误填写，冲突处理 |
| D | B | CI 产物与插件目录对应，导入脚本 |
| B | D | 示例应用流程完整，令牌不落盘 |

检查者只写 `CROSS_CHECK.md` 并提交。修改由原负责人完成。

## 5. 第三轮：真机全流程

- [ ] Android 真机（已连接）：安装 example，跑全流程和 `integration_test`，截图。未勾：run `47061514375` 的 `Example Android APK` 只产 debug APK 并上传，无真机安装或截图证据。
- [ ] 鸿蒙真机（需用户接上设备并提供测试仓库和令牌）：安装 example，跑全流程和 `integration_test`，截图。未勾：run `47061514375` 的 `OpenHarmony (2 ABIs)` 只构建库；无 cloud HAP 构建、无签名 HAP、无设备运行证据。
- [ ] 记录包体数据（`prd.md` A6），写进 `research/size-report.md`。未勾：`research/size-report.md` 在任务目录中不存在（`Get-ChildItem -Recurse`）。

## 6. 大脑复查与收尾

- [ ] 复查全部截图和报告，包括示例应用的 UI/UX。未勾：本任务 `research/` 下无截图；第 5 节真机项仍未完成。
- [x] 把 `integration/git-ci` 合入 `main`，推送。证据：四个合入 SHA 均为 `main` 祖先，且 `main` == `origin/main` == `d3bb8fd`（`git status -b` 输出 `## main...origin/main`）。
- [ ] 打标签 `native-v0.1.0`，确认 Release 产物。未勾：标签存在（`ef6f3f5`）但记录为失败并由 `native-v0.1.1` 取代；`gh release list` 只有 `native-v0.1.1`。
- [ ] 更新 `.trellis/spec/`：记录原生构建和 FFI 插件的约定。未勾：`.trellis/spec/` 下只有通用的 backend/frontend/guides 文件，无原生构建或 FFI 插件约定条目。
- [ ] 更新父任务的任务地图。未勾：本核对未修改 `.trellis/tasks/11-19-mobile-git/`，任务地图更新仍待父任务负责人确认。

## 集成记录

（大脑填写各 Pi 合入的提交 SHA。）

- 第一轮合入：`605ee31`（A）、`8331a9d`（C）、`63594f6`（B）、`7c7f4be`（D）。
- 第二轮修复合入：`dc7c2e7`（A）、`fdd8a78`（C）、`a1c6a69`（B）、`b6e94f9`（D）。
- 发布：`native-v0.1.1`（`85406ec`）。预编译库导入：`95cb99b`。插件标签：`v0.1.0`（`95cb99b`）。
- `native-v0.1.0` 的 Release 任务失败（`gh` 缺少仓库名），已由 `native-v0.1.1` 取代。

## 验证方式变更（2026-11-19）

用户要求不在本机运行测试、模拟器、虚拟机和 WSL。之后的验证全部走 GitHub Actions：

- 主机冒烟测试、三端原生库、页对齐和导出符号检查、Python 单元测试。
- Dart：插件和示例的 `format`、`analyze`、`test`（`dart-checks` 任务）。
- iOS：模拟器上运行 `example/integration_test/flow_test.dart`。
- Android、鸿蒙真机验证（第 5 节）暂缓。需要真机时先征得用户同意。
