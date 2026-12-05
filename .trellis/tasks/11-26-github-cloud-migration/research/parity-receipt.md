# Local / GitHub parity receipt

Read-only metadata verification of `E:\MyNewProjects\QFLIProjects\qflistudio-git` against
`azurekiln2333/qflistudio-git`.

- Date: 2026-12-03
- Verifier: executor Pi w9S:p5 (deepseek-v4.1-flash, max thinking)
- Task: `.trellis/tasks/11-26-github-cloud-migration/`
- Method: read-only `git` plumbing queries and GitHub REST reads via `gh`. No builds, no tests,
  no dependency install, no branch or worktree mutation.

## 1. Local metadata (verbatim command output)

### `git status --porcelain`

```
```
(no output; exit 0 — working tree and index clean)

### `git rev-parse HEAD`

```
d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03
```

### `git rev-parse origin/main`

```
d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03
```

### `git rev-parse HEAD^{tree}`

```
497565e7561749a544f0df6959060ab7b29686aa
```

### `git remote -v`

```
origin	https://github.com/azurekiln2333/qflistudio-git.git (fetch)
origin	https://github.com/azurekiln2333/qflistudio-git.git (push)
```

### `git config --get remote.origin.url`

```
https://github.com/azurekiln2333/qflistudio-git.git
```

### `git config --get remote.origin.pushurl`

```
```
(empty; exit 1 — no separate push URL configured, so `remote.origin.url` serves both fetch and push.
`git remote -v` confirms the fetch and push URLs are identical.)

### `git branch -a --format="%(refname:short) %(objectname:short)"`

```
main d3bb8fd
origin d3bb8fd
origin/main d3bb8fd
```

### `git worktree list`

```
E:/MyNewProjects/QFLIProjects/qflistudio-git                               d3bb8fd [main]
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-ios-vm-service-20261202  8186bcf (detached HEAD)
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-pr-validation-20261202   8c86df1 (detached HEAD)
E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-readme-20261202          cb63e39 (detached HEAD)
```

## 2. GitHub side (independent reads)

### `gh api repos/azurekiln2333/qflistudio-git/git/ref/heads/main -q .object.sha`

```
d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03
```

### `gh api repos/azurekiln2333/qflistudio-git/git/commits/main -q .tree.sha`

```
{"message":"Not Found","documentation_url":"https://docs.github.com/rest/git/commits#get-a-commit-object","status":404}
gh: Not Found (HTTP 404)
```

The literal `main` ref name is not accepted by the git-commits endpoint; it requires a commit SHA.
The tree SHA was therefore read two independent ways:

### `gh api repos/azurekiln2333/qflistudio-git/git/commits/d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 -q .tree.sha`

```
497565e7561749a544f0df6959060ab7b29686aa
```

### `gh api repos/azurekiln2333/qflistudio-git/commits/main --jq '.sha, .commit.tree.sha'`

```
d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03
497565e7561749a544f0df6959060ab7b29686aa
```

## 3. Parity table

| Item | Local | GitHub | Equal |
| --- | --- | --- | --- |
| `main` commit SHA | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | yes |
| `origin/main` ref SHA | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | yes |
| Root tree SHA | `497565e7561749a544f0df6959060ab7b29686aa` | `497565e7561749a544f0df6959060ab7b29686aa` | yes |
| Working tree state | clean (`git status --porcelain` empty) | n/a | n/a |

## 4. Verdict

**EQUAL.** Local `main` and `origin/main` both resolve to
`d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`, the GitHub `refs/heads/main` object SHA is the same
commit, and the root tree `497565e7561749a544f0df6959060ab7b29686aa` matches on both sides.
The working tree is clean, so there are no uncommitted additions, modifications or deletions to
account for.

## 5. Remotes

| Key | Value |
| --- | --- |
| `remote.origin.url` (fetch) | `https://github.com/azurekiln2333/qflistudio-git.git` |
| `remote.origin.url` (push) | `https://github.com/azurekiln2333/qflistudio-git.git` |
| `remote.origin.pushurl` | not set (exit 1; push falls back to `remote.origin.url`) |

Single remote, GitHub-only. No legacy or mirror remotes are configured, and the fetch and push URLs
are the same repository.

## 6. Branch inventory

| Ref | Object | Nature |
| --- | --- | --- |
| `main` | `d3bb8fd` | only local branch; checked out |
| `origin/main` | `d3bb8fd` | remote-tracking ref for `refs/heads/main` on GitHub |
| `origin` | `d3bb8fd` | symbolic remote HEAD pointer reported by `git branch -a`; resolves to the same commit |

One real branch remains. Every entry resolves to the same commit
`d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.

## 7. Worktree inventory

| Path | Commit | Branch state |
| --- | --- | --- |
| `E:/MyNewProjects/QFLIProjects/qflistudio-git` | `d3bb8fd` | `[main]` — primary worktree |
| `E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-ios-vm-service-20261202` | `8186bcf` | detached HEAD — retired, already in the recycle bin |
| `E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-pr-validation-20261202` | `8c86df1` | detached HEAD — retired, already in the recycle bin |
| `E:/MyNewProjects/Temp/ARecyclerBin/qflistudio-git-readme-20261202` | `cb63e39` | detached HEAD — retired, already in the recycle bin |

The primary worktree carries the only live branch. The three additional worktrees are detached,
carry no branch refs, and already sit under `E:\MyNewProjects\Temp\ARecyclerBin\`, so they hold no
branch inventory and cannot diverge from `main`.

## 8. Supporting CI evidence

`gh run view 47061514375 --repo azurekiln2333/qflistudio-git`:

```json
{"conclusion":"success","createdAt":"2026-12-03T07:52:16Z","databaseId":47061514375,"event":"workflow_dispatch","headSha":"d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03","name":"Native libraries","status":"completed","url":"https://github.com/azurekiln2333/qflistudio-git/actions/runs/47061514375","workflowName":"Native libraries"}
```

The run head SHA equals the verified `main` SHA, so the validation applies to exactly the commit
that is in parity.

## Target ACK (w6N:p1)

**Dispatch failed: target pane does not exist. No ACK received.**

### Command

```
herdr agent prompt w6N:p1 "<handoff receipt>"
```

### Verbatim response

```
{"error":{"code":"agent_not_found","message":"agent target w6N:p1 not found"},"id":"cli:agent:prompt"}
```

exit code 1.

### Confirmation that the pane is absent (not merely unregistered as an agent)

```
herdr pane get w6N:p1
{"error":{"code":"pane_not_found","message":"pane w6N:p1 not found"},"id":"cli:pane:get"}
```

exit code 1.

### Live workspace inventory at dispatch time

`herdr workspace list` returned exactly these workspace IDs and labels — no `w6N`:

```
w9M new-api            w9N qflistudio-core     w9P QFLIProjects
w9Q qflistudio-cpp     w9R qflistudio-dart      w9S qflistudio-git
w9T qflistudio-go      w9V qflistudio-java      w9W qflistudio-json
w9X qflistudio-lua     w9Y qflistudio-next      w9Z qflistudio-note
w90 qflistudio-python  wA1 qflistudio-release   wA2 qflistudio-rust
wA3 qflistudio-sql     wA4 qflistudio-web
```

`herdr pane list` likewise contains no pane whose ID starts with `w6N`. The server exposes 17
workspaces, all in the `w9M`–`wA4` range; no `w6N` workspace is registered on this Herdr server.

### Nearest coordinator panes observed (not contacted)

| Pane | Agent | Role |
| --- | --- | --- |
| `w9S:p1` | codex | local qflistudio-git coordinator (`Coordinate four Pi agents`) |

No substitute dispatch was made. The assignment named `w6N:p1` specifically, so delivery to a
different pane would be an unrequested routing change. The receipt content above is complete and
ready to be re-sent once a valid coordinator target is supplied.

### Status

ACK: **not received** — dispatch error, target workspace absent. The parity verdict in section 4 is
unaffected: it rests on local `git` plumbing and GitHub REST reads, not on this handoff.

## Consequences

### Precondition recorded before this section was written

Local `main` has moved since sections 1–4 were captured. `git rev-parse HEAD` now returns
`05d306de7bcc7b2fe2b3cd4a2a30e34086d5af80`, tree `018f2544aaa008a052ae3e89867e23ea40f654c9`,
while `git rev-parse origin/main` is still `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.
`git rev-list --left-right --count origin/main...HEAD` returns `0	1` — local is one commit ahead,
nothing behind. The commit is `05d306d docs(ci): record Native libraries run 47061514375`.

Sections 1–4 remain a true record of local `d3bb8fd` = `origin/main` = GitHub `refs/heads/main` at
the moment they were taken. They are **not** a statement about the current local `HEAD`. Working
tree at this observation: 8 porcelain entries (4 modified, 4 untracked), all peer Trellis work.

The equality verdict therefore splits: `origin/main` and GitHub are still EQUAL at `d3bb8fd`;
local `HEAD` is now AHEAD of both at `05d306d`. Any gate that requires "source HEAD = GitHub main =
target HEAD" is open on the local side until `05d306d` is either pushed or reset by its owner.

### (a) The `93ec9e5` ACK cannot be re-issued for `d3bb8fd`

The only recorded ACK is the transcribed `handover_ack` in `_orchestra/status/qflistudio-git.done.json`
and `qflistudio-git.migrated.json`, preserved in `research/receipt-state.md`. It activates ownership at
exactly

```
commit 93ec9e5be0b65be25b9f54bc3c713a6b614275c6
tree   5b8e946904052c69c230c0ba98b5aa8ee0181efd
```

and states that no independent repository verification or edits were performed. Three facts block
re-issue:

1. **The target is gone.** `w6N:p1` is not registered on this Herdr server (section above), so no
   recipient exists to accept anything at any SHA.
2. **The ACK is SHA-pinned.** It names `93ec9e5` and tree `5b8e9469…` explicitly. Re-pointing it at
   `d3bb8fd`/`497565e7…` by editing the receipt text would forge an acknowledgement the recipient
   never gave — the same reason `research/receipt-state.md` refuses to edit `migrated.json` and
   `done.json`.
3. **The delta is not covered.** `93ec9e5` is an ancestor 39 commits and 42 changed paths behind
   `d3bb8fd` (`research/post-checkpoint-delta.md`), and local `HEAD` is one further commit and a
   different tree beyond that. An ACK at `93ec9e5` says nothing about either.

The handoff gate in `.trellis/spec/backend/cloud-execution.md` stays **OPEN**. Its text (line 112)
requires that the recipient "must acknowledge exact SHA/tree before ownership transfers", and the
source-and-target HEAD equality clause on lines 110–111 is not satisfied at `05d306d` either. The
gate needs a live recipient plus a fresh exact-SHA/tree acknowledgement. It cannot be closed by
documentation work.

### (b) Current owner candidate for qflistudio-git

Read-only survey of `herdr workspace list` (17 workspaces, `w9M`–`wA4`) and `herdr pane list`, by
label and pane title:

| Pane | Workspace label | Agent | Title | Assessment |
| --- | --- | --- | --- | --- |
| `w9S:p1` | qflistudio-git | codex | `Coordinate four Pi agents \| qflistudio-git` | **Plausible owner.** Only pane whose workspace label is exactly the repository and whose title is a coordinator role in that repository. |
| `w9S:p2`,`w9S:p3`,`w9S:p5`,`w9S:p6`,`w9S:p7` | qflistudio-git | pi | `π - qflistudio-git` | Worker panes in the same workspace; `p5` is this verifier. Not coordinators. |
| `w9P:p1` | QFLIProjects | codex | `重派herdr任务并配置工作区代理与watchdog` | Cross-repository dispatcher/watchdog. Can route, but does not own qflistudio-git. |
| `w9P:p8` | QFLIProjects | codex | `盯着同工作区的codex和所有主agent如果有异常退出就给他们发continue 不要犹豫` | Watchdog for the QFLIProjects workspace only. Not a repository owner. |
| `wA1:p1` | qflistudio-release | codex | `Resume Pi agent coordination` | Signing/release repository. Wrong repository. |
| `w9R:p1`, `w9V:p1`, others | per-repository | codex | `Coordinate four Pi agents` | Coordinators of *other* repositories. |

**Candidate: `w9S:p1`** — codex, workspace `w9S` labelled `qflistudio-git`, title
`Coordinate four Pi agents | qflistudio-git`, `agent_status: working`. It is the same workspace that
hosts this verifier (`w9S:p5`) and the only pane satisfying both conditions (repository label +
coordinator title).

This names the pane that plausibly owns the repository today; it does **not** restore `w6N:p1`.
`w9S:p1` has never acknowledged `d3bb8fd` or `05d306d`. Dispatching to it is a routing decision for
the coordinator, so nothing was sent.

### (c) Command for the coordinator once a recipient exists

Run from any pane, substituting a live target for `<PANE>`. The receipt body is the parity result at
the GitHub-published SHA and must be regenerated against the SHA actually being handed over — do not
reuse these numbers for `05d306d`.

```
herdr agent prompt <PANE> "HANDOFF RECEIPT from w9S:p5. Parity verified read-only in E:/MyNewProjects/QFLIProjects/qflistudio-git. HEAD = origin/main = d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03. GitHub refs/heads/main object.sha = d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03. Root tree = 497565e7561749a544f0df6959060ab7b29686aa on both sides. Verdict EQUAL. origin/main worked tree clean. Remotes GitHub-only: fetch = push = https://github.com/azurekiln2333/qflistudio-git.git, remote.origin.pushurl unset. Branch inventory: main only. Run 47061514375 (Native libraries, workflow_dispatch) conclusion=success on headSha d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03. Receipt: .trellis/tasks/11-26-github-cloud-migration/research/parity-receipt.md. CAVEAT: local HEAD is now 05d306de7bcc7b2fe2b3cd4a2a30e34086d5af80, tree 018f2544aaa008a052ae3e89867e23ea40f654c9, one commit ahead of origin/main and unpublished; if the handover target is local HEAD, this tree hash must be re-verified first. REPLY REQUIRED: explicit ACK naming the exact commit SHA and tree you accept ownership of."
```

If the intended recipient is the candidate named in (b), the concrete invocation is:

```
herdr agent prompt w9S:p1 "<the receipt text above>"
```

Pre-flight check that the target exists before sending, since this is precisely the failure that
sank the `w6N:p1` dispatch:

```
herdr pane get <PANE>
```

A `pane_not_found` error means the target is again absent and the gate stays open.

