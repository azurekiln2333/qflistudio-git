# 派工说明：修复交叉检查发现的问题（第二轮修复）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`。禁止操作和提交规则继续有效。

- 你的 worktree：`D:\MyNewProjects\_wt\qfli_git\fx-<你的字母>`，分支 `fx/pi-<你的字母>`（已检出）。
- 交叉检查报告在任务目录 `.trellis/tasks/11-19-git-ci-validation/research/cross-check/`。
- 只改你负责的文件。每条修复单独提交，提交信息写明对应的问题编号。
- 每次回复保持简短。一次工具调用只读或写一个文件。
- 完成后在 worktree 根目录写 `FIX_REPORT.md`：每条问题的处理结果和验证输出。提交后回复 `DONE fx-<你的字母>`。

## 大脑的裁定（各 Pi 统一遵守）

- 仓库干净时 `qg_head_json` 的 `state` 为 `"clean"`。合并中为 `"merge"`。其他状态保持现有词。
- `username` 为 `NULL` 或空字符串时用 `"git"`。不读取 URL 里的用户名。

## Pi A：`native/`、`tool/fetch_sources.py`、`tool/build_native.sh`（报告 `c-checks-native.md`）

1. 高-1：`qg_merge` 结果 2 返回前调用 `git_repository_state_cleanup`。`qg_merge_commit` 同时检查 `git_repository_state() == GIT_REPOSITORY_STATE_MERGE`。没有合并在进行时返回 `QG_EINVALID`（把 `GIT_ENOTFOUND` 映射过去）。
2. 中-2：`qg_status_json` 用 `first` 标记加逗号。
3. 中-3：`qg_conflicts_json` 的 `realloc` 用临时变量。
4. 中-4：删除 `username_from_url` 分支。
5. 中-5：`qg_state_token` 对 `NONE` 返回 `"clean"`。更新 `qfli_git.h` 注释。
6. 低-6、低-7：`snprintf` 截断时返回 `QG_EINVALID`。
7. 低-8 和待确认 2：在 `qfli_git.h` 注释写明 `MERGE_HEAD` 上限和 `out_oid` 在各结果下的含义。
8. `smoke.c` 增加普通合并（结果 2）用例：断言之后 `state` 为 `"clean"`，并且 `qg_merge_commit` 返回 `QG_EINVALID`。断言干净仓库 `state` 为 `"clean"`。
9. 验证：本机编 Android arm64-v8a，用 `native/build/run_android_smoke.sh` 在 Android 真机 `[REDACTED_DEVICE_ID]` 上跑冒烟测试，贴输出。

## Pi C：`lib/`、`test/`（报告 `a-checks-dart.md`）

1. 中-2：`CancelToken` 加未完成操作计数。`clone`、`fetch`、`push` 调用前加 1，`finally` 减 1。`dispose()` 在计数不为 0 时推迟释放，计数归零时再释放。加单元测试。
2. 低-3：`GitStatusEntry` 增加 `statusBits`（缺省 0），从 `status_bits` 读取。加解析测试。
3. 低-4：所有 `calloc`/`malloc`/`toNativeUtf8` 放进 `try`，`finally` 判空释放。
4. 低-5：`caFile == null` 时也调用 `qg_init(nullptr, error)`。
5. 高-1：`GitHead.state` 注释改为 `clean` / `merge` 等，与大脑裁定一致。
6. 验证：`flutter analyze`、`flutter test` 通过。

## Pi B：`.github/workflows/native.yml`、`tool/ci/`、`tool/import_artifacts.py`、`third_party/licenses/`（报告 `d-checks-ci.md`）

1. 高-1：Release 打包时 zip 成员不带顶层目录。`import_artifacts.py` 也兼容带一层顶层目录的 zip。补测试。
2. 高-2：`abi` 用白名单校验（android：arm64-v8a、armeabi-v7a、x86_64。ohos：arm64-v8a、x86_64）。补越权测试。
3. 中-3：新建 `third_party/licenses/libgit2.txt`、`mbedtls.txt`、`cacert.txt`。libgit2 和 mbedTLS 的文本从上游源码包复制（本机已解压在 `D:\MyNewProjects\_wt\qfli_git\pi-a\native\build\src\` 下的 `COPYING` / `LICENSE`）。`cacert.txt` 写 MPL-2.0 声明和来源。`test_collect_artifacts.py` 断言三份都进入清单。
4. 低-4：`host-smoke` 直接运行 CMake 产出的 `qfli_git_smoke`，删除手写 `cc` 步骤。
5. 待确认 1：`is_payload` 只认 `libqfli_git.so`。
6. 验证：`python -m unittest discover -s tool/ci -p "test_*.py"` 通过，YAML 能解析。

## Pi D：`example/`（报告 `b-checks-example.md`）

1. 高 B-1：集成测试改为先建 feature 分支并提交，再回主分支做冲突提交，然后合并。断言结果为 `conflicts`。干净状态断言用 `'clean'`。
2. 中 B-2：远端 URL 含 userinfo 时去掉它并提示用 Token 输入框。步骤详情只显示 `host/path`。
3. 低 B-3：取消显示为「已取消」，不显示为失败。
4. 低 B-4：解决冲突后再次调用 `conflicts()`，仍有冲突时在这一步失败并列出文件。
5. 低 B-5：`src/main/AndroidManifest.xml` 加 `INTERNET` 权限。
6. 低 B-6：删除旧工作目录前先改名为 `flow_repo.previous`。
7. 验证：`flutter analyze`、`flutter test` 通过。
