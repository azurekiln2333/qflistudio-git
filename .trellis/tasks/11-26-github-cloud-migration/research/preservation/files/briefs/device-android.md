# 派工说明：第三轮 Android 真机验证

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`。禁止操作和提交规则继续有效。

- worktree：`D:\MyNewProjects\_wt\qfli_git\dv-a`，分支 `dv/pi-a`（已检出）。代码是 `main` 最新提交，已经导入 `native-v0.1.1` 的预编译库。
- 用 `D:\ProgramFiles\flutter_ohos\bin\flutter`。
- 设备：`adb devices` 里的 Android 真机。优先用 `[REDACTED_DEVICE_ID]`。它设了锁屏密码，屏幕锁着时换另一台已解锁的设备。全部锁屏时照常做第 1、2 步，截图步骤在报告里写明。
- 不要修改任何源码。发现缺陷时写进报告。

## 步骤

1. 在 `example/` 下运行 `flutter test integration_test/flow_test.dart -d <设备>`，贴完整输出。
2. 构建并安装 `flutter build apk --debug`，用 `adb install -r` 安装。
3. 打开应用，截图首页（应显示 libgit2 1.9.7）。截图存到 `D:\MyNewProjects\_wt\qfli_git\evidence\android\`。
4. 远端 URL 填 `https://github.com/libgit2/TestGitRepository`，令牌留空，点「全流程」。clone 到冲突合并的各步应成功，push 步骤会因没有令牌失败。截图每步结果。
5. 记录包体：示例 APK 大小，APK 里每个 ABI 的 `libqfli_git.so` 大小（`unzip -l`）。
6. 写 `DEVICE_REPORT.md`（worktree 根目录）：设备型号和 Android 版本、每步结果、截图文件名、包体数据、发现的问题。提交后回复 `DONE dv-a`。

每次回复保持简短。
