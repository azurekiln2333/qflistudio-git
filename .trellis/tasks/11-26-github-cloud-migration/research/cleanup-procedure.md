# Old-directory cleanup procedure

Approved scope on 2026-11-27: **inventory and preservation only**. No source,
worktree, cache, branch, distribution or VHD deletion is authorized by this task.
Successful migration does not authorize later cleanup automatically.

## Keep intact after migration

- `D:/MyNewProjects/qfli_git/`, especially its common `.git` directory.
- All 15 registered linked worktrees under `D:/MyNewProjects/_wt/`; they depend
  on that common Git directory. Keep their refs, local runtime state and ignored
  evidence until separately reviewed retirement work is authorized.
- `D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`, including exact
  private originals and the `dv-pi-a` incremental bundle. The bundle requires
  the published `95cb99b538422de18e9a6dca906791f67294452e` parent; it is not a
  standalone full-repository backup.
- Existing locked native payloads, source/templates, CA inputs, locks, licenses,
  scripts, Trellis tasks/specs/research/journals and instruction files.
- The old `wt/pi-c` untracked CA placeholder and local `pubspec.lock`. They are
  local provenance, not replacements for main's authoritative dependencies.

## Inventory to use for a future separately authorized cleanup

`unified-target-cleanup.md` contains 41 exact previously observed old-directory
cache/output candidates. `migration-cleanup.md` has their worktree context.
These lists are historical inventories, not executable deletion commands.
In particular, ignored `native/build` directories include hand-written scripts,
patches and probes; preserve those first using `preservation-receipt.md`.

Before any future cleanup, its owner must recheck each literal path and its
resolved absolute location, reject reparse traversal and WSL-root overlap,
freeze relevant writers, verify backups by hashes, and prove recovery of all
unique source and Trellis material. Classify individual leaves; never sweep
`_wt/`, `native/`, `.artifacts/`, sibling repositories or all ignored files.
Recheck all worktree states and the final E-drive handoff receipt before any
worktree retirement. Do not run `git clean`, `reset --hard`, or blanket deletion.

## WSL exclusions

All five current registrations and their entire backing roots remain excluded:

| Distribution | Protected root |
| --- | --- |
| Ubuntu | `D:/WindowsExt/Subsystem/Ubuntu/Ubuntu_2204.1.7.0_x64/` |
| qfli-terminal-test | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/ubuntu/` |
| qfli-terminal-al3-clean | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3-clean/` |
| qfli-terminal-al3-test | `D:/MyNewProjects/qflistudio/.artifacts/terminal-runtime-test/al3/` |
| qfli-java-build | `D:/MyNewProjects/qfli_java/build/wsl/qfli-java-build/` |

No unregister, delete, compact, move, export, mount, shutdown or launch is part
of Git migration. Future operations require separate owning-product scope and
explicit user authorization; a readiness message alone is insufficient. Ubuntu's
actual VHD filename remains unverified. Registered VHD files are live storage,
not disposable build caches.

## New workspace

Use `E:/MyNewProjects/QFLIProjects/qflistudio-git/` after final handoff. Read/edit
source and inspect metadata there; all validation and generated artifacts stay
on GitHub-hosted runners under committed `AGENTS.md`. Do not copy old caches,
private originals, linked `.git` files or runtime pointers into the new clone.
