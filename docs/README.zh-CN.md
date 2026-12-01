# QFLIStudio Git
[English](../README.md) | 简体中文 | [繁體中文](README.zh-TW.md)

QFLIStudio Git 为 Flutter 应用管理版本。
用户可以保存改动，分享项目历史。

## 能力

- 创建或打开仓库，也就是 Git 保存项目历史的文件夹。
- 克隆远程仓库，查看克隆进度。
- 选择要提交的文件，或暂存全部改动。
- 提交改动，查看过去的提交记录。
- 创建分支，在分支之间切换。
- 合并分支，列出需要解决冲突的文件。
- 查看文件改动和当前分支状态。
- 管理远程仓库、抓取更新、推送提交或取消网络操作。

## 使用方

[QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core) 使用本插件提供 Git 功能。
[QFLIStudio](https://github.com/azurekiln2333/qflistudio-next) 通过 QFLIStudio Core 使用本插件。

本插件支持 Android、iOS 和 OpenHarmony。

## 使用方法

在项目的 `pubspec.yaml` 中添加相邻仓库：

```yaml
dependencies:
  qfli_git:
    path: ../qflistudio-git
```

## 不支持

- 浏览器应用。
- Windows、macOS 和 Linux 应用的原生库分发包。

## 相关项目

- [QFLIStudio](https://github.com/azurekiln2333/qflistudio-next)：使用 QFLIStudio Core 的应用。
- [QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core)：QFLIStudio 应用的共享组件。

## 许可证

采用 GPL-3.0-or-later 许可证，见 [LICENSE](../LICENSE)。

libgit2、Mbed TLS 和 Mozilla 证书包使用各自的许可证。
详见[第三方许可证说明](../third_party/README.md)。

开发文档：[docs/development.md](development.md)。
