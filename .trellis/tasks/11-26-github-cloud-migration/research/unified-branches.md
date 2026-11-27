# Unified branch disposition ledger

Research-only refresh: 2026-11-27 08:40 +08:00. Read-only Git refs, worktree metadata, porcelain, existing reports, Trellis files, and GitHub branch API only. No fetch, build, test, analyzer, install, artifact download, merge, commit, push, cleanup, or file move was performed. This is the only file written for this assignment.

## Current source/Trellis state

- Repository has **16 local branches and 16 registered worktrees**; all registered paths exist. No tracked modifications, merge/rebase/cherry-pick operation, lock, or stash was reported in the prior complete worktree audit.
- Root `main` is `95cb99b538422de18e9a6dca906791f67294452e`, with upstream `origin/main`; it is 11 commits behind and 0 ahead of the locally known remote main `697291a27818612ae9dc53d83d4f99fa5887908e`.
- Root initially had **12 nonignored untracked Trellis task files**; the post-write status now lists **16** under `.trellis/tasks/11-26-github-cloud-migration/`: six planning/metadata files and ten research reports (the original six plus `unified-branches.md`, `unified-cloud.md`, `unified-push-gate.md`, `unified-target-cleanup.md`). No tracked modifications appeared in either root status. Coordinator must review portable/privacy-safe content after concurrent writers finish; no staging was done here.
- Task status remains **planning**. `prd.md`, `design.md`, `implement.md`, and both context manifests exist. Do not activate or execute migration from this report.
- Prior audit: `wt/pi-c` had two untracked files, a 182-byte analyzer/test CA placeholder explicitly marked not for commit and an old `pubspec.lock`; neither is missing production source. Other linked-worktree status was clean then. **Linked-worktree porcelain, ignored files, operation state and stash state were not re-read today** after the instruction to stop exploration; their current cleanliness is unverified. Today's worktree registration/HEAD metadata is unchanged. Ignored generated/dependency trees are not recommended for publication.
- Only remote is `origin` (`https://github.com/azurekiln2333/qflistudio-git.git`) for fetch and push.

## Local branch ledger (full tip SHA)

Disposition is relative to `origin/main` at `697291a27818612ae9dc53d83d4f99fa5887908e`.

| Local branch | Tip SHA | Disposition |
|---|---|---|
| `dv/pi-a` | `26f719f05387ed3e4dcf43d73d603f90fe1b2e8d` | **Do not publish original tip as-is.** It contains the unique cancelled-device report, but the report includes a device identifier and points to raw device evidence. Preserve only a sanitized historical finding; keep raw/private material out of GitHub main. No code change. |
| `fx/pi-a` | `4ebbefcbaa79be14e7403f9d7ee7e1a359bcbde3` | Already ancestor of remote main; no replay. |
| `fx/pi-b` | `9dfd09eacc569dc8278e927b0597266e31fdbf3d` | Already ancestor of remote main; no replay. |
| `fx/pi-c` | `29195f87111e9be25468d7e57ebb74f148cfe19b` | Already ancestor of remote main; no replay. |
| `fx/pi-d` | `cff1edb66d909eb27d5952901e18abcf735a4340` | Already ancestor of remote main; no replay. |
| `integration/git-ci` | `89e656bd2c9f879c4fc7e6a0a343e17dc7d0f84a` | Already ancestor of remote main; no replay. |
| `main` | `95cb99b538422de18e9a6dca906791f67294452e` | Behind remote main; coordinator must preserve current untracked task files before any fast-forward. |
| `release/studio-git-ui-20261120` | `697291a27818612ae9dc53d83d4f99fa5887908e` | Equal to remote main; retain as historical branch unless coordinator separately retires it. |
| `wt/pi-a` | `c5bd21991d800be87b1b3b2871fe751e1bc92721` | Already ancestor of remote main; no replay. |
| `wt/pi-b` | `6d18e9f30578448f5ed60f1f4485a273c4461ae5` | Already ancestor of remote main; no replay. |
| `wt/pi-c` | `362d2521401f5b58d56e2b58c073e6d57410463a` | Already ancestor of remote main; do not add its placeholder CA or old lockfile. |
| `wt/pi-d` | `d5097f4dc157504ac5c633f81e7dbe11c2522f19` | Already ancestor of remote main; no replay. |
| `xc/pi-a` | `42c81d86b91664fb3a1b5642deff47b33d003402` | One report-only tip; content is already represented under the canonical Trellis cross-check path. Preserve content, not a duplicate root `CROSS_CHECK.md`. |
| `xc/pi-b` | `020236f4c6232def180eabb2974e15f7669e2ea1` | One report-only tip; canonical report content already represented. Do not add duplicate root report. |
| `xc/pi-c` | `4f71d98dd4d02c122ed1fe464f2be34a92ef5a73` | One report-only tip; canonical report content already represented. Do not add duplicate root report. |
| `xc/pi-d` | `057291768808f86d07614da7a688a5f08c595fa9` | One report-only tip; canonical report content already represented. Do not add duplicate root report. |

## Remote branch ledger (GitHub API snapshot)

Exactly **4 server branches** were returned; all were reported unprotected. The two equal main/release tips are one content state, not two unique changes.

| Remote branch | Tip SHA | Disposition |
|---|---|---|
| `origin/main` / GitHub `main` | `697291a27818612ae9dc53d83d4f99fa5887908e` | Canonical current remote main; baseline for coordinator review. |
| `origin/release/studio-git-ui-20261120` | `697291a27818612ae9dc53d83d4f99fa5887908e` | Equal to main; no unique content. |
| `origin/integration/clone-progress-native-20261121` | `194a6c9dd70873a472e441b67875766541572372` | Ancestor of remote main; no replay or remote deletion requested. |
| `origin/integration/git-ci` | `36faeb7260359971ad0b4dd180f747afe593e466` | Ancestor of remote main; no replay or remote deletion requested. |

## Five unmatched local tips: content classification

The exact count is **5 local tips not ancestors of remote main**: `dv/pi-a` plus four `xc/*` tips. Four are documentation-only cross-check reports whose content was already relocated into `.trellis/tasks/11-19-git-ci-validation/research/cross-check/`; they are valid durable research but duplicate at the old root path. The fifth is a valid historical cancellation record mixed with private/raw-device references. No unmatched tip contains a unique code implementation according to the existing audit.

- **Valid and already represented (4):** `xc/pi-a`, `xc/pi-b`, `xc/pi-c`, `xc/pi-d`. Keep the canonical relocated reports. Do not ordinary-merge all four because their old root `CROSS_CHECK.md` paths collide; do not re-add duplicate report files.
- **Historically valid but publication-sensitive (1):** `dv/pi-a`. The cancellation/unverified-status conclusion is useful; the original report and referenced evidence are not publication-safe without a privacy review. No device identifier, screenshot content, or raw evidence is reproduced in this report. Treat steps 3/4 as unverified, not as passed validation.
- **Raw/private device material:** the prior audit found four sibling evidence files (logs and screenshots) outside registered worktrees. They are preservation candidates only, not proof of current validation and not automatic GitHub-main content. Their exact privacy/publication disposition is **unverified here**.

## Conflict with the old ancestry plan

The earlier plan proposed an ordinary ancestry-preserving merge for `dv/pi-a`, then four `-s ours` history-only merges for `xc/*`, so every local tip became an ancestor. That plan conflicts with the current unified **no-private-history** and **no-rewrite** rules in one material case:

1. Merging `dv/pi-a`, including with `-s ours`, would make its original sensitive report reachable from public main history; later deleting/redacting the current file would not remove that history. Purging it would require forbidden rewriting. Extract only reviewed non-sensitive findings into a new commit based on clean main, with no parent link to the sensitive tip, and record the original-tip exclusion. Preserve originals privately without changing the local commit.
2. The four `xc/*` tips contain valid duplicate report history with no raw-device material identified by the prior audit, **not a fresh full-history privacy certification**. History-only merges are unnecessary for content preservation; if retained as an option they require privacy review of all newly reachable history. They must not reintroduce duplicate root reports. Ordinary sequential merges are expected to conflict.
3. The old requirement “all branch tips become ancestors” must yield to “no private history”; do not blindly merge all five. A sanitized child commit does not sanitize its sensitive parent. Record the `dv/pi-a` ancestry exclusion, preserve useful sanitized content separately, and leave published history and remote branches unchanged.

## Remaining preservation requirements (exact counts)

- **5 unmatched local tips** require explicit disposition; **4** have canonical content already preserved, **1** (`dv/pi-a`) requires privacy-safe historical preservation or documented exclusion.
- **1 unique historical device report** remains absent from canonical Trellis research according to the existing report; preserve its non-sensitive cancellation conclusion, but do not copy identifiers/raw evidence.
- **4 duplicate cross-check reports** need ancestry/content mapping only; no duplicate root files.
- **16 current untracked Trellis task files** require privacy/portability review and coordinator preservation after concurrent planning/research edits settle; this report is one of them. Counts are snapshots, not a staging-all instruction.
- Reuse the prior bounded inventory: **119 sibling candidates / 4,777,977 bytes**, plus **27 native scratch files / 28,301 bytes**, totaling **146 files / 4,806,278 bytes**. This includes **6 evidence PNG/log files** (four cancelled-device evidence files plus two spike screenshots); these are not automatically public. Counts were not re-enumerated today, and no preservation copy is certified. The optional diagnostic log/unpacked-HAP metadata and unexpanded dependency/build trees were outside that exact count.
- Preserve unique docs/briefs/historical scripts/experimental source and scratch provenance with original-path mapping; twenty scratch patch hunks and the four old verification Dart sources were already integrated/superseded per `branches.md`, not missing code to replay. Separate private/device data and generated output into the coordinator's approved non-public backup (`D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`) during later authorized execution, never by this report. Preserve originals until content/hash verification and retention decisions are recorded.
- Keep the old placeholder CA/lockfile and ignored trees untouched for now; no cleanup or move is authorized. Existing public-history privacy and current linked-worktree statuses remain unverified, not grounds for a rewrite or a clean-source completion claim.

All dispositions above are research findings, not execution instructions. The migration task remains in planning.