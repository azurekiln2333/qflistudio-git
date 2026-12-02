# Branch, worktree and PR audit

**Snapshot:** 2026-12-02 03:20 +08:00 (local metadata and live GitHub refs queried during this audit). **Mode:** read-only Git/GitHub metadata inspection; no fetch, branch/tag/worktree mutation, file move/delete, or build/test was performed. This report is the only path owned by this researcher. The old `D:/` source clone is outside this audit and was not accessed or changed.

## Conclusion

- The only local branch is `main` at `93ec9e5be0b65be25b9f54bc3c713a6b614275c6`, equal to live `origin/main`. No local divergent branch needs archiving.
- Live GitHub has three non-main branches. All three tips are ancestors of `main`, and `git cherry origin/main <branch>` reports no unmatched patch commits. They are merged refs: after the coordinator's review, delete these remote branch refs; **do not create archive tags** for them.
- Exact archive mapping for this snapshot: **none**. No `archive/*` tag exists locally or remotely, and no obsolete divergent ref was found. Keep the three existing version tags; their peeled commits are ancestors of main.
- There is one registered worktree, the primary checkout at `E:/MyNewProjects/QFLIProjects/qflistudio-git`, on `main`. It is outside `E:/MyNewProjects/Temp`, is not a disposable linked worktree, and should stay in place. There is no other worktree to detach or recycle.
- GitHub reports no open PRs. The repository is public; do not publish an archive tag for any ancestry that has not passed a privacy review.

## Refs and ancestry

Live remote heads were checked independently with both `git ls-remote --symref origin HEAD` / `git ls-remote --heads origin` and the GitHub branches API. The live heads match the corresponding local remote-tracking refs. `git rev-list --left-right --count origin/main...<ref>` reports commits behind/ahead; all tips are strictly behind `main`, with zero commits ahead. Exit code 0 from `git merge-base --is-ancestor <ref> origin/main` confirms inclusion.

| Ref | Tip SHA | `main...ref` behind/ahead | Relation / `git cherry` | Disposition after coordinator review |
|---|---|---:|---|---|
| `refs/heads/main` / `refs/remotes/origin/main` | `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `0/0` | Same commit; canonical default branch | Keep |
| `refs/remotes/origin/integration/clone-progress-native-20261121` | `194a6c9dd70873a472e441b67875766541572372` | `10/0` | Ancestor; no unmatched commits | Delete merged remote branch; no archive tag |
| `refs/remotes/origin/integration/git-ci` | `36faeb7260359971ad0b4dd180f747afe593e466` | `18/0` | Ancestor; no unmatched commits | Delete merged remote branch; no archive tag |
| `refs/remotes/origin/release/studio-git-ui-20261120` | `697291a27818612ae9dc53d83d4f99fa5887908e` | `8/0` | Ancestor; no unmatched commits | Delete merged remote branch; no archive tag |

For each non-main ref the direct checks returned `tip_is_ancestor_exit=0`, `main_is_ancestor_exit=1`, and `git cherry: no unmatched patch commits`. This distinguishes ancestry inclusion from the old state in which branch names may be historical: at this snapshot no remote tip is ahead or divergent. The live GitHub branch API reports all three as unprotected.

### Existing version tags

These are release/version tags, not branches or archive refs; keep them. The peeled commit for each is included in `origin/main` (`git merge-base --is-ancestor` exit 0; `git cherry` has no unmatched commits):

| Tag | Tag object | Peeled commit |
|---|---|---|
| `native-v0.1.0` | `ef6f3f52debf7c0e907f7b0217eb17379a777f8e` | `d2f532d5cb9f78840928da54ecae9655b5917a29` |
| `native-v0.1.1` | `f7822dff529b085774144004af90af28a77dce87` | `85406ecf4e299c4ca0606b3b70540ca386dad6f0` |
| `v0.1.0` | `85414d4d6465ff3e7769f56d62bd08d12d13e02f` | `95cb99b538422de18e9a6dca906791f67294452e` |

## Worktree, PR and local-state inventory

`git worktree list --porcelain` returned one registration only:

```text
worktree E:/MyNewProjects/QFLIProjects/qflistudio-git
HEAD 93ec9e5be0b65be25b9f54bc3c713a6b614275c6
branch refs/heads/main
```

This is the active primary worktree and is outside the designated Temp root. Leave it where it is; do not detach or move it. `gh pr list --repo azurekiln2333/qflistudio-git --state open` and the GitHub open-pulls API both returned `[]`.

The current checkout has only the expected untracked task/workspace material: `.trellis/tasks/12-02-product-rollout/{check.jsonl,design.md,implement.jsonl,implement.md,prd.md,task.json}` and `.trellis/workspace/lichengyu/{index.md,journal-1.md}`. Preserve it; do not stage it as part of this branch audit. Remote fetch and push URLs both resolve to `https://github.com/azurekiln2333/qflistudio-git.git`. GitHub API says `private: false`, `visibility: public`, default branch `main`.

## Archive/privacy gate and handoff

The approved rollout requires a remote `archive/<branch>` tag **only for an obsolete, divergent tip**, pushed before its branch ref is deleted; merged refs are deleted without archival tags (sibling approved PRD §1.5, especially steps 3–4 at `E:/MyNewProjects/QFLIProjects/qflistudio-next/.trellis/tasks/12-02-product-rollout/prd.md:74-77`). No such divergent tip exists in this repository snapshot, so the exact archive tag/ref mapping is empty. Do not tag a merged ancestor merely to preserve it: it is already reachable from public main.

Privacy caveat from the earlier migration audit: `.trellis/tasks/11-26-github-cloud-migration/research/unified-branches.md:53,60-61` identifies old `dv/pi-a` history as containing a sensitive device report and expressly rejects merging that ancestry into public main; the same report says the `xc/*` history lacked a fresh full-history privacy certification. The cloud-execution spec makes the boundary explicit: never merge `dv/pi-a` or publish sensitive ancestry/device data, and publish only reviewed sanitized findings on clean main ancestry (`.trellis/spec/backend/cloud-execution.md:83-87`). These are historical refs in the preserved prior migration audit, not refs found in this repository's current local/live branch inventories. **Do not recommend or create a public archive tag for those old tips or any nonpublic ancestry without a separate full-history privacy review.**

Coordinator-only next disposition: once the rollout owner is ready to mutate refs, recheck live heads and PRs immediately before deleting the three merged remote branches above. No local non-main branch deletion, archive tag creation, PR closure, or worktree move is indicated by this snapshot. Re-run the audit after any source changes; refs and PR state are time-sensitive. No run/CI conclusion is claimed here.

## Coordinator disposition, 2026-12-02

After a fresh ancestry check and empty open-PR snapshot, the coordinator deleted
all three merged remote refs listed above. No archive tags were needed. Their
commits remain reachable from main. The preserved old source clone was untouched.

The rollout then created PR #1 from `ci/product-rollout-pr-validation`, commit
`d730a544cd63d9ce26bed820620a8cfe4755c748`, for the native pull_request trigger.
Its linked worktree is `E:/MyNewProjects/Temp/qflistudio-git-pr-validation-20261202`.
README drafts use a detached worktree at
`E:/MyNewProjects/Temp/qflistudio-git-readme-20261202`. Both will move into
`E:/MyNewProjects/Temp/ARecyclerBin/` after validation and integration into main.
The CI audit's text-only temporary directory will move there too. No files are
deleted; final closure is recorded in the completion receipt.
