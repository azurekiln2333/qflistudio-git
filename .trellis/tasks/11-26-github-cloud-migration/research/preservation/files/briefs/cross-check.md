# 派工说明：交叉检查（第二轮）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`。其中的禁止操作、提交规则继续有效。

- 你的 worktree：`D:\MyNewProjects\_wt\qfli_git\xc-<你的字母>`，分支 `xc/pi-<你的字母>`（已检出）。代码是集成后的完整版本。
- 任务目录：`.trellis/tasks/11-19-git-ci-validation/`。先读 `design.md`。各 Pi 的报告在 `research/pi-reports/`。

## 分工

| 检查者 | 检查对象 | 重点 |
|---|---|---|
| Pi A | `lib/`（Dart 插件） | 每个 FFI 签名与 `native/include/qfli_git.h` 一致。所有 `malloc`/`calloc` 都在 `finally` 释放。`qg_*_json` 返回的字符串用 `qg_string_free` 释放。`CancelToken` 地址传递正确。`qg_repo` 指针不跨 isolate。令牌不进日志和异常。 |
| Pi C | `native/`（C 实现） | 每个函数的行为与 `design.md` 第 2 节一致。每条失败路径都填写 `qg_error`。所有 libgit2 对象都被释放，没有泄漏。凭据回调第二次进入时返回 `GIT_EAUTH`。`qg_merge` 的四种结果都正确。`qg_merge_commit` 有冲突时返回 `QG_ECONFLICT`。 |
| Pi D | `.github/workflows/native.yml`、`tool/ci/`、`tool/import_artifacts.py` | CI 产物路径与 `import_artifacts.py` 的输入一致。导入后的目录与插件 `android/`、`ios/`、`ohos/` 的预编译库目录一致。Release 任务只在 `native-v*` 标签运行。 |
| Pi B | `example/` | 示例流程覆盖 `prd.md` R6.2 全部步骤。令牌只在内存里。`integration_test/flow_test.dart` 不需要网络。取消按钮真的取消网络操作。 |

## 规则

- 只读检查对象，不修改它们。
- 把发现写进 worktree 根目录的 `CROSS_CHECK.md`。每条写：文件和行号、问题、为什么是问题、建议改法、严重程度（高 / 中 / 低）。
- 只写你确认的问题。不确定的写进「待确认」一节。
- 没有发现问题时也写 `CROSS_CHECK.md`，说明检查了哪些内容。
- 提交 `CROSS_CHECK.md`，回复 `DONE xc-<你的字母>`。
- 每次回复保持简短。一次工具调用只读或写一个文件。
