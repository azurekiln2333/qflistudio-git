# Cross-product coordination evidence

2026-11-26. Transport: Herdr prompts/replies to coordinator w5T:p1.

## Ownership

- Git w5T:p1: D:/MyNewProjects/qfli_git -> E:/MyNewProjects/QFLIProjects/qflistudio-git.
- Core w63:p1: qfli_studio_core -> qflistudio-core; owns source/Trellis, core-check and local execution policy, not app packaging or Git native code.
- App w65:p1: qflistudio -> qflistudio-next; owns app-installers.yml, six-platform app installers and Windows companion. Its git-ios-integration consumes Git; the workflow has no workflow_call and is not a universal installer service.
- App owner explicitly acknowledges the two-stage immutable native artifact plan: retain current core/plugin pins and `check_git_payload` / `plugin_provenance`; do not hydrate native-v0.1.1; wait for final schema/CLI/source SHA/run receipts before consumer adoption. App owner retains installer workflow ownership and will not unregister/delete its three WSL distributions.
- Target Git w6N:p1 verified cwd and agreed to remain read-only until final handoff, without pull, commit, push, edits, tasks, builds, tests or downloads. Four target Pi peers are present.

## Pinned consumer contract

- Released app c5f4bc3afe9c81ba488fd3f544d43c3dac061512 pins core 476a30acee21dc486ee2849dd8064a7be665e4d5, which pins plugin 697291a27818612ae9dc53d83d4f99fa5887908e.
- App tool/ci/check_git_payload.py and plugin_provenance.py validate native lock/source digests and require C ABI v3.
- Existing lock producer: 194a6c9dd70873a472e441b67875766541572372, run 44863517943. Independent plugin validation run 44867887807 passed. Core baseline run 45656065902 passed at 476a30a. These are historical baselines, not final migration evidence.
- App owner requests stable cloud hydration contract and final pin. Preserve current release pins until new producer and consumer are green.
- Core sibling path is ../qflistudio-core; package/import remains qfli_studio_core. App owner also tracks vendor overrides under ../qflistudio-core/vendor/re_editor and vendor/xterm.

## Shared resource coordination

Core/app owners confirmed no mutations to qfli_git or its worktrees. No shared WSL cleanup owner has accepted global deletion. All remain inventory-only until cross-product ownership and preservation are resolved. All builds/tests/analyzers/installs/artifact downloads stay on GitHub.
