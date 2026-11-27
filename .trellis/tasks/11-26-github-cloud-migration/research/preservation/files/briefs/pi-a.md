# 派工说明：Pi A（原生层）

先读 `D:\MyNewProjects\_wt\qfli_git\briefs\common.md`，再读任务目录的 `prd.md`、`design.md`、`implement.md`。

- worktree：`D:\MyNewProjects\_wt\qfli_git\pi-a`
- 分支：`wt/pi-a`（已检出）

## 你负责的文件

`third_party/`、`native/`（除 `native/build/`）、`tool/fetch_sources.py`、`tool/build_native.sh`、`assets/cacert.pem`。

## 工作内容

1. 写 `third_party/versions.json`：
   - libgit2 v1.9.7 源码包（GitHub tag 归档）的 URL 和 SHA-256。
   - mbedTLS 3.6 LTS 最新补丁版源码包的 URL 和 SHA-256。从 GitHub Releases 选正式发布包。
   - curl.se 的 `cacert.pem`（带日期的固定版本 URL，例如 `https://curl.se/ca/cacert-YYYY-MM-DD.pem`）和 SHA-256。
   - SHA-256 必须由你下载后实际计算。不要编造。
2. 写 `third_party/README.md`：列出上游名称、版本、许可证（libgit2 GPLv2 + 链接例外，mbedTLS Apache-2.0，cacert MPL-2.0）。
3. 写 `tool/fetch_sources.py`：读取 `versions.json`，下载到 `native/build/downloads/`，校验 SHA-256，解压到 `native/build/src/<name>/`。参数 `--update-assets` 把 `cacert.pem` 复制到 `assets/cacert.pem`。只用 Python 标准库。
4. 写 `native/CMakeLists.txt`、`native/include/qfli_git.h`、`native/src/qfli_git.c`、`native/exports.map`。接口严格按 `design.md` 第 2 节。libgit2 选项按第 3 节，以 v1.9.7 的 `CMakeLists.txt` 实际选项名为准。
5. 第一步先验证 libgit2 v1.9.7 能用 mbedTLS 3.6 编过。不能编过时，换成 libgit2 支持的 mbedTLS 版本，并在报告里写明原因。
6. 写 `tool/build_native.sh`，参数按 `design.md` 第 3 节。Pi B 的 CI 会按这个参数调用它，参数名不能改。
7. 写 `native/test/smoke.c`：按 `design.md` 第 4 节冒烟测试流程。本地裸仓库作远端，跑完整流程并校验。HTTPS 匿名 clone 用 `https://github.com/libgit2/TestGitRepository`。主程序返回 0 表示全部通过。
8. 运行 `tool/fetch_sources.py --update-assets`，提交 `assets/cacert.pem`。

## 本地验证（结果写进报告）

- 本机 Android NDK 在 `D:\ProgramData\Android\Sdk\ndk\` 下（如果不在，查找本机实际位置）。CMake 和 Ninja 可用 Android SDK 的 `cmake\<版本>\bin\`。
- 本机鸿蒙 SDK 在 `D:\ProgramFiles\Huawei\OpenHarmony\Sdk\` 或 DevEco Studio 的 `sdk\` 下。用其中的 `native\build\cmake\ohos.toolchain.cmake`。
- 编出 Android arm64-v8a 和鸿蒙 arm64-v8a 的 `libqfli_git.so`。
- 用 `llvm-readelf -lW` 确认 LOAD 段对齐为 `0x4000`。
- 用 `llvm-nm -D --defined-only` 确认只导出 `qg_*`。
- 记录两个 `.so` 的大小。
- 主机冒烟测试：先试 `wsl -d qfli-java-build`。WSL 不可用时，在报告里写明，冒烟测试交给 CI。
- `build_native.sh` 在 Git Bash 里能运行。CI 会在 Ubuntu 和 macOS 上运行它，不要依赖 Windows 专有命令。
