# QFLIStudio Git
English | [简体中文](docs/README.zh-CN.md) | [繁體中文](docs/README.zh-TW.md)

QFLIStudio Git adds Git version control to Flutter apps, so people can save changes and share project history.

## Capabilities

- Create or open a repository, the folder where Git keeps a project's history.
- Clone a remote repository and follow its progress.
- Select files for a commit, or include all changed files.
- Save changes as commits and read earlier commits.
- Create branches and switch between them.
- Merge branches and list files with conflicts to resolve.
- Read file changes and the current branch status.
- Manage remote repositories, fetch updates, push commits, and cancel network operations.

## Used by

[QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core) uses this plugin for its Git features.
[QFLIStudio](https://github.com/azurekiln2333/qflistudio-next) uses it through QFLIStudio Core.

The plugin supports Android, iOS, and OpenHarmony.

## How to use

Add the adjacent repository to your project's `pubspec.yaml`:

```yaml
dependencies:
  qfli_git:
    path: ../qflistudio-git
```

## Not supported

- Browser applications.
- Packaged libraries for Windows, macOS, or Linux applications.

## Related projects

- [QFLIStudio](https://github.com/azurekiln2333/qflistudio-next): the application that uses QFLIStudio Core.
- [QFLIStudio Core](https://github.com/azurekiln2333/qflistudio-core): shared components for QFLIStudio applications.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).

Third-party licenses cover libgit2, Mbed TLS, and the Mozilla certificate bundle. See [third-party notices](third_party/README.md).

Developer documentation: [docs/development.md](docs/development.md)
