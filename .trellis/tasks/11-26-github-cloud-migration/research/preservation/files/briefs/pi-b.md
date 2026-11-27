# 派工说明：Pi B（CI）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`，再读任务目录的 `prd.md`、`design.md`、`implement.md`。

- worktree：`D:\MyNewProjects\_wt\qfli_git\pi-b`
- 分支：`wt/pi-b`（已检出）

## 你负责的文件

`.github/workflows/native.yml`、`tool/install_ohos_sdk.sh`、`tool/ci/`、`tool/import_artifacts.py`。

## 参考（只读）

- `D:\MyNewProjects\qfli_go\.github\workflows\native-runtime.yml`：照抄 Actions 的 SHA 锁定写法、NDK 安装步骤、权限和并发设置。
- `D:\MyNewProjects\qfli_go\tool\ci\install_ohos_sdk.ps1`：改写成 bash 版 `tool/install_ohos_sdk.sh`，取 SDK 包中的 Linux native 包。SDK URL 和 SHA-256 与 qfli_go 相同。
- `D:\MyNewProjects\qfli_go\tool\ci\collect_native.py`：产物收集和清单的写法。

## 工作内容

1. 写 `.github/workflows/native.yml`，任务按 `design.md` 第 4 节。
   - 构建一律调用 `tool/fetch_sources.py` 和 `tool/build_native.sh --platform <p> --abi <abi> --out <dir>`。这两个脚本由 Pi A 实现，你不要实现它们。
   - `example-android` 和 `example-ios` 用 `subosito/flutter-action`（锁 SHA）安装 Flutter stable。先下载对应平台产物，用 `tool/import_artifacts.py` 导入，再在 `example/` 下构建。
   - `release` 任务只在 `native-v*` 标签运行，需要 `contents: write`。其他任务保持 `contents: read`。
2. 写 `tool/ci/collect_artifacts.py`：
   - 输入构建输出目录，输出产物目录。
   - 写 `manifest.json`：平台、ABI、上游版本（读 `third_party/versions.json`）、提交 SHA、每个文件的大小、zip 压缩后大小、SHA-256。
   - Android 和鸿蒙：用 `llvm-readelf -lW` 检查每个 LOAD 段对齐为 `0x4000`。用 `llvm-nm -D --defined-only` 检查只导出 `qg_` 前缀符号。检查失败时返回非 0。
   - 复制许可证文件。
3. 写 `tool/ci/test_*.py` 单元测试：用伪造的 readelf/nm 输出测试检查逻辑。
4. 写 `tool/import_artifacts.py`：
   - 输入：本地产物目录，或 GitHub Release 的 tag 名（从 `https://github.com/azurekiln2333/qflistudio-git/releases/download/<tag>/<name>` 下载）。
   - 校验 `manifest.json` 中的 SHA-256。
   - 复制到 `android/src/main/jniLibs/<abi>/`、`ohos/libs/<abi>/`、`ios/Frameworks/qfli_git.xcframework`。
   - 写 `native_libs.lock.json`：来源提交、各文件 SHA-256。
   - 只用 Python 标准库。
5. 为 `import_artifacts.py` 写单元测试：校验成功和校验失败两种情况。

## 本地验证（结果写进报告）

- `python -m unittest discover -s tool/ci -p "test_*.py"` 通过。
- 用 Python 的 YAML 解析器或 `actionlint`（如可用）检查 `native.yml`。
- `bash -n tool/install_ohos_sdk.sh` 通过。
- 你无法运行 GitHub Actions。在报告里列出你没有验证的步骤。
