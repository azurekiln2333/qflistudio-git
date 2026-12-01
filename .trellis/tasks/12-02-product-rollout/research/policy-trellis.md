# Research: Trellis and rollout policy audit

- Query: Audit Trellis 0.6.17 completeness, the untracked `lichengyu` workspace skeleton, and the exact approved collaboration policy from sibling rollout PRD sections 0/1 through `b0cd70c`.
- Scope: internal repository and sibling Git metadata/text only.
- Date: 2026-12-02
- Audited target: `qflistudio-git` `HEAD` = `origin/main` = `93ec9e5be0b65be25b9f54bc3c713a6b614275c6`.
- Approved policy source: `qflistudio-next` `b0cd70cc0a6a08c437032249c9b1980d25a6b089`; sibling `HEAD`, `origin/main`, and `git ls-remote origin refs/heads/main` agreed at that SHA during review.

## Findings

### Approved collaboration policy: append required; not yet present

The authoritative verbatim section is in sibling `.trellis/tasks/12-02-product-rollout/prd.md` at immutable commit `b0cd70c`, lines 22–37 (subsection 1.1, source lines 17–38). Revisions `2000f8b`, `f40393c`, and `b0cd70c` respectively add the main-only/green-CI closeout, require green PR CI before merging code/workflows, and require preserving merged worktrees in `E:\MyNewProjects\Temp\ARecyclerBin\` rather than deleting them. The final section also requires PowerShell or `MSYS_NO_PATHCONV=1` for Herdr slash commands.

`qflistudio-git/AGENTS.md` currently ends with the native baseline exception (lines 45–47); it does not contain the approved section (`String.Contains` exact-block comparison against the source was false). Append the exact section from the source after the existing content. Preserve the Trellis managed block and all existing workspace/migration instructions. The sibling PRD's requested policy commit subject is `docs(agents): adopt workspace collaboration rules`.

The existing migration policy was added in `cf662d17223fc3f3a325872d293e143693c52764` (26 lines added to `AGENTS.md`); keep that historical text intact. The new section is an additional product rule, not a request to rewrite the migration record or alter native files.

### Trellis 0.6.17 completeness: runtime surfaces present; no missing templates to adopt

At audited target `93ec9e5`:

- `.trellis/.version` is tracked and contains `0.6.17`; `.trellis/.template-hashes.json` is tracked with manifest schema `__version: 2` and 257 hash entries. `.trellis/.gitignore`, root `.gitignore`, `.trellis/workflow.md`, and `.trellis/config.yaml` are tracked too. These baseline files originated in bootstrap commit `77c3015`.
- All 257 template-manifest paths exist and are tracked. Comparing SHA-256 after CRLF-to-LF normalization gives 256 matching entries and one mismatch: `AGENTS.md`. Its recorded hash `6cacfe99748b435d0660c2463c697bc323d53798aecf3492283ca8eac1b29682` matches the bootstrap `77c3015` version; the present file hash is `17ad80b0a8f617e33985e6f2843741ef778c11e39780fe00be3b4ebb3581b342` after LF normalization. `cf662d1` subsequently added the workspace policy outside the Trellis managed block. This is an explained local customization, not a missing or corrupt 0.6.17 artifact. Trellis meta guidance says local template customizations are treated as user-modified; do not hand-edit the manifest hash or regenerate files to conceal that state.
- Tracked `.trellis/scripts/` (28 files) and `.codex/` (8 files) have exact Git-tree object matches with sibling `qflistudio-next` at `b0cd70c`. The 46 tracked `.agents/` files are present and match the sibling's 46 paths; the sole blob difference is `.agents/skills/trellis-channel/references/command-reference.md`, whose local copy has only an additional final blank line. Both tracked `.trellis/agents/` files also exactly match the sibling.
- The target has eight tracked `.pi/` platform integration files (prompts, agents, extension, settings); the sibling has no `.pi/` tree. These are target-platform files, not missing 0.6.17 content. Do not replace or omit them.
- `.trellis/spec/` has 18 tracked files: backend, frontend, and thinking-guide indexes/content, including the task-specific cloud-execution and integration-fixtures specs. Markdown links from the three indexes resolve. The backend/frontend indexes still label general guideline scaffolds “To fill,” and the separate P1 `.trellis/tasks/00-bootstrap-guidelines/task.json` remains `in_progress`; this is existing project-spec bootstrap work, not a missing Trellis CLI template or a reason to copy the sibling app's extra feature specs. No blanket spec copy is indicated.
- `.trellis/.gitignore` ignores `.developer`, `.current-task`, `.runtime/`, agent runtime state, Python bytecode and other runtime files. No tracked developer/runtime state was found. Root `.gitignore` and `.trellis/.gitignore` are already committed; there is no uncommitted 0.6.17 `.gitignore` update to adopt here.

**No-op conclusion:** do not add duplicate `.version`, manifest, scripts, specs, Codex configuration, shared skills, or bundled-agent files; none is missing from the audited Trellis/runtime surfaces. The only planned documentation work found is the explicitly required exact `AGENTS.md` addition and correction of stale execution guidance below.

### Untracked `lichengyu` workspace skeleton: preserve as existing developer-owned content

`.trellis/workspace/lichengyu/index.md` and `journal-1.md` are untracked; the active rollout PRD (`prd.md` lines 39–49) explicitly says to preserve this pre-existing skeleton. The path and content identify a per-developer workspace. `journal-1.md` says it started `2026-12-01`; both files match the corresponding initial content generated by `.trellis/scripts/common/developer.py` for developer `lichengyu` (lines 35–40, 56–57, 77–110). The index has zero sessions and the initial empty-journal markers; neither file contains new rollout findings. Preserve their exact content, do not overwrite or delete them, and do not confuse them with this task's research artifact. The local ignored `.trellis/.developer` and `.trellis/.runtime` paths exist; their runtime contents were not inspected and are outside the durable-workspace audit.

The workspace rules in parent `AGENTS.md` lines 34–35 distinguish durable journals from ignored local runtime. Any eventual tracking/commit decision for the two existing untracked durable files belongs to the coordinator's classified change set; this audit made no change to them.

### Current execution specs need an additive policy reconciliation

`design.md` for this task, lines 16–18, explicitly calls for distinguishing historical migration ownership/gate rules from transferred target ownership and the newer approved PR/push policy while retaining historical receipts and the native baseline.

The present `.trellis/spec/backend/cloud-execution.md` still states at lines 50–56 and 73–79 that only historical coordinator `w5T:p1` approves commits/publication, peers never commit, push or dispatch CI, and direct pushes must never bypass the external migration gate. Those lines describe the November migration process, not the newly approved product rollout. Reconcile the current rule with that historical boundary: retain migration receipts, exact-SHA gate mechanics and baseline protections as historical/migration-only evidence, but make the latest user-approved ownership, commit/push, PR-before-main code/workflow, docs/Trellis direct-main, and hosted-CI rules authoritative for this rollout. Do not erase or retroactively alter migration facts.

`.trellis/spec/backend/integration-fixtures.md` lines 24–26 separately says to use local format/static checks when local execution is forbidden. That execution instruction conflicts with this task's current local boundary (“source/text/Git/API inspection only”) and the parent hosted-only policy. Clarify it so executable verification runs on hosted CI; preserve the fixture assertion and provenance requirements in lines 19–22 and 25–26. `.trellis/spec/backend/cloud-execution.md` lines 14–17 already says the older fixture/local-static-check wording does not override the local execution ban, but the fixture spec should still be consistent at its source.

These are narrowly scoped documentation corrections to make when the coordinator activates this planning task. No source, workflow, native payload, lock, plist, CA, pin, task status, or other peer-owned file was changed in this research turn.

## Files found

- `../qflistudio-next/.trellis/tasks/12-02-product-rollout/prd.md` at `b0cd70cc0a6a08c437032249c9b1980d25a6b089`: approved sections 0/1 and exact AGENTS policy.
- `AGENTS.md`: existing hosted-only/migration policy; append location at EOF; the exact new section is absent.
- `.trellis/.version`, `.trellis/.template-hashes.json`, `.trellis/.gitignore`, `.gitignore`, `.trellis/scripts/**`, `.trellis/spec/**`, `.trellis/config.yaml`, `.trellis/workflow.md`, `.trellis/agents/**`, `.codex/**`, `.agents/**`, `.pi/**`: audited tracked Trellis/runtime inventory.
- `.trellis/spec/backend/cloud-execution.md`: migration gate, ownership, and hosted-only boundaries; historical/current policy reconciliation target.
- `.trellis/spec/backend/integration-fixtures.md`: fixture assertions and one obsolete local-static-check instruction.
- `.trellis/tasks/12-02-product-rollout/{prd.md,design.md,implement.md,implement.jsonl,check.jsonl,task.json}`: active planning scope, decision, execution boundaries, context, and `planning` status.
- `.trellis/tasks/00-bootstrap-guidelines/{prd.md,task.json}`: separate in-progress P1 spec-bootstrap task.
- `.trellis/workspace/lichengyu/{index.md,journal-1.md}` and `.trellis/scripts/common/developer.py`: existing per-developer workspace content and its initializer template.

## Related specs

- `.trellis/spec/backend/cloud-execution.md`
- `.trellis/spec/backend/integration-fixtures.md`
- `.trellis/spec/backend/index.md`
- `.trellis/spec/frontend/index.md`
- `.trellis/spec/guides/index.md`
- `.agents/skills/trellis-meta/SKILL.md` (local Trellis customization boundaries)
- `.agents/skills/trellis-meta/references/local-architecture/generated-files.md` (managed template and customization guidance)
- `.agents/skills/trellis-meta/references/local-architecture/workspace-memory.md` (developer workspace ownership and persistence)

## Caveats / Not Found

- This report is a planning audit, not implementation approval. `task.json` remains `planning`; no file other than this task-owned research report was edited by this researcher.
- The sibling policy baseline was verified against the live `qflistudio-next` GitHub `main` ref at the recorded SHA; future changes require a new authorization/review rather than substituting a newer unapproved PRD.
- This audit did not run builds, tests, linters, analyzers, dependency commands, `trellis update`, or local product validation. It did not inspect the ignored `.trellis/.runtime` contents or mutate Git refs/worktrees/remotes.
- The sibling app has additional project-specific spec files; their absence here is not a 0.6.17 incompleteness finding and does not authorize copying app-only guidance into the plugin.
