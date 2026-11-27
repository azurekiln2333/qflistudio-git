<!-- TRELLIS:START -->
# Trellis Instructions

These instructions are for AI assistants working in this project.

This project is managed by Trellis. The working knowledge you need lives under `.trellis/`:

- `.trellis/workflow.md` — development phases, when to create tasks, skill routing
- `.trellis/spec/` — package- and layer-scoped coding guidelines (read before writing code in a given layer)
- `.trellis/workspace/` — per-developer journals and session traces
- `.trellis/tasks/` — active and archived tasks (PRDs, research, jsonl context)

If a Trellis command is available on your platform (e.g. `/trellis:finish-work`, `/trellis:continue`), prefer it over manual steps. Not every platform exposes every command.

If you're using Codex or another agent-capable tool, additional project-scoped helpers may live in:
- `.agents/skills/` — reusable Trellis skills
- `.codex/agents/` — optional custom subagents

Managed by Trellis. Edits outside this block are preserved; edits inside may be overwritten by a future `trellis update`.

<!-- TRELLIS:END -->

# QFLI product workspace rules

These rules apply to every agent and every repository under this directory.
The user requires all builds and tests to run on GitHub-hosted runners.

- Do not run local builds, tests, benchmarks, emulators, or native compilation.
- Do not run dependency installation, SDK installation, or dependency restore.
- Do not download build artifacts, installers, SDKs, or build caches to this workspace.
- Do not run Flutter, Dart, Gradle, CMake, Ninja, Xcode, Hvigor, or package-manager commands that generate output.
- Read and edit source locally. Inspect Git metadata and text without creating build or test outputs.
- Run validation through the repository's GitHub Actions workflows. Read results through GitHub API or log output.
- Keep artifacts on GitHub. Record immutable source revisions, run IDs, job conclusions, checksums, and signing limitations in Trellis.
- Keep durable Trellis tasks, specs, research, journals, and project instructions in version control. Keep local runtime/session state and secrets ignored.
- Use GitHub as the sole remote for migrated clones. Check both fetch and push URLs.
- Preserve another agent's work. Coordinate repository ownership and handoff through Herdr.
- Do not delete shared WSL distributions or old source workspaces without the owning coordinators' preservation decision.
- Folder names follow GitHub repository names. Shared core is `qflistudio-core`; its Dart package name remains `qfli_studio_core`.

Each repository must also commit these restrictions in its own AGENTS.md or project policy so fresh clones on another PC retain the rules. This parent file is a convenience copy, not a substitute for versioned repository policy.

Initial coordinated writer: SQL coordinator, Herdr w62:p1, 2026-11-26.

## Migration-only native baseline exception

For the approved Git migration only, retain these seven already-tracked API 3 payloads byte-for-byte from baseline `697291a27818612ae9dc53d83d4f99fa5887908e`: `android/src/main/jniLibs/arm64-v8a/libqfli_git.so`, `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so`, `android/src/main/jniLibs/x86_64/libqfli_git.so`, `ohos/libs/arm64-v8a/libqfli_git.so`, `ohos/libs/x86_64/libqfli_git.so`, `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git`, and `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git`. This is not permission to add, rebuild, download, replace or re-import native binaries. Keep the schema-2/API-3 `native_libs.lock.json`, its three locked XCFramework plists, the pinned CA and current app/core pins unchanged. Immutable native publication, cloud hydration, pin promotion and tracked-payload removal are deferred to the planning-only `.trellis/tasks/11-27-native-api3-immutable-hydration/` task; all other generated output remains excluded. See [.trellis/spec/backend/cloud-execution.md](.trellis/spec/backend/cloud-execution.md) for execution and publication boundaries.
