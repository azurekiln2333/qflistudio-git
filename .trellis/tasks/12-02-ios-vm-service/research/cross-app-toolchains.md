# cross-app-toolchains 与 Git 插件范围映射

日期：2026-12-02。任务：`12-02-ios-vm-service`，实施阶段只读研究。唯一写入为本报告；提交、推送、PR 与 CI 由主 agent `w6N:p1` 负责。

## 结论

**qflistudio-git 是宿主应用进程内使用的 Flutter FFI Git 插件，不是第 12 个语言应用，也不承担独立工具链扩展 APK。** `cross-app-toolchains` 的范围明确为 11 个语言仓库与 next/core；Git 保持 `next → core → qfli_git → libgit2/mbedTLS` 依赖链。当前任务只需记录该边界，不增加扩展包、命令表、跨应用能力声明或签名发布项。

该结论已在 product-rollout 验证并归档，本轮只复核 PRD 和当前源码/pin，不重做既有实现或外部版本调研：

- sibling PRD：`E:/MyNewProjects/QFLIProjects/qflistudio-next/.trellis/tasks/12-02-cross-app-toolchains/prd.md:14–17,70–79`。
- 既有研究：`.trellis/tasks/archive/2026-12/12-02-product-rollout/research/readme-review.md:69–86`。
- 最终归档收据：`.trellis/tasks/archive/2026-12/12-02-product-rollout/research/completion.md:81–83`，再次确认 Git 无扩展 APK/语言能力改动。

## 取证快照

| 对象 | 本轮只读 HEAD / 状态 | 含义 |
|---|---|---|
| 本 task worktree | `e2f04df84a4cd95f52391d6afba761cf894fc615` | `git rev-parse HEAD`；工作目录仅 `E:/MyNewProjects/Temp/qflistudio-git-ios-vm-service-20261202` |
| sibling next | `ce6de100593c33f48d326b0a9cb18a7cfcd25e4b` | 只读源码快照，不是 Git 插件依赖 pin |
| sibling core | `3145f0bb4ea04b1dbb11741fd6d4b339ce32a32b` | 只读源码快照，不是 next 声明的不可变 pin |
| sibling toolchains task | `task.json:6` 为 `planning`；本轮路径检查未发现 `design.md` | 不把规划中的契约当已冻结或已交付 |
| 本 agent 环境 | `PI_PROVIDER=newapi`、`PI_MODEL=gpt-6.1-sol`、`PI_REASONING_LEVEL=max` | PowerShell 环境变量读回；未遇限流或端口错误 |

下文 `next/` 与 `core/` 分别指 `E:/MyNewProjects/QFLIProjects/qflistudio-next/` 与 `E:/MyNewProjects/QFLIProjects/qflistudio-core/`；其余路径均相对本 task worktree。

## 范围表：适用项与排除项

| 能力/交付 | 归属与 Git 适用性 | 证据 |
|---|---|---|
| 11 语言执行能力 | cpp、dart、go、java、json、lua、note、python、rust、sql、web；**不含 Git** | `next/.trellis/tasks/12-02-cross-app-toolchains/prd.md:14–17,57–67` |
| 无桌面图标的纯 Android 工具链 APK | 11 语言仓库额外产出，包名 `com.azurekiln.qfli.<名字>.toolchain`；**Git 排除** | 同 PRD `:23–38,70–79`；本仓 `android/build.gradle:1,24–43` 是承载预编译库的 Android library，无本模块 CMake 构建 |
| `lib<命令>.so`、assets、PATH、ProcessBuilder | 是语言扩展包的命令执行契约；**不能因 Git 文件名也为 .so 就把它当终端命令** | 同 PRD `:32–48`；`lib/src/library.dart:10–14,32–41` 用 `DynamicLibrary.open` 加载库；`native/CMakeLists.txt:138–155` 构建 shared library |
| Git 调用与仓库操作 | **适用：继续经 core 的 NativeGitBackend 在应用内调用 FFI** | `core/lib/git/native_git_backend.dart:5,78–91,129–139`；`core/lib/git/git_backend.dart:41–45` 将 Android/iOS/OHOS 路由到 native backend |
| OHOS `qfli-interop/1` 与能力应答 | 语言编译/执行使用 Want 往返，core 负责共享接收端；**Git 无新增跨应用接收端** | 同 PRD `:50–67,70–77`；Git 的 OHOS 路径仍为 `lib/src/library.dart:40–41` 的进程内动态库 |
| Android ABI 与 16 KB 对齐 | **适用：本插件自身 native 构建约束**，并非扩展包身份；保留 Android 三 ABI，不把 PRD 的两 ABI 当删减 Git ABI 的授权 | 同 PRD `:35` 仅规定扩展包 arm64-v8a/x86_64；本仓 `tool/ci/native_contract.json:39,47,55`；`native/CMakeLists.txt:185–189` 传 16384 页对齐参数 |
| `androidToolchain` 发布索引与中央签名 | 11 语言仓库及 release 协调；**Git 排除，不新增索引/APK** | 同 PRD `:75–79`；`pubspec.yaml:23–33` 仅注册 Android/iOS/OHOS FFI 插件 |
| iOS VM Service 稳定性 | **本任务适用，但与语言扩展包分开**；不以工具链重构或依赖升级修复启动问题 | 本任务 `prd.md:5–7,25–38,62–66`；cross-app PRD 第 1/2 节限定 Android/OHOS |

## 当前依赖、toolchain 与 ABI pin

以下是仓库记录值，不声称为外部最新版本，也不提出升级。

| 项目 | 当前值/边界 | file:line |
|---|---|---|
| next → core | `path: ../qflistudio-core`；此声明不是 Git SHA pin | `next/pubspec.yaml:16–18` |
| core → Git | Git URL 指向 `azurekiln2333/qflistudio-git`；`ref: 697291a27818612ae9dc53d83d4f99fa5887908e` | `core/pubspec.yaml:29–32`；与归档 `readme-review.md:80–86` 一致 |
| Git → core | **无反向依赖**；不把历史 core 协调 pin 当本插件 pubspec 依赖 | `pubspec.yaml:10–21`；`.trellis/spec/backend/cloud-execution.md:193–194` 的历史 `476a30a` 是协调记录 |
| Dart / FFI | SDK `^3.11.0`；`ffi: ^2.1.3`，均是范围约束，不是精确 SDK 锁定 | `pubspec.yaml:7–16` |
| Flutter CI | `FLUTTER_VERSION: '3.41.x'`，是 patch 范围而非固定 commit | `.github/workflows/native.yml:28–30,91,340,376` |
| Android 构建 | NDK `28.2.13676358`；AGP `8.11.1`；compileSdk 36；minSdk/API 24；Java 源/目标 17 | `.github/workflows/native.yml:24,125–132`；`android/build.gradle:13,29–37`；`tool/build_native.sh:169–170` |
| CMake / native | CMake 最低 `3.20`（不是固定安装版本）；C99；shared `qfli_git` 链接 `libgit2package`，mbedTLS 静态依赖单独构建 | `native/CMakeLists.txt:11–13,138–155`；`tool/build_native.sh:213–233` |
| libgit2 源 pin | `1.9.7`；SHA-256 `1a4fbe7589e814777ae76b64734ad80f4ecad22cd33a22682a2aaea4ae5375e7` | `third_party/versions.json:5–11` |
| mbedTLS 源 pin | `3.6.8`；SHA-256 `bc54b818e87f49c0b3281dd85d24adaede0e63b4e822e3fbd49c005a38b9595b` | `third_party/versions.json:14–20` |
| CA pin | `2026-11-05`；SHA-256 `427c064216761a1e72a8b30f0d954d08cb6e4435a82091fb865afd20c8497285` | `third_party/versions.json:25–31` |
| OHOS SDK CI | `5.0.0-Release`；SHA-256 `f06a2a8ae38a3cf01c583557f5a4bb1e6e3626df975599aa71f4a59e9af70ecc` | `.github/workflows/native.yml:25–26,176–179` |
| native API/ABI | API 3；Android arm64-v8a/armeabi-v7a/x86_64，OHOS arm64-v8a/x86_64，iOS device arm64 与 simulator arm64/x86_64 | `tool/ci/native_contract.json:3–6,39,47,55`；`native_libs.lock.json:2–4,364–429` |
| native 锁来源 | schema 2/API 3；source commit `194a6c9dd70873a472e441b67875766541572372`，run `44863517943`，release `null`；不同于 core 消费的源码 ref | `native_libs.lock.json:2–4,35–40` |

## 已完成与尚待协调

### 已完成，直接复用

1. product-rollout 已确认依赖方向及非扩展 APK 范围；本轮查到的 core Git ref 与原研究相同。原文：`readme-review.md:69–86`、`completion.md:81–83`。
2. 既有 hosted PR #1 的 run `46793184573` 在归档收据中记录八项验证 success，含 Android 三 ABI、OHOS 两 ABI、iOS device/simulator 和 example 集成；这是历史收据，**不是当前 iOS VM Service 任务的通过证明**。证据：`completion.md:27–55`；当前任务另记失败 run `46819749688`，见本任务 `prd.md:11–16`。
3. 本轮复核 Android library / CMake shared library / Dart 动态加载三层一致；无需创建 Git 工具链任务、扩展包或重跑 CI。

### 待主 agent / 相应仓库协调

- **next w6D / core w6A / 11 语言仓库 / release w82：**按 sibling PRD `:70–79` 冻结并实现扩展包契约。此次快照仍为 planning，未发现 design.md；本插件无需提前接入。
- **Git 主 agent w6N:p1：**继续本任务的 hosted iOS VM Service 调查；读取本报告并提交唯一报告文件，保留其他 agent 改动。当前任务 `prd.md:25–45,49–59` 明确 CI 与集成归其负责。
- **将来若调整 Git native/pin：**交由独立 `11-27-native-api3-immutable-hydration` 规划及 producer/consumer 联合验证；不在此次语言扩展包或 VM Service 修复中升级/重写。证据：`.trellis/spec/backend/cloud-execution.md:118–140`；本任务 `prd.md:31–32,62–66`。锁、七个受保护 native payload、XCFramework plists、CA、现有消费 pin 均保持。

## 执行记录

先用 `rg` 搜索 sibling `.trellis/tasks` 与本仓 archived product-rollout，再读取命中的 PRD/收据及有针对性的源码/pin。只运行文本读取、`rg`、Git 只读元数据和环境变量读取；未执行本地构建、测试、分析器、安装、artifact 下载或 CI dispatch，未访问外部版本资料。写报告前发现同任务 `research/readme-en.md` 为他人未跟踪文件，保持原样。本报告不代替当前任务 CI 验收。
