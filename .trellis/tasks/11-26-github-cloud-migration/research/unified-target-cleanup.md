# Unified target verification and old-directory preservation procedure

2026-11-27; Git snapshot started 08:41:48 +08:00. **PLANNING ONLY; no migration or cleanup executed.**
Inputs: unified directive `D:/MyNewProjects/_orchestra/qfli-unified-migration.md`, parent `E:/MyNewProjects/QFLIProjects/AGENTS.md`, and existing `migration-cleanup.md`, `hygiene.md`, `coordination.md`. Reused their inventory; inspected current gaps only.
Only this report was written. No build/test/analyzer/install/download, WSL invocation, drive enumeration, Git mutation, gate request, target-agent contact, move, deletion or unregister occurred.

## Current read-only snapshot

All Git queries used `GIT_OPTIONAL_LOCKS=0`, `GIT_NO_LAZY_FETCH=1`, `GIT_TERMINAL_PROMPT=0`; console output only, no target output files.

| Property | Source | Target |
|---|---|---|
| Root | `D:/MyNewProjects/qfli_git` | `E:/MyNewProjects/QFLIProjects/qflistudio-git` |
| Branch | `main` | `main` |
| HEAD | `95cb99b538422de18e9a6dca906791f67294452e` | `697291a27818612ae9dc53d83d4f99fa5887908e` |
| HEAD tree | `8d6f8f0decddb230c3798fd924da3c212f7d9448` | `6770986e10d5865eb2dec187c1bc577697a409b6` |
| Porcelain, all untracked | 12 untracked migration-task files before this report; no tracked modifications | Empty: clean |
| Local `origin/main` | `697291a27818612ae9dc53d83d4f99fa5887908e` | Same |
| Registered worktrees | Main plus 15 linked worktrees | Target root only; independent `.git` |
| Origin fetch URL | `https://github.com/azurekiln2333/qflistudio-git.git` | Same |
| Origin push URL | `https://github.com/azurekiln2333/qflistudio-git.git` | Same |

`remote get-url --all origin`, `remote get-url --push --all origin`, and `remote -v` show only GitHub origin, with no alternate fetch/push URL. Source divergence against its locally cached origin/main is `0 11`; this is not fresh server-state evidence.
**HEAD and tree are unequal; source is not clean. No source/worktree retirement gate passes.** Target is already populated: no clone is needed on this evidence; do not replace it with stale source or copy source `.git` over it.
Target `HEAD:AGENTS.md` contains only Trellis instructions, not the parent cloud-only policy. Coordinator must eventually commit the verbatim parent rules into repository policy while retaining Trellis instructions; parent policy alone does not satisfy fresh-clone coverage.
Planned backup root: **`D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`**. Literal existence check: absent; it was not created.

## Preservation gates and coordinator-only future procedure

1. Keep this task in planning. This procedure is not implementation approval, a push request, deletion authority, or a target handoff. Coordinator owns all later execution and target contact.
2. Before any relocation, coordinate/quiesce relevant writers, re-read source and every registered worktree's status/refs, and reconcile against the existing branch audit. Preserve main plus all 15 linked trees, their `.git` links and common `D:/MyNewProjects/qfli_git/.git`; never move the common directory while linked trees depend on it.
3. Preserve all unique commits, tracked changes, untracked source and durable Trellis tasks/specs/research/journals/workflow/instructions. Existing audit identifies `dv/pi-a:DEVICE_REPORT.md` and four distinct `xc/pi-a..d:CROSS_CHECK.md` histories: retain each provenance separately, never overwrite same-name reports. No blanket worktree removal, reset, clean, prune, or branch deletion.
4. Live recheck confirms `D:/MyNewProjects/_wt/qfli_git/pi-c/assets/cacert.pem` and `D:/MyNewProjects/_wt/qfli_git/pi-c/pubspec.lock` remain untracked. Preserve separately for provenance review; do not overwrite main's CA or treat these as disposable generated files.
5. Coordinator must preserve/reconcile all valid source and portable Trellis progress, obtain fresh GitHub/cloud receipts, and later prove source and target HEAD/tree equality plus empty `git status --porcelain --untracked-files=all` on both. Record each worktree's disposition and recovery location; clean main alone does not preserve linked-worktree work.
6. Keep tracked native payloads, lock/provenance and packaging source out of generic cache cleanup. Prior reports document their dependencies; the unified publication prohibition requires the coordinator's separate safe cloud-hydration/source-only transition, not blind directory removal or recommitting prohibited binaries. Back up generated/private content instead of discarding it.
7. Before any approved relocation, establish the backup root above outside public Git. Use collision-free source-drive-relative namespaces, e.g. `<backup>/D/MyNewProjects/_wt/qfli_git/fx-a/native/build/`; retain exact original paths, ownership, refs and relocation receipts. Restrict private/credential access; do not publish backup contents or secrets in manifests.
8. Establish a verified recoverable backup before releasing any original location: coordinator records inventory, content integrity, permissions/link handling and recovery mapping. If verification fails, leave originals in place. No overwrite, no deletion, no unregister, no cleanup commands are authorized here. Backup verification must not build, test, analyze code, install or download artifacts.
9. Revalidate each exact candidate below immediately before use; stop on concurrent change, tracked/source overlap, junction/reparse traversal or overlap with any protected WSL root/ancestor. Leaf checks found ordinary directories, not permission to follow ancestors or sweep their parents. Never widen the list with wildcards.
10. Private files, identity and active session state require owner review and protected backup, not publication. Preserve `.trellis/.developer` and `.trellis/.runtime/` until sessions are safely handed off; never transplant stale runtime pointers to target. No private-content relocation inventory beyond the existing audit was established here.
11. After preservation and integration gates pass, coordinator may arrange backup-only relocation of approved generated/private entries. All old source/worktree roots remain preserved until final target-owner acknowledgement of the exact revision, portable Trellis completeness and cloud-only rules; no root retirement is authorized by this report.
12. Final coordinator record must include backup receipts, per-worktree decisions, immutable HEAD/tree IDs, clean statuses, GitHub-only fetch/push URLs, cloud CI evidence and target acknowledgement. Any failure keeps cleanup blocked. No local validation or artifact downloads; no target writes by this research peer.

## Exact existing old-directory candidates — backup proposal only

These are the previously audited generated/cache directories, rechecked individually with literal `Get-Item` (no recursion/drive scan). Every listed path existed. **Candidate means owner-reviewed backup/relocation, never deletion permission.**

```text
D:/MyNewProjects/qfli_git/.trellis/scripts/common/__pycache__/
D:/MyNewProjects/_wt/qfli_git/dv-a/example/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/dv-a/example/android/.gradle/
D:/MyNewProjects/_wt/qfli_git/dv-a/example/build/
D:/MyNewProjects/_wt/qfli_git/dv-a/example/ios/Flutter/ephemeral/
D:/MyNewProjects/_wt/qfli_git/dv-a/example/ohos/node_modules/
D:/MyNewProjects/_wt/qfli_git/fx-a/native/build/
D:/MyNewProjects/_wt/qfli_git/fx-b/tool/__pycache__/
D:/MyNewProjects/_wt/qfli_git/fx-b/tool/ci/__pycache__/
D:/MyNewProjects/_wt/qfli_git/fx-c/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/fx-c/build/
D:/MyNewProjects/_wt/qfli_git/fx-c/example/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/fx-d/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/fx-d/example/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/fx-d/example/build/
D:/MyNewProjects/_wt/qfli_git/fx-d/example/ios/Flutter/ephemeral/
D:/MyNewProjects/_wt/qfli_git/fx-d/example/ohos/node_modules/
D:/MyNewProjects/_wt/qfli_git/integration/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/integration/build/
D:/MyNewProjects/_wt/qfli_git/integration/example/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/integration/example/android/.gradle/
D:/MyNewProjects/_wt/qfli_git/integration/example/build/
D:/MyNewProjects/_wt/qfli_git/integration/example/ios/Flutter/ephemeral/
D:/MyNewProjects/_wt/qfli_git/integration/example/ohos/node_modules/
D:/MyNewProjects/_wt/qfli_git/integration/tool/__pycache__/
D:/MyNewProjects/_wt/qfli_git/integration/tool/ci/__pycache__/
D:/MyNewProjects/_wt/qfli_git/pi-a/dist/
D:/MyNewProjects/_wt/qfli_git/pi-a/native/build/
D:/MyNewProjects/_wt/qfli_git/pi-c/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/pi-c/build/
D:/MyNewProjects/_wt/qfli_git/pi-d/example/ios/Flutter/ephemeral/
D:/MyNewProjects/_wt/qfli_git/pi-d/example/ohos/node_modules/
D:/MyNewProjects/_wt/qfli_git/xc-a/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/xc-a/build/
D:/MyNewProjects/_wt/qfli_git/xc-a/example/.dart_tool/
D:/MyNewProjects/_wt/qfli_git/xc-d/tool/__pycache__/
D:/MyNewProjects/_wt/qfli_git/xc-d/tool/ci/__pycache__/
D:/MyNewProjects/_wt/studio-git-integration/qfli_git/.dart_tool/
D:/MyNewProjects/_wt/studio-git-integration/qfli_git/native/build/
D:/MyNewProjects/_wt/studio-git-integration/qfli_git/tool/__pycache__/
D:/MyNewProjects/_wt/studio-git-integration/qfli_git/tool/ci/__pycache__/
```

Target cache `E:/MyNewProjects/QFLIProjects/qflistudio-git/.trellis/scripts/common/__pycache__/` also still exists, but is outside old-directory scope and reserved to its coordinator. No new candidates were inferred for `pi-b`, `xc-b`, `xc-c` or other private files.
Never sweep `D:/MyNewProjects/_wt/`, `_wt/qfli_git/` or `_wt/studio-git-integration/`: sibling worktrees and unaudited briefs/evidence/spike/tools/handoff content are protected. Preserve platform source, lockfiles, scripts, licenses, `.dsh` and instruction directories; generated-looking names alone do not establish disposability.

## Registered WSL storage — unconditional exclusions

Current registry-only read of `HKCU:/Software/Microsoft/Windows/CurrentVersion/Lxss` confirms all five registrations below. No `wsl` command, launch, mount or drive re-enumeration was performed. Runtime stopped/running state was not rechecked; the old audit's stopped state is historical only.

| Distribution | Protected registered BasePath | Backing file |
|---|---|---|
| Ubuntu | `D:/WindowsExt/Subsystem/Ubuntu/Ubuntu_2204.1.7.0_x64/` | Registry VhdFileName absent; actual file not established |
| qfli-terminal-test | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/ubuntu/` | `ext4.vhdx` |
| qfli-terminal-al3-clean | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3-clean/` | `ext4.vhdx` |
| qfli-terminal-al3-test | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3/` | `ext4.vhdx` |
| qfli-java-build | `D:/MyNewProjects/qfli_java/build/wsl/qfli-java-build/` | `ext4.vhdx` |

Exclude these entire roots, contents, backing files and any operation on their ancestors that could affect them, including `.artifacts/`, `build/` and junction targets. None belongs to this Git cleanup. No unregister, deletion, move/export, compact, shutdown, registry change or distro launch; product-owner preservation decisions remain separate.

## Explicitly unverified / deferred

Fresh GitHub refs/CI, final target acknowledgement, all-worktree dirty-state refresh, candidate contents/integrity/private-data classification, ancestor reparse resolution and backup recovery are unverified here. Existing branch/report conclusions are reused historical evidence, not a new full audit. WSL runtime state and Ubuntu backing filename remain unverified. Coordinator must resolve these before relocation; no further exploration was undertaken.

Evidence commands: read-only `symbolic-ref`, `rev-parse HEAD HEAD^{tree}`, `status`, `remote get-url` (fetch and push, `--all`), `remote -v`, `worktree list --porcelain`, `rev-list --left-right --count`, `show HEAD:AGENTS.md`; literal candidate/backup metadata and Lxss registry reads. No fresh GitHub claim or CI completion is asserted.
