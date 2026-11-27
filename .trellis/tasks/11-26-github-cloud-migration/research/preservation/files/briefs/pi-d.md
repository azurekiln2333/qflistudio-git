# 派工说明：Pi D（鸿蒙打包验证 + 示例应用）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`，再读任务目录的 `prd.md`、`design.md`、`implement.md`。

- worktree：`D:\MyNewProjects\_wt\qfli_git\pi-d`
- 分支：`wt/pi-d`（已检出）
- 临时验证目录：`D:\MyNewProjects\_wt\qfli_git\spike\`（不在 git 里，可随意使用）

## 你负责的文件

`example/`（整个目录）、`.trellis/tasks/11-19-git-ci-validation/research/ohos-ffi-packaging.md`。

## 第一部分：鸿蒙打包验证（先做）

目标：确认 flutter_ohos 能否把 FFI 插件 HAR 模块里的预编译 `.so` 打进应用 HAP。

1. 在 `spike\` 下用 `D:\ProgramFiles\flutter_ohos\bin\flutter create --template=plugin_ffi --platforms=android,ohos spike_plugin` 建插件。
2. 删除插件 `ohos/build-profile.json5` 里的 `externalNativeOptions`。
3. 用本机鸿蒙 SDK 的 clang（`native\llvm\bin\clang`，目标 `aarch64-linux-ohos` 和 `x86_64-linux-ohos`）编一个只导出 `int qg_api_version(void) { return 1; }` 的 `libqfli_git.so`。链接参数加 `-Wl,-z,max-page-size=16384`。
4. 把 `.so` 放进插件 `ohos/libs/arm64-v8a/` 和 `ohos/libs/x86_64/`。
5. 建一个应用依赖该插件，调用 `DynamicLibrary.open('libqfli_git.so')` 和 `qg_api_version`，界面显示结果。
6. 用 flutter_ohos 构建 HAP（`flutter build hap --debug`）。
7. 解包 HAP（它是 zip），确认 `libs/arm64-v8a/libqfli_git.so` 存在。
8. 有鸿蒙设备或模拟器时（`hdc list targets`），安装运行并截图。当前没有设备时，只做第 7 步，并在报告里写明。
9. 同样方法验证 Android：`.so` 放插件 `android/src/main/jniLibs/<abi>/`，`flutter build apk --debug`，解包确认。本机有 Android 真机（`adb devices`），安装运行并截图。
10. 如果第 7 步失败，验证退路：把 `.so` 放到应用的 `ohos/entry/libs/<abi>/`，重新构建并解包确认。
11. 结论写进 `research/ohos-ffi-packaging.md`：哪种放法可行、构建命令、HAP 内路径、截图路径、失败的尝试和错误信息。

## 第二部分：示例应用

1. 在 worktree 里建 `example/`：`flutter create --platforms=android,ios,ohos --project-name qfli_git_example example`。`pubspec.yaml` 依赖 `qfli_git: path: ../`。
2. 按 `design.md` 第 6 节的 Dart API 写界面。Pi C 正在并行实现这套 API，你按约定调用，不要自己实现 API。
3. 界面：
   - 输入框：远端 HTTPS URL、用户名（可空）、令牌（遮挡显示）、作者名、作者邮箱。
   - 「全流程」按钮：按 `prd.md` R6.2 执行每一步。冲突解决方式：把冲突文件内容改成两边内容拼接，然后 `addAll` 和 `commitMerge`。
   - 每一步一行：步骤名、成功或失败、耗时、错误信息。
   - 「取消」按钮：取消正在进行的网络操作。
   - 顶部显示 `QfliGit.libgit2Version`。
   - 令牌只存在内存里。不写 SharedPreferences，不写文件，不进日志。
4. `example/integration_test/flow_test.dart`：不需要网络。在临时目录 `init` 裸仓库作远端，`clone` 本地路径，覆盖 commit、分支、三方合并、冲突列表、合并提交、push 到本地裸仓库。
5. 因为 Pi C 的 API 还没合入，`example/` 可能暂时无法编译。在报告里列出你调用的每个 API 和参数。

## 本地验证（结果写进报告）

- 第一部分的构建命令和解包结果。
- `example/` 的 `flutter analyze` 结果（缺 API 导致的错误可以接受，单独列出）。
