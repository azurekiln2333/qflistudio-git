# Pi 通用规则（每个 Pi 必须遵守）

任务目录：`.trellis/tasks/11-19-git-ci-validation/`。先读该目录的 `prd.md`、`design.md`、`implement.md`。

## 工作位置

- 只在你自己的 worktree 里工作。路径见你的派工说明。
- 不要修改 `D:\MyNewProjects\qfli_git`（主目录）。不要修改其他 Pi 的 worktree。
- 你的 worktree 已经在你的分支上。不需要切换分支。

## 禁止的 git 操作

- 禁止 `git reset`、`git checkout -- <path>`、`git checkout <branch>`、`git switch`、`git restore`、`git stash`、`git clean`、`git rebase`、`git commit --amend`、`git push`、`git tag`。
- 2026-11-01 有一个 Pi 执行 `reset --hard`，清掉了用户约 20 个文件的未提交改动。任何情况下都不要执行上述命令。
- 需要撤销自己的改动时，手动编辑文件改回去，或者新建一个提交。

## 提交

- 用 `git add <具体文件>` 和 `git commit`。
- 提交信息用 Conventional Commits，只写标题和正文。例如 `feat(native): add qg_merge`。
- 不要加 `Co-Authored-By`，不要加 Generated with。
- 不要提交 `*.so`、`*.a`、`*.xcframework`、`*.framework`、下载的上游源码包、令牌、密钥、本机绝对路径。

## 接口约定

- `design.md` 第 2 节（C 接口）、第 3 节（构建脚本参数）、第 6 节（Dart API）是各 Pi 之间的约定。
- 不要自行修改约定。确需修改时，在 `PI_REPORT.md` 的「接口问题」一节写明原因和建议，按原约定继续实现。

## 文本

- 中文文本一句一个动作，用主动语态，不用分号连接动作，不写套话。
- 代码注释用英文，数量与周围代码一致。

## 完成

1. 在 worktree 根目录写 `PI_REPORT.md`，包含：改了哪些文件、怎么验证、验证结果（贴关键输出）、未完成项、接口问题。
2. 提交全部工作和 `PI_REPORT.md`。
3. 回复一行 `DONE pi-x`，然后停止。不要等待新指令以外的事情。

遇到无法解决的阻塞时，同样写 `PI_REPORT.md` 说明阻塞点，提交，回复 `BLOCKED pi-x`。

## 不在本机运行测试（2026-11-19 用户要求）

- 不要在本机运行任何测试、构建或分析：不运行 `flutter test`、`flutter analyze`、`flutter build`、CMake、Ninja、`tool/build_native.sh`、Python 单元测试。
- 不要启动或检查模拟器、虚拟机、qemu，不要使用 WSL。不要查询 emulator、qemu 进程。
- 不要使用 `adb`、`hdc` 操作设备。需要真机时写进报告，由大脑征得用户同意。
- 所有测试和构建都在云端 CI（GitHub Actions 或 CNB）运行。
- 只写代码和提交。验证由大脑推送到 GitHub Actions 完成。
- 需要确认的行为写进报告，由大脑在 CI 里补测试。
