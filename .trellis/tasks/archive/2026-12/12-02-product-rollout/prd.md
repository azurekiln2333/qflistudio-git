# Product rollout: Git plugin

## Goal

Apply sections 0 and 1 of the approved sibling qflistudio-next product-rollout
PRD, including revisions 2000f8b, f40393c and b0cd70c supplied on 2026-12-02.
Section 2 explicitly excludes this plugin/example repository.

## Requirements

- Append the latest verbatim collaboration section to AGENTS.md, including
  PowerShell/MSYS handling, PR-before-main code/workflow changes, pull_request
  triggers, main-only branch closure and recycle-bin preservation.
- Audit Trellis 0.6.17 completeness; adopt only verified missing durable files.
- Audit live UI/l10n text. Replace actual defensive coverage/status wording with
  direct facts in all present languages; preserve technical facts/archive evidence.
- Add pull_request triggering to the existing native build/test workflow.
  Code/workflow changes must pass PR CI before merging. Documentation and Trellis
  records may land directly on main. Commit/push each completed logical change.
- Inventory local/remote branches, worktrees and open PRs. Delete merged refs;
  push archive/<branch> tags for obsolete divergent tips before deleting refs.
  Required unfinished work follows the PR/CI route.
- Temporary worktrees/copies/files live only in E:/MyNewProjects/Temp/<repo>-<purpose>-<YYYYMMDD>.
  After validation/merge, detach worktrees and use git worktree move into
  E:/MyNewProjects/Temp/ARecyclerBin. Do not delete files. Outside-Temp worktrees
  are reported without moving them.
- Record final SHA, runs/job conclusions and branch/tag/worktree dispositions.

## Acceptance Criteria

- [ ] Exact approved collaboration section is committed in AGENTS.md.
- [ ] Trellis/UI audits have concrete findings or evidence of no changes needed.
- [ ] Native workflow runs on PR; every code/workflow PR is green before merge.
- [ ] Main's final SHA has all applicable workflows completed with success.
- [ ] Local/remote branches contain only main (origin/HEAD alias permitted),
  gh pr list is empty, and removed divergent tips have remote archive tags.
- [ ] Worktree preservation and hosted run conclusions are recorded.

## Constraints and boundaries

- Local work is source/text editing and Git/GitHub metadata inspection. All
  builds/tests/analyzers/installs/artifacts remain on GitHub-hosted runners.
- Preserve native payloads, lock, XCFramework plists, CA and app/core pins.
- Coordinator gpt-6-astra ultra and all four Pi newapi/gpt-6.1-sol max footers
  were verified. Pi tasks are disjoint; the coordinator serializes Git mutations.
- Preserve unrelated existing .trellis/workspace/lichengyu skeleton and icon sources.
- English imperative Conventional Commits, at most 72 characters, no attribution.
- Section 2 application packaging, central signing, native hydration redesign,
  old source clones, private backups and WSL cleanup are outside this task.

## Open decisions

No unresolved product decisions. The user approved the final execution plan in
this session before task activation.

## Approved addition: user README set

The user subsequently approved sibling rollout section 5. Produce README.md in
English, docs/README.zh-CN.md in Simplified Chinese, and docs/README.zh-TW.md in
Taiwanese Traditional Chinese, titled QFLIStudio Git. Keep their facts/sections
aligned, use the required language links, and keep each file 40-100 lines.
Apply the ste-zh skill and writing-rules reference with 中文-顺 mode. Describe
existing capabilities, consumers and one dependency snippet for this plugin.
Move developer/build/test/CI/signing/evidence content into docs/development.md
without losing information; correct stale claims against source. Each file gets
its own commit and push. Add the section-5 README boundary to AGENTS.md. Perform
this in the detached Temp README worktree in parallel with existing CI work.
