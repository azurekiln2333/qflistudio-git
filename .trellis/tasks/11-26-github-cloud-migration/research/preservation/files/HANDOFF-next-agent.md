# 交接：qfli_git 移动端 git（2026-11-19 晚）

## 必读

- 用户规则在记忆目录 `C:/Users/[PRIVATE_USER]\.claude\projects\D--MyNewProjects-qfli-git\memory\`（MEMORY.md 为索引）。重点：
  - 不开 Claude 子代理。派给 herdr Pi（w6F:p2–p5）。
  - 不在本机跑测试、构建、模拟器、虚拟机、qemu、WSL、adb/hdc。全部走云端 CI。
  - 提交只写 Conventional Commits 标题和正文，不加署名。
  - 禁止破坏性 git 操作。
- Trellis 任务：父任务 `.trellis/tasks/11-19-mobile-git/`，当前子任务 `11-19-git-ci-validation`（in_progress）。读 `prd.md`、`design.md`、`implement.md`。

## 已完成

- 远端：`https://github.com/azurekiln2333/qflistudio-git`（公开）。
- `main` = `95cb99b`，已推送。插件标签 `v0.1.0` 指向它，内含三端预编译库。
- Release `native-v0.1.1`：Android 3 ABI、鸿蒙 2 ABI、iOS xcframework。`native-v0.1.0` 的 Release 失败，已被取代。
- CI 覆盖：主机冒烟测试、三端原生库、页对齐和导出符号、Python 单元测试、Android 示例 APK、iOS 模拟器集成测试。

## 未完成

1. 集成 worktree `D:\MyNewProjects\_wt\qfli_git\integration`（分支 `integration/git-ci`）：
   - `36faeb7`（新增 `dart-checks` CI 任务）已推送，CI 结果未看。
   - `89e656b`（implement.md 集成记录和 CI-only 规则）**未推送**。
   - CI 通过后快进合入 `main` 并推送。
2. Pi A 在 `dv-a` 写 `DEVICE_REPORT.md`（Android 真机验证已按新规则取消）。它在规则下发前启动过一次 Android 模拟器，已确认模拟器进程不在运行。
3. Android、鸿蒙真机验证暂缓。需要真机时先问用户。
4. 子任务 3.3 规范更新、收尾、归档未做。
5. 子任务 2（`qfli_studio_core` 的 `GitBackend` 和移动端 git 页面）未规划，未建任务。内核 `pubspec.yaml` 用 git 地址 + `v0.1.0` 依赖本仓库。

## 读 CI 的方法

- 匿名 API 每小时 60 次。`D:\MyNewProjects\_wt\qfli_git\tools\wait_ci.sh <ref> <sha>` 每 180 秒轮询一次。
- 任务日志需要管理员令牌，读不到。用存储的 git 凭据读日志会被权限规则拦下，不要再试。
- 失败原因看公开注释：`/repos/azurekiln2333/qflistudio-git/check-runs/<job_id>/annotations`。脚本通过 `::error::` 和 `tool/ci/run_annotated.sh` 输出注释。

## 目录

- Pi 派工说明：`D:\MyNewProjects\_wt\qfli_git\briefs\`（`common.md` 为通用规则）。
- 等待脚本：`D:\MyNewProjects\_wt\qfli_git\tools\`。
- 各轮 worktree：`pi-*`（第一轮）、`xc-*`（交叉检查）、`fx-*`（修复）、`dv-a`（真机），都已合入或取消，可以清理。
