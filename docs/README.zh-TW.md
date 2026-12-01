# QFLIStudio Git
[English](../README.md) | [简体中文](README.zh-CN.md) | 繁體中文

QFLIStudio Git 為 Flutter 程式管理版本。
使用者可以儲存變更，分享專案歷史。

## 能力

- 建立或開啟儲存庫，也就是 Git 儲存專案歷史的資料夾。
- 複製遠端儲存庫，查看複製進度。
- 選擇要提交的檔案，或暫存全部變更。
- 提交變更，查看過去的提交紀錄。
- 建立分支，在分支之間切換。
- 合併分支，列出需要解決衝突的檔案。
- 查看檔案變更和目前的分支狀態。
- 管理遠端儲存庫、擷取更新、推送提交或取消網路操作。

## 使用方

[QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core) 使用本外掛提供 Git 功能。
[QFLIStudio](https://github.com/azurekiln2333/qflistudio-next) 透過 QFLIStudio Core 使用本外掛。

本外掛支援 Android、iOS 和 OpenHarmony。

## 使用方法

在專案的 `pubspec.yaml` 中加入相鄰儲存庫：

```yaml
dependencies:
  qfli_git:
    path: ../qflistudio-git
```

## 不支援

- 瀏覽器應用程式。
- Windows、macOS 和 Linux 應用程式的原生函式庫套件。

## 相關專案

- [QFLIStudio](https://github.com/azurekiln2333/qflistudio-next)：使用 QFLIStudio Core 的應用程式。
- [QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core)：QFLIStudio 應用程式的共用元件。

## 授權條款

採用 GPL-3.0-or-later 授權條款，請見 [LICENSE](../LICENSE)。

libgit2、Mbed TLS 和 Mozilla 憑證包使用各自的授權條款。
詳見[第三方授權說明](../third_party/README.md)。

開發文件：[docs/development.md](development.md)。
