# Migration handoff and scoped cleanup audit

Date: 2026-11-26. Research only. No builds, tests, dependency installs, artifact downloads, fetches, commits, merges, pushes, cleanup, distro launches or WSL mutations performed. Observations are a point-in-time local snapshot, not proof of current GitHub/CI state. Only this report was intentionally written by this agent.

## Source versus target

| Item | D: source | E: target |
|---|---|---|
| Root | `D:/MyNewProjects/qfli_git` | `E:/MyNewProjects/QFLIProjects/qflistudio-git` |
| Origin fetch/push | `https://github.com/azurekiln2333/qflistudio-git.git` | Same |
| Local main HEAD | `95cb99b538422de18e9a6dca906791f67294452e` | `697291a27818612ae9dc53d83d4f99fa5887908e` |
| Initial status | Main behind origin/main by 11; migration task untracked | Clean main tracking origin/main |
| Git storage | Independent `.git` directory; 15 additional registered linked worktrees | Independent `.git` directory; only target root registered |
| Ignored state observed | `.trellis/.developer`, `.trellis/.runtime/`, `.trellis/scripts/common/__pycache__/` | `.trellis/scripts/common/__pycache__/` |

`git rev-list --left-right --count main...origin/main` returned `0 11` in source. Source `origin/main` and target main both resolved to `697291a`. No fetch was performed. Do not overwrite target with stale source main or copy source `.git` over target. The target does not thereby contain unpublished migration research or unmerged branch/worktree state.

Target `AGENTS.md` contains the normal Trellis-managed instructions: `.trellis/workflow.md`, specs, tasks and journals are authoritative. Target has `.agents/skills/`, `.codex/agents/`, `.pi/agents/` and hooks. Its `.codex/config.toml` retains `AGENTS.md` as primary instructions and `agents.max_depth = 1`; user-level trust/hook activation is not established by project configuration. Source and target AGENTS content is substantively equivalent, despite different byte lengths. No parent AGENTS file was found at the explicitly checked drive/project ancestors.

Herdr inventory showed target agents at `w6N:p1,p2,p3,p4,p5`; coordinator subsequently confirmed `w6N:p1` stays read-only pending final handoff. Do not dispatch implementation or change target lifecycle state from this audit.

## Scoped cleanup manifest — proposal only

All paths below are future candidates for the coordinator, **not permission to delete now**. First re-check dirty/untracked files, references and agent activity. An ignored path is not proof that its contents have no evidentiary value.

Let `W = D:/MyNewProjects/_wt/qfli_git`.

| Exact root or worktree | Observed generated/cache directory candidates |
|---|---|
| Source root | `.trellis/scripts/common/__pycache__/` only |
| `W/dv-a` | `example/.dart_tool/`, `example/android/.gradle/`, `example/build/`, `example/ios/Flutter/ephemeral/`, `example/ohos/node_modules/` |
| `W/fx-a` | `native/build/` |
| `W/fx-b` | `tool/__pycache__/`, `tool/ci/__pycache__/` |
| `W/fx-c` | `.dart_tool/`, `build/`, `example/.dart_tool/` |
| `W/fx-d` | `.dart_tool/`, `example/.dart_tool/`, `example/build/`, `example/ios/Flutter/ephemeral/`, `example/ohos/node_modules/` |
| `W/integration` | `.dart_tool/`, `build/`, `example/.dart_tool/`, `example/android/.gradle/`, `example/build/`, `example/ios/Flutter/ephemeral/`, `example/ohos/node_modules/`, `tool/__pycache__/`, `tool/ci/__pycache__/` |
| `W/pi-a` | `dist/`, `native/build/` — review temporary smoke scripts/output evidence before retiring |
| `W/pi-c` | `.dart_tool/`, `build/` |
| `W/pi-d` | `example/ios/Flutter/ephemeral/`, `example/ohos/node_modules/` |
| `W/xc-a` | `.dart_tool/`, `build/`, `example/.dart_tool/` |
| `W/xc-d` | `tool/__pycache__/`, `tool/ci/__pycache__/` |
| `D:/MyNewProjects/_wt/studio-git-integration/qfli_git` | `.dart_tool/`, `native/build/`, `tool/__pycache__/`, `tool/ci/__pycache__/` |
| E: target | `.trellis/scripts/common/__pycache__/` — target coordinator only, after handoff |

No ignored output was listed for registered `W/pi-b`, `W/xc-b` or `W/xc-c`. Source root had no observed `native/build/`, `build/`, `dist/` or `.dart_tool/` directory. Do not imply that the large generated footprint lives in the main source root: it is concentrated in historical linked worktrees.

Some worktrees also contain ignored generated registrants, Gradle wrapper launchers/JARs, platform `local.properties`, Flutter configuration, npm manifests/lockfiles, pub lockfiles and an IDE module file. Do not recursively erase platform source directories or delete every matching lockfile. Review those files individually under their exact owning worktree, if cleanup is still needed after worktree retirement.

### Explicit keep / shared-storage exclusions

- Keep all `.git` objects, refs and linked-worktree metadata until branch/history reconciliation and target verification are complete. All 15 linked worktrees share the source Git common directory; deleting source `.git` strands them.
- Preserve `.trellis/tasks/`, `.trellis/spec/`, `.trellis/workspace/`, research, journals and instruction/configuration directories. `.dsh/DSH.md` and its skills are tracked instruction content, not disposable cache.
- `.trellis/.runtime/` and `.trellis/.developer` are ignored but hold active-session/identity state; do not wipe during handoff or copy stale session pointers into target.
- Preserve tracked native deliverables in `android/src/main/jniLibs/`, `ios/Frameworks/qfli_git.xcframework/`, `ohos/libs/` and `native_libs.lock.json`. `git ls-files` confirms these binaries are tracked. README's statement that only `.gitkeep` files are committed is stale; it must not drive cleanup.
- Do not delete `D:/MyNewProjects/_wt`, `W`, or `D:/MyNewProjects/_wt/studio-git-integration` wholesale. `W` also contains unregistered `briefs/`, `evidence/`, `spike/`, `tools/` and `HANDOFF-next-agent.md`; the integration parent contains sibling core and app worktrees. Their contents/ownership were not audited here.
- Do not clear shared SDK/toolchain stores, user pub/Gradle/npm caches, sibling repositories, global agent histories or filesystem junction targets. This audit does not establish their exclusive ownership or reclaimable size. No recursive size scan was performed.

## WSL inventory: protect all registered storage

Read-only sources: `wsl --list --verbose` and `HKCU:/Software/Microsoft/Windows/CurrentVersion/Lxss`. All five listed distributions were **Stopped**, WSL version 2. Stopped does not mean disposable. No distro was launched.

| Distribution | Registered BasePath / observed backing file | Observed file length |
|---|---|---:|
| `Ubuntu` (default) | `D:/WindowsExt/Subsystem/Ubuntu/Ubuntu_2204.1.7.0_x64`; registry `VhdFileName` absent; direct listing returned no VHD file | Not determined |
| `qfli-terminal-test` | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/ubuntu/ext4.vhdx` | 19,723,714,560 bytes |
| `qfli-terminal-al3-clean` | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3-clean/ext4.vhdx` | 13,742,637,056 bytes |
| `qfli-terminal-al3-test` | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3/ext4.vhdx` | 7,114,588,160 bytes |
| `qfli-java-build` | `D:/MyNewProjects/qfli_java/build/wsl/qfli-java-build/ext4.vhdx` | 84,817,215,488 bytes |

These are file lengths, not an allocated-space/reclaimability estimate. **None of the registered BasePaths belongs to `qfli_git`. No global WSL deletion, unregister, compact, move, shutdown, registry edit or parent-directory cleanup is authorized or safe as part of this Git migration.** Terminal VHDs sit under an apparently disposable `.artifacts` tree; the Java VHD sits under `build/`. Those directory names do not make registered backing stores cache.

Historical Git native-layer implementation instructions explicitly mention `qfli-java-build` as an optional Linux smoke-test environment. That is evidence of cross-product reuse, not ownership by Git. Any later distro retirement needs a separate owning-product review, explicit approval, verification of registered backing paths and preservation of unique data; do not launch a distro merely to investigate this migration.

## CI ownership and cloud-only handoff

Documented boundaries, not a new cross-product implementation assignment:

- **Git plugin:** owns libgit2/mbedTLS, FFI/native payloads, platform library packaging and its own `.github/workflows/native.yml`. Native source, manifest/ABI checks, Dart checks and plugin example gates belong here.
- **Core:** owns `GitBackend` and the mobile Git page. **Core + app:** own session-branch/workbench integration. Evidence: `origin/main:.trellis/tasks/11-19-mobile-git/prd.md` task map and `research/HANDOFF-git-mobile.md` §§4–5.
- **App:** owns installer payload checks. Evidence: commit `03e351d`, titled `fix: keep installer payload checks in the app workflow`, removes seven lines from the plugin workflow. Do not reintroduce app installer ownership into plugin CI.
- **Other language runtimes / terminal:** no migration or CI work assigned by this audit. The historical handoff cites Go/C build examples as references, not as Git-owned code or storage.

The later `origin/main:.trellis/tasks/11-19-git-ci-validation/implement.md` section `验证方式变更（2026-11-19）` supersedes older local-device/WSL instructions: no local tests, emulators, VMs or WSL; verification runs in GitHub Actions, device work deferred. The current migration request is stricter still: all builds/tests cloud-only. Do not execute even local test/format/static validation commands under this research assignment. Existing instructions in `integration-fixtures.md` permitting local format/static checks do not override this request. Six-platform completion and current cloud results require the coordinator's separate CI audit; they are not asserted here.

## Recommended coordinator checklist

1. Re-read live dirty state, branch tips and worktree registrations immediately before mutation. Preserve all unique commits, Trellis histories and untracked research, including this report; no broad clean/reset/restore or branch deletion.
2. Reconcile source branches with current GitHub main without replacing newer target content. Record the final integrated commit and cloud workflow/run results; retain failed-run/tag evidence.
3. Have target coordinator `w6N:p1` acknowledge the exact final commit, complete Trellis artifacts and cloud-only policy before any target write/resumption. Transfer no source runtime/session pointers.
4. Stop/quiesce only the relevant Git agents with coordinator authorization, then reassess exact cache candidates above. Preserve useful native smoke/evidence files before owner-controlled worktree retirement. Never remove shared `_wt` parents.
5. Keep tracked native payloads and locks; native artifacts are not local build cache. Update contradictory README ownership/import wording in the implementation phase if desired, not by deleting deliverables.
6. Exclude every registered WSL BasePath/VHD, sibling product, shared cache and SDK from Git cleanup. Any later WSL cleanup is a separately scoped, explicitly approved owning-product operation.

### Evidence commands used (read-only)

- `git --no-optional-locks -C <repo> status --short --branch`, `remote -v`, `worktree list --porcelain`, `rev-parse --git-common-dir`, `rev-list --left-right --count main...origin/main`, `log`, `count-objects -vH`.
- `git ... show origin/main:<document>`, `git ... show 03e351d --format=fuller --stat`, `git ... ls-files --others --ignored --exclude-standard --directory` in source, registered Git worktrees and target.
- File reads of target `AGENTS.md`, `.codex/config.toml`; filesystem ancestor/instruction checks; Herdr agent inventory; registry and direct VHD metadata queries. No WSL filesystem mounts or distro execution.
