# Checklist reconciliation

Read-only reconciliation of two stale task checklists against verified repository and CI facts. Executor Pi w9S:p6, 2026-12-05. Repository `E:\MyNewProjects\QFLIProjects\qflistudio-git`, branch `main`, baseline `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.

No build, test, analyze, dependency install, Git mutation, or CI dispatch was performed. Commands below are the only evidence accepted; each tick requires a command output that proves the specific claim.

## Baseline facts

`git branch -a -vv`:

```
* main                d3bb8fd [origin/main] chore(trellis): record the hosted iOS recovery session
  remotes/origin/HEAD -> origin/main
  remotes/origin/main d3bb8fd chore(trellis): record the hosted iOS recovery session
```

`git remote -v` (only remote, both URLs GitHub):

```
origin  https://github.com/azurekiln2333/qflistudio-git.git (fetch)
origin  https://github.com/azurekiln2333/qflistudio-git.git (push)
```

`git status --porcelain=v1 -b` returned `## main...origin/main` with no file lines: clean, no ahead/behind. `git rev-parse HEAD` returned `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.

`git ls-remote --heads origin` returned one line, confirming `main` is the only remote branch:

```
d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03  refs/heads/main
```

`git worktree list`:

```
E:/MyNewProjects/QFLIProjects/qflistudio-git                             d3bb8fd [main]
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-ios-vm-service-20261202  8186bcf (detached HEAD)
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-pr-validation-20261202   8c86df1 (detached HEAD)
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-readme-20261202          cb63e39 (detached HEAD)
```

All three are detached and already at `E:\MyNewProjects\Temp\ARecyclerBin\`; each is an ancestor of `HEAD` (`git merge-base --is-ancestor` exit=0 for `8186bcf`, `8c86df1`, `cb63e39`). Their branch identity is gone, which is why no `wt/pi-*` branch remains.

`gh run view 47061514375 --json workflowName,headSha,conclusion,jobs` returned `workflowName=Native libraries`, `headSha=d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`, `conclusion=success`, and a job named `Publish release artifacts` with `conclusion=skipped`, `steps=[]`.

Branch ledger: `.trellis\tasks\11-26-github-cloud-migration\research\branches-disposition.md` is 24 lines and records `integration/git-ci` as "ancestor of `origin/main`", plus `wt/pi-{a,b,c,d}` and `xc/pi-{a,b,c,d}` dispositions and `origin/main` as canonical.

## `.trellis/tasks/11-19-git-ci-validation/implement.md`

### Ticked (6)

| Item | Justifying output |
| --- | --- |
| §1 write root `.gitignore` | `git log --oneline -1 -- .gitignore` → `c1d73d1 chore: ignore pubspec lock files`; `git show HEAD:.gitignore` prints the native/Flutter/OpenHarmony ignore rules. |
| §1 initial commit on `main` (Trellis scaffolding + task files) | `git log --reverse --oneline -1` → `77c3015 chore: bootstrap qfli_git with Trellis and mobile git plan`. |
| §1 add `origin` and push `main` | `git remote -v` shows only `origin` with the exact GitHub fetch/push URLs; `git ls-remote --heads origin` shows `refs/heads/main` at `d3bb8fd`. |
| §1 create `integration/git-ci` | `branches-disposition.md` records it as an `origin/main` ancestor; `git ls-remote --heads origin` returns only `main`, consistent with a merged-and-retired integration branch. |
| §1 create four Pi worktrees | `git worktree list` shows the three surviving detached worktrees already relocated under `ARecyclerBin`; `Test-Path` returned `False` for all four legacy `D:\MyNewProjects\_wt\qfli_git\pi-*` paths. |
| §6 merge `integration/git-ci` into `main` and push | The four recorded integration SHAs plus `dc7c2e7`, `fdd8a78`, `a1c6a69`, `b6e94f9`, `95cb99b` are all ancestors of `HEAD` (exit=0), and `main == origin/main == d3bb8fd` with no ahead/behind. |

That is 6 ticked lines in the file (the table row for the branch/worktree item covers one line only; `§1 write .gitignore` and `§6 merge` are separate lines).

### Left open (12), with reason now recorded inline

| Item | Why not ticked |
| --- | --- |
| §3 review the four branches' diffs and `PI_REPORT.md` | Only containment is provable; the review act leaves no verifiable repository record. |
| §3 merge in A → C → B → D order | All four SHAs are ancestors of `main`, but the linear history cannot prove the ordering. |
| §3 run `flutter analyze`, `flutter test`, python unittests locally | Prohibited locally by workspace policy; `native.yml` has `Dart analyze and tests` on runners instead. |
| §3 push `integration/git-ci` and dispatch CI | Branch no longer exists (`git ls-remote --heads origin` single line); validation now runs via `push`/`pull_request` on `main`. |
| §3 download artifacts, import, commit payloads and lock | Payloads and `native_libs.lock.json` are tracked in `HEAD`, but there is no cloud import receipt, and `Publish release artifacts` was `skipped` in run `47061514375`. |
| §5 Android device end-to-end | Run `47061514375` job `Example Android APK` builds a debug APK only; no device install or screenshot evidence. |
| §5 OpenHarmony device end-to-end | Run `47061514375` job `OpenHarmony (2 ABIs)` builds libraries only; no cloud HAP build, signed HAP or device run. |
| §5 record package sizes in `research/size-report.md` | `Get-ChildItem -Recurse` of the task directory lists no `size-report.md`. |
| §6 review all screenshots and reports, UI/UX | No screenshots exist under this task's `research/`; §5 device items remain open. |
| §6 tag `native-v0.1.0` and confirm release artifacts | Tag `ef6f3f5` exists but is recorded as a failure superseded by `native-v0.1.1`; `gh release list` returns only `native-v0.1.1`. |
| §6 update `.trellis/spec/` with native build and FFI conventions | `.trellis/spec/` contains only generic `backend/`, `frontend/` and `guides/` files; no native-build or FFI-plugin convention document exists. |
| §6 update the parent task map | `.trellis/tasks/11-19-mobile-git/` holds only `check.jsonl`, `implement.jsonl`, `prd.md`, `task.json`; this reconciliation did not modify the parent task. |

Note the internal inconsistency in `implement.md` §0: it instructs Pis not to commit prebuilt libraries, while §3 requires committing them. That rule is left as written because it describes the historical dispatch and is not a branch/worktree or CI baseline claim.

### Follow-ups not actioned (out of scope)

`task.json` still records `"branch": "integration/git-ci"`, which no longer exists. It was not edited because this deliverable is limited to `implement.md`, the 11-27 `prd.md` and this note.
## `.trellis/tasks/11-27-native-api3-immutable-hydration/prd.md`

Status remains `planning`; `task.json` was not touched. Only disproven baseline claims were changed:

1. "Existing evidence and exact platform gaps" intro: added the superseding current facts (`main` is the only local and remote branch at `d3bb8fd`, equal to `origin/main`; run `47061514375` `success` with `Publish release artifacts` `skipped`) and marked the cited `44872145265` / `44867887807` / `44863517943` results as predating that baseline.
2. Android row: "debug APK build latest fails, prior same SHA passes" was false against the current baseline; replaced with the `d3bb8fd` run `47061514375` example APK success, with the dated failure kept as history. The matching signing/runtime limit bullet was re-dated to 2026-11-27 so it no longer reads as "latest".
3. Release paragraph: "Only release listed in the baseline was `native-v0.1.1`" now states `gh release list` on 2026-12-05 still returns only `native-v0.1.1`, and that run `47061514375` published nothing because `Publish release artifacts` was `skipped`.

Unchanged on purpose: every deferral in "Requirements", "Acceptance criteria" and "Constraints and non-goals" (immutable publication, hydration, pin promotion, payload removal), the protected compatibility baseline, the artifact expiry table, and the six-platform gap framing. No worktree or branch claim existed in the PRD, so nothing there needed worktree correction.

## Result

`implement.md`: 6 items ticked, 12 left open. PRD: 4 baseline statements corrected (evidence intro, Android gap row, Android signing/runtime limit, release paragraph), 0 deferrals removed, status `planning`.

## Follow-up: three accepted issues (2026-12-05)

### Decision 1 — the `implement.md` import contradiction is now marked superseded, not deleted

The conflict was between §0 "不推送，不打标签，不提交预编译库（`*.so`、`*.xcframework`）" and §3 "CI 全绿后，下载产物，用 `import_artifacts.py` 导入，提交预编译库和 `native_libs.lock.json`". Both sections keep their original wording. §0 gained a dated blockquote and §3's item gained an inline "已被下文取代，保留为历史" marker that cites the `AGENTS.md` migration-only native baseline exception and `.trellis/spec/backend/cloud-execution.md` §3 "Current native baseline versus deferred publication". The item stays unchecked.

Grounds, quoted from the two cited authorities:

- `AGENTS.md`: "retain these seven already-tracked API 3 payloads byte-for-byte from baseline `697291a27818612ae9dc53d83d4f99fa5887908e` … This is not permission to add, rebuild, download, replace or re-import native binaries."
- `.trellis/spec/backend/cloud-execution.md` §3: "Its ten `files` records … cover the seven baseline payloads explicitly listed in AGENTS.md plus three XCFramework plists. Preserve those bytes, the pinned CA and app/core pins; this narrowly scoped exception permits no new binary imports or local hydration."

Verified the payload set is still the tracked one (`git ls-files | Select-String 'native_libs.lock.json|\.so$|xcframework'`) — `native_libs.lock.json` plus seven binaries/plists paths, identical to the exception's list. No binary was added, replaced or re-imported by this change; the edit touches Markdown only.

### Decision 2 — `task.json` branch set to `main` because `integration/git-ci` no longer exists as a ref

`git rev-parse --verify integration/git-ci`:

```
fatal: Needed a single revision
(exit=128)
```

`git for-each-ref --format='%(refname) %(objectname:short)' refs/heads/`:

```
refs/heads/main 05d306d
```

`git for-each-ref` filtered for `integration|git-ci` returned no rows. `refs/remotes/` holds only `refs/remotes/origin/HEAD d3bb8fd` and `refs/remotes/origin/main d3bb8fd`. No local or remote ref matches the task's recorded branch, so per the stated rule the field was set to `"branch": "main"`. The change is the branch field only; `status` remains `in_progress`, `base_branch` remains `main`, and no branch or commit history was touched. The task's own §6 record already states `integration/git-ci` was merged into `main` and pushed, so `main` is the branch that actually carries this work.
