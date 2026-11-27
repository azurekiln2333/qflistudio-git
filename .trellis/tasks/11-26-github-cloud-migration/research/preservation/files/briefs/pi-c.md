# 派工说明：Pi C（Dart 插件）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`，再读任务目录的 `prd.md`、`design.md`、`implement.md`。

- worktree：`D:\MyNewProjects\_wt\qfli_git\pi-c`
- 分支：`wt/pi-c`（已检出）

## 你负责的文件

`pubspec.yaml`、`analysis_options.yaml`、`lib/`、`android/`、`ios/`、`ohos/`、`test/`、`LICENSE`、`README.md`、`CHANGELOG.md`。

不要建 `example/`（Pi D 负责）。不要写 `assets/cacert.pem`（Pi A 负责），但要在 `pubspec.yaml` 声明这个资源。

## 参考（只读）

- `D:\ProgramFiles\flutter_ohos\packages\flutter_tools\templates\plugin_ffi\`：FFI 插件模板，含 `android.tmpl`、`ios.tmpl`、`ohos.tmpl`。
- `D:\MyNewProjects\qfli_go\lib\native_go_analysis_ffi.dart`：现有项目打开动态库的写法。

## 工作内容

1. `pubspec.yaml`：包名 `qfli_git`，`publish_to: none`，Dart SDK `^3.11.0`。`flutter.plugin.platforms` 下 android、ios、ohos 均设 `ffiPlugin: true`。依赖只用 `ffi`、`path_provider`、`path`。鸿蒙的 `path_provider` 支持参照 `D:\MyNewProjects\qfli_studio_core\pubspec.yaml`（`path_provider_ohos`）。
2. `lib/src/bindings.dart`：手写 `dart:ffi` 绑定，签名与 `design.md` 第 2 节逐一对应。`qg_error` 用 `Struct` 定义，`message` 为 512 字节数组。
3. `lib/src/library.dart`：按 `design.md` 第 5 节打开库。支持环境变量 `QFLI_GIT_LIBRARY` 覆盖。
4. `lib/src/repository.dart` 和 `lib/qfli_git.dart`：按 `design.md` 第 6 节实现。
   - 每个操作用 `Isolate.run`。`qg_repo` 指针不跨 isolate。
   - `CancelToken` 用 `malloc` 分配 `Int32`，把地址（int）传进后台 isolate。`dispose` 释放内存。
   - 所有 `malloc` 出来的字符串和结构都在 `finally` 里释放。
   - 令牌不写文件，不打印，不放进异常消息。
   - `QfliGit.ensureInitialized` 从 `packages/qfli_git/assets/cacert.pem` 读取证书，写到应用支持目录，再调用 `qg_init`。
5. `android/build.gradle`：参照模板，删除 CMake 配置。预编译库目录 `src/main/jniLibs/<abi>/`（只建 `.gitkeep`，不提交 `.so`）。
6. `ios/qfli_git.podspec`：`vendored_frameworks = 'Frameworks/qfli_git.xcframework'`，iOS 最低 13.0。`ios/Frameworks/.gitkeep`。
7. `ohos/`：参照 `ohos.tmpl` 建 HAR 模块，删除 `externalNativeOptions`。预编译库目录 `ohos/libs/<abi>/`（只建 `.gitkeep`）。
8. `test/`：纯 Dart 单元测试，覆盖 JSON 解析（status、head、conflicts）、错误码映射、`MergeOutcome` 映射。不加载原生库。
9. `LICENSE`：GPL-3.0 全文（从 `D:\MyNewProjects\qflistudio\LICENSE` 复制）。`README.md`：说明用途、平台、预编译库来源、导入方法、Dart 用法示例。

## 本地验证（结果写进报告）

- 用 `D:\ProgramFiles\flutter_ohos\bin\flutter` 运行 `flutter pub get`、`flutter analyze`、`flutter test`，全部通过。
- 检查每个 FFI 签名与 `design.md` 第 2 节一致，在报告里列出对照表。
