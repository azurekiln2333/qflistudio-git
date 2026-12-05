# Independent final-tip verification - bc6599e

## Verdict

**PASS for local/GitHub commit and tree equality. CI at this exact tip is
PENDING, not completed-success.**

- Local `HEAD`, local `main`, cached `origin/main`, live Git remote `main` and
  GitHub REST `refs/heads/main` all identify
  `bc6599ef7e60c354e22438a326dc532e10090703`.
- Local and GitHub commit tree both identify
  `b86d2568e9a43647b77c1e37b08e1b27d94d558a`.
- The only configured remote is the canonical GitHub `origin`, for both fetch
  and push. There is one local branch and one live remote branch: `main`.
  `origin/HEAD` is a symbolic reference, not another branch.
- Four worktrees are registered: the active main worktree plus three detached
  worktrees under `E:/MyNewProjects/Temp/ARecyclerBin/`. None was modified.
- Initial Git inventory observed at `2026-12-05T20:20:58Z`. The final run-list
  observation began at `2026-12-05T20:22:19Z`: run `47564438047` at the exact
  requested tip was `in_progress`, with an empty conclusion. No completed run
  for `bc6599e` was returned by the exact-SHA query.
- The latest five runs contain **3 SUCCESS, 1 CANCELLED-BY-CONCURRENCY,
  0 FAILURE, and 1 PENDING**. Pending is recorded separately because it cannot
  truthfully be assigned any of the three completed-outcome labels.

This is a metadata snapshot, not a claim that an ancestor's successful run
validates the current tip. It does not establish release publication, signed
installers or six-platform application delivery.

## Run classification (latest observation)

| Run ID | Exact head SHA | Event | Status / conclusion | Classification |
| --- | --- | --- | --- | --- |
| `47564438047` | `bc6599ef7e60c354e22438a326dc532e10090703` | push | in_progress / empty | **PENDING**; no completed tip result yet |
| `47563902158` | `1e18703de208b1531ffa28055bc0c37659f66451` | push | completed / cancelled | **CANCELLED-BY-CONCURRENCY**, confirmed by GitHub check annotation |
| `47562712243` | `c9a1123978a9289071df9d5b8d0ba49ee28ce7e0` | push | completed / success | **SUCCESS** at this SHA only |
| `47559209427` | `33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | push | completed / success | **SUCCESS** at this SHA only |
| `47061514375` | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | workflow_dispatch | completed / success | **SUCCESS** at this SHA only |

The cancelled run was created `2026-12-05T20:11:16Z` and updated
`2026-12-05T20:16:40Z`. Its replacement was created
`2026-12-05T20:16:35Z`. GitHub's Android-job annotation explicitly says:
`Canceling since a higher priority waiting request for native-refs/heads/main exists`.
This is direct cancellation-cause evidence, not an inference from a later run
alone. The workflow has `group: native-${{ github.ref }}` and
`cancel-in-progress: true` at the requested commit.

## Exact command outputs: local identity and inventories

Commands ran in `E:/MyNewProjects/QFLIProjects/qflistudio-git` with bounded
30-second tool calls. The initial UTC observation output was:

```text
2026-12-05T20:20:58Z
```

`git --no-optional-locks status --porcelain=v1 --untracked-files=all`
returned no output before this report was created:

```text
```

`git symbolic-ref --short HEAD`

```text
main
```

`git rev-parse HEAD "HEAD^{tree}"`

```text
bc6599ef7e60c354e22438a326dc532e10090703
b86d2568e9a43647b77c1e37b08e1b27d94d558a
```

`git rev-parse bc6599ef7e60c354e22438a326dc532e10090703 "bc6599ef7e60c354e22438a326dc532e10090703^{tree}"`

```text
bc6599ef7e60c354e22438a326dc532e10090703
b86d2568e9a43647b77c1e37b08e1b27d94d558a
```

`git remote -v`

```text
origin	https://github.com/azurekiln2333/qflistudio-git.git (fetch)
origin	https://github.com/azurekiln2333/qflistudio-git.git (push)
```

`git remote get-url --all origin`

```text
https://github.com/azurekiln2333/qflistudio-git.git
```

`git remote get-url --push --all origin`

```text
https://github.com/azurekiln2333/qflistudio-git.git
```

`git for-each-ref --format="%(refname) %(objectname) %(symref)" refs/heads refs/remotes`

```text
refs/heads/main bc6599ef7e60c354e22438a326dc532e10090703 
refs/remotes/origin/HEAD bc6599ef7e60c354e22438a326dc532e10090703 refs/remotes/origin/main
refs/remotes/origin/main bc6599ef7e60c354e22438a326dc532e10090703 
```

`git worktree list --porcelain`

```text
worktree E:/MyNewProjects/QFLIProjects/qflistudio-git
HEAD bc6599ef7e60c354e22438a326dc532e10090703
branch refs/heads/main

worktree E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-ios-vm-service-20261202
HEAD 8186bcf80f49e1bca7ea5628487756562ced1029
detached

worktree E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-pr-validation-20261202
HEAD 8c86df12b75f1e1a7b60307b1859e1466a353fb0
detached

worktree E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-readme-20261202
HEAD cb63e39fcce2c6f932813425497f0117d8c62ba2
detached

```

`git ls-remote --heads origin`

```text
bc6599ef7e60c354e22438a326dc532e10090703	refs/heads/main
```

## Exact command outputs: GitHub identity

`gh api repos/azurekiln2333/qflistudio-git/git/ref/heads/main -q .object.sha`

```text
bc6599ef7e60c354e22438a326dc532e10090703
```

`gh api repos/azurekiln2333/qflistudio-git/git/commits/bc6599ef7e60c354e22438a326dc532e10090703 -q .tree.sha`

```text
b86d2568e9a43647b77c1e37b08e1b27d94d558a
```

## Exact command outputs: last five runs and exact-tip query

Initial `gh run list --branch main --limit 5 --json databaseId,headSha,status,conclusion,event`:

```json
[{"conclusion":"","databaseId":47564438047,"event":"push","headSha":"bc6599ef7e60c354e22438a326dc532e10090703","status":"queued"},{"conclusion":"cancelled","databaseId":47563902158,"event":"push","headSha":"1e18703de208b1531ffa28055bc0c37659f66451","status":"completed"},{"conclusion":"success","databaseId":47562712243,"event":"push","headSha":"c9a1123978a9289071df9d5b8d0ba49ee28ce7e0","status":"completed"},{"conclusion":"success","databaseId":47559209427,"event":"push","headSha":"33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb","status":"completed"},{"conclusion":"success","databaseId":47061514375,"event":"workflow_dispatch","headSha":"d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03","status":"completed"}]
```

Final UTC observation output:

```text
2026-12-05T20:22:19Z
```

Final `gh run list --branch main --limit 5 --json databaseId,headSha,status,conclusion,event`:

```json
[{"conclusion":"","databaseId":47564438047,"event":"push","headSha":"bc6599ef7e60c354e22438a326dc532e10090703","status":"in_progress"},{"conclusion":"cancelled","databaseId":47563902158,"event":"push","headSha":"1e18703de208b1531ffa28055bc0c37659f66451","status":"completed"},{"conclusion":"success","databaseId":47562712243,"event":"push","headSha":"c9a1123978a9289071df9d5b8d0ba49ee28ce7e0","status":"completed"},{"conclusion":"success","databaseId":47559209427,"event":"push","headSha":"33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb","status":"completed"},{"conclusion":"success","databaseId":47061514375,"event":"workflow_dispatch","headSha":"d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03","status":"completed"}]
```

`gh run list --branch main --commit bc6599ef7e60c354e22438a326dc532e10090703 --limit 5 --json databaseId,headSha,status,conclusion,event`

```json
[{"conclusion":"","databaseId":47564438047,"event":"push","headSha":"bc6599ef7e60c354e22438a326dc532e10090703","status":"in_progress"}]
```

The final pre-write status check again returned no output; the repeated
`git rev-parse HEAD "HEAD^{tree}"` again returned the same commit/tree pair.
Only the new uncommitted report changes the working-tree status after writing.

## Exact command outputs: concurrency cancellation proof

`gh api repos/azurekiln2333/qflistudio-git/actions/runs/47563902158 --jq '{id,name,head_sha,status,conclusion,event,created_at,updated_at,run_started_at,path,check_suite_id}'`

```json
{"check_suite_id":128613549578,"conclusion":"cancelled","created_at":"2026-12-05T20:11:16Z","event":"push","head_sha":"1e18703de208b1531ffa28055bc0c37659f66451","id":47563902158,"name":"Native libraries","path":".github/workflows/native.yml","run_started_at":"2026-12-05T20:11:16Z","status":"completed","updated_at":"2026-12-05T20:16:40Z"}
```

`gh api repos/azurekiln2333/qflistudio-git/actions/runs/47564438047 --jq '{id,name,head_sha,status,conclusion,event,created_at,updated_at,run_started_at,path,check_suite_id}'`

```json
{"check_suite_id":128614925227,"conclusion":null,"created_at":"2026-12-05T20:16:35Z","event":"push","head_sha":"bc6599ef7e60c354e22438a326dc532e10090703","id":47564438047,"name":"Native libraries","path":".github/workflows/native.yml","run_started_at":"2026-12-05T20:16:35Z","status":"queued","updated_at":"2026-12-05T20:16:39Z"}
```

The preceding REST read occurred before the final list showed `in_progress`.
Both observed states are preserved, not conflated into one simultaneous result.

`gh api repos/azurekiln2333/qflistudio-git/check-runs/145811838434 --jq '{id,name,status,conclusion,output}'`

```json
{"conclusion":"cancelled","id":145811838434,"name":"Android (3 ABIs)","output":{"annotations_count":2,"annotations_url":"https://api.github.com/repos/azurekiln2333/qflistudio-git/check-runs/145811838434/annotations","summary":null,"text":null,"title":null},"status":"completed"}
```

`gh api repos/azurekiln2333/qflistudio-git/check-runs/145811838434/annotations --jq '.[] | {path,start_line,annotation_level,title,message}'`

```json
{"annotation_level":"failure","message":"Canceling since a higher priority waiting request for native-refs/heads/main exists","path":".github","start_line":1,"title":""}
{"annotation_level":"failure","message":"The operation was canceled.","path":".github","start_line":1995,"title":""}
```

The annotation's `failure` severity does not change the run conclusion from
`cancelled` to `failure`. Its message establishes the concurrency cause.

`git show bc6599ef7e60c354e22438a326dc532e10090703:.github/workflows/native.yml | Select-String -Pattern '^concurrency:','^  group:','^  cancel-in-progress:' | ForEach-Object { $_.Line }`

```text
concurrency:
  group: native-${{ github.ref }}
  cancel-in-progress: true
```

## Mutation and execution boundary

Only this requested durable report was created. No Git refs, worktrees,
configuration, workflows or existing files were changed; no fetch, checkout,
commit, push, CI dispatch/rerun/cancellation, local validation, dependency
operation, artifact download or subagent creation occurred. No temporary files
were created. This report is left uncommitted for the owning coordinator.
