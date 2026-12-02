# Execution plan

1. Confirm rules, models, approved PRD and Git state. Completed.
2. Parallel Pi research: policy/Trellis, UI/l10n, workflow/CI, branches/worktrees.
3. Review final artifacts; activate task with curated context manifests.
4. Append exact AGENTS policy, commit/push separately, track hosted CI.
5. Commit/push reviewed durable Trellis corrections/records separately.
6. Create Temp worktree/branch for native PR trigger and any confirmed UI changes.
   Assign disjoint Pi ownership; commit/push each completed change and open PR.
   Inspect jobs using gh; repair failures on the PR without weakening checks.
7. Independent Pi review of full diff/baseline boundaries. Merge green PR only.
8. Push archive tags for obsolete divergent tips; verify remote SHA, delete refs.
   Detach/move Temp worktrees into ARecyclerBin; report outside paths.
9. Record evidence/spec updates, archive task and journal session.
10. Follow final main SHA workflows to success; verify refs/PR/worktree state.

## Approved parallel README stream

Pi owns the four requested document drafts in the detached
E:/MyNewProjects/Temp/qflistudio-git-readme-20261202 worktree. Read the external
ste-zh skill and reference, inspect actual capabilities/consumers, then write
English, Simplified Chinese and Traditional Chinese in that order. Preserve
developer information in docs/development.md. Coordinator reviews facts/links and
copies each finished file to main for a separate commit/push. After validation,
move the detached worktree into ARecyclerBin. Final evidence includes all three
README paths and their independent commit SHAs.

## Local metadata commands

- git status --short --branch; git remote -v
- git fetch --prune; git branch -a; git worktree list --porcelain
- git merge-base --is-ancestor <ref> origin/main; git cherry origin/main <ref>
- gh pr list; gh pr checks <number>; gh run list --commit <SHA>
- gh run view <id> --json headSha,status,conclusion,jobs,url
- gh run view <id> --log-failed

Product validation is hosted only. Task records bind the validated implementation
run; the final pane report supplies the exact final record-commit run receipt,
which cannot be included in the commit that triggers that run.
