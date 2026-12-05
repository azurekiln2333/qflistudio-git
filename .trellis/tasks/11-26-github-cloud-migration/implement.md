# Execution and verification plan

Status: **in_progress**, directly on **main**; no PR or feature branch. The 2026-11-27 approval at `D:/MyNewProjects/_orchestra/decisions/qflistudio-git.md` already passed the planning/activation gate. Do not ask for another migration approval or rerun activation merely because historical research says planning. This plan does not mark execution complete.

## Ownership and operating limits

**2026-11-27 ci-decoupled update:** do not wait for CI to complete independent
publication/parity/handoff. Source p2 owns delegated target ff-only sync only
after the coordinator supplies the exact gate receipt; p3 watches CI; p4 verifies
branch/backups; p5 verifies cleanup/policy; target p2 coordinates read-only ACK.
All peer closing reports are external orchestration metadata. Coordinator writes
`migrated.json` after actual clean parity and ACK, then `done.json` after final-SHA
CI triage. Earlier coordinator-only language permits this explicit delegation,
not independent target writes. Infrastructure gets one retry, then workflow
repair; evidenced pre-migration failures are follow-up; migration regressions
must be fixed and gate-published. No local product execution is permitted.

- `w5T:p1`: coordinator; all authorized Git mutations, per-requirement commits, push-gate request, progress/status files, final integration and source-controlled destination ff-only sync.
- `w5T:p3`: this bounded reconciliation; only migration `prd.md`, `design.md`, `implement.md`, `task.json`, `implement.jsonl`, `check.jsonl`, and all files under the native-hydration follow-up. No delegation, Git mutation, CI dispatch, product edit, or completion status.
- `w5T:p4`: coordinator-authorized sanitization of the four current reports flagged by the full-candidate scan; preserve published history. Coordinator assigns all other peer scopes explicitly; never overlap another agent's files.
- `w6N:p1`: target coordinator; explicitly authorized source-controlled ff-only sync **after a verified gate push**. Target agents remain read-only until the final handoff receipt.
- App `w65:p1` and core `w63:p1` retain their workflows/pins. No native producer, desktop adapter, hydration, installer or consumer implementation is assigned in this migration.

Use short read/edit/Git/GitHub metadata commands with a 30-second timeout. No local builds, tests, analyzers, dependency restores, installers/SDK installs, artifact downloads/hydration, emulators, native compilation, or WSL commands. This peer executes no commits, pushes, gate requests, target sync or CI dispatch; coordinator-only operations below are an execution plan, not peer authorization.

The coordinator logs each actual step in `D:/MyNewProjects/_orchestra/status/qflistudio-git.progress.md` and preserves/renames an earlier blocked receipt as required by the approved decision. Historical research remains historical; current decisions, final scans, and new execution receipts take precedence over stale planning instructions.

## Gate 0: approved activation and baseline

- [x] Existing task creation, four-peer research, cross-product ownership and destination-path discovery recorded.
- [x] User approved the narrowed migration on 2026-11-27; task metadata is `in_progress`, `branch=main`, `base_branch=main`, with no PR.
- [ ] Coordinator records/verifies the current baseline receipt: source `main` was advanced to `697291a27818612ae9dc53d83d4f99fa5887908e` per `research/branches-disposition.md`; recheck live metadata rather than repeating the original eleven-commits-behind plan.

Read-only metadata: `git status --porcelain=v1 --untracked-files=all`, `git branch --show-current`, `git rev-parse HEAD`, `git rev-parse 'HEAD^{tree}'`, `git remote -v`, `git remote get-url --all origin`, `git remote get-url --push --all origin`. Verify both URL directions point only to the intended GitHub repository.

## Gate 1: preservation, privacy, and policy

Dependency: approved scope; no additional planning approval.

- [ ] Coordinator rechecks refs/worktree/stash and durable-file inventories; preserve all sixteen local branches/worktrees and all remote branches. No pruning, deletion or history-only merges.
- [ ] Verify one disposition per branch using `research/branches-disposition.md` plus the historical full-SHA ledger. Already-integrated tips need no replay. Four `xc/pi-*` reports stay at canonical Trellis paths; do not merge their ancestry or duplicate old root reports.
- [ ] Verify sensitive `dv/pi-a` material is preserved privately under `D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`, with non-sensitive verification/provenance. Never merge/cherry-pick the sensitive ancestry; publish only `research/dv-pi-a-sanitized.md` and the disposition.
- [ ] Classify durable source/Trellis and bounded sibling/support material: archived/per-worktree progress, handoff/briefs/tools/evidence/spike and native-scratch provenance. Preserve unique safe content or explicitly document private/generated/duplicate dispositions; do not replay superseded patches or publish raw device logs/screenshots/private data.
- [ ] Obtain p4's receipt for current-file sanitization of the four reports identified in `research/full-candidate-scan.md`. Review final current-tree text; do not claim a history purge or erase historical audit findings.
- [ ] Review clone-visible `AGENTS.md` policy against `E:/MyNewProjects/QFLIProjects/AGENTS.md`. Keep the approved cloud-only rules and inventory-only cleanup boundary; no unapproved tooling/workflow/lock/payload changes.
- [ ] Verify schema-2/API-3 lock, public CA, seven tracked libraries, three locked XCFramework plists and current production pins are unchanged. Native publication/hydration/promotion/removal stays deferred.

Read-only inventory: `git for-each-ref`, `git worktree list --porcelain`, `git stash list`, `git ls-files --others --exclude-standard`, `git diff --name-status`, and bounded blob/hash/ancestry reads. Classify files before staging; never use blanket staging to absorb another agent's work.

## Gate 2: evidence and follow-up capture, not native implementation

Dependency: preservation/compatibility boundary understood.

- [ ] Coordinator reviews the latest available GitHub GET metadata per platform: full source SHA, run/job ID and conclusion, exact artifact name/ID/expiry, signing state and runtime limits. Use `research/unified-cloud.md` as a dated baseline, not a fresh run receipt.
- [ ] Preserve the exact **2026-12-05** artifact expiries and platform gaps in `.trellis/tasks/11-27-native-api3-immutable-hydration/prd.md`; keep that task `planning` and dependent on this migration/handoff.
- [x] State baseline limits: three mobile native producers and Linux host FFI are not six-platform packaging/install/runtime; Windows/macOS producers and desktop adapters, OHOS cloud app/runtime, signed device packages and app installers are follow-ups. Evidence: [CI receipt 2026-12-05 - run 47061514375](research/publication-checkpoint.md#ci-receipt-2026-12-05---run-47061514375), workflow `Native libraries`, event `workflow_dispatch`, headSha `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`, status `completed`, conclusion `success`; `Example Android APK: success` supersedes the earlier dependency-resolution failure, `Example iOS simulator build and test: success`, and `Publish release artifacts: skipped`. The receipt explicitly states: "This is plugin/native + Linux host evidence and not six-platform app delivery."
- [ ] Preserve producer **and** downstream consumer exact-candidate evidence as a prerequisite to any future pin promotion/payload removal. No API 3 release, read-only hydration, desktop implementation, production pin change or payload removal occurs now.
- [ ] Carry gaps, expiry, owners, follow-up path and no-six-platform-success statement into final handoff and `done.json` notes. Missing external signing/runtime evidence remains explicit, not relabelled as migration success.

Permitted evidence is metadata only: `gh api` GETs and `gh run view`/`gh run list` without log/artifact downloads. No `gh workflow run`, producer dispatch, local artifact hydration or native fixes are part of this peer's assignment.

## Gate 3: direct-main candidate review and coordinator gate publication

Dependency: preservation/policy review, p4 receipt and explicit dispositions are complete.

- [ ] Coordinator reviews only assigned/safe changed paths and current contents; commit on `main` one approved requirement at a time, with no attribution lines. No fake PR branch, history merge, force push, reset or overwrite of others' edits.
- [ ] Quiesce writers and obtain an independent scan of the **full final candidate tree and unpublished ancestry**, not only the diff. Record exact full SHA/tree and scan findings before writing the push request. `research/full-candidate-scan.md` is an earlier snapshot whose overlay digest is invalidated by these edits and by p4's redactions.
- [ ] Resolve unexpected new private/secret/generated-output findings. Confirm current redaction and record the residual already-published-history limitation; the existing native payloads are retained compatibility inputs, not a source-only certification. Re-scan after any candidate change.
- [ ] Coordinator verifies clean source status, direct-main branch, trusted fetch/push URLs and remote fast-forward relation. Review staged paths/content and new commit messages; no blanket add or private backup publication.
- [ ] Only coordinator writes the full exact-SHA push request under `_orchestra/push/`. The approved gate pins every check and push to that immutable SHA; it is a backstop, not a substitute for the recorded full-tree scan. No direct peer push or gate edit.
- [ ] Verify gate receipt and actual GitHub `main` SHA. A no-op PASS is acceptable as a no-op only; it proves neither a new commit nor fresh CI. Inspect any actual post-push run and report missing/failing evidence without claiming a six-platform result.

Review metadata: `git diff --cached --name-status`, `git diff --cached`, `git log`, `git rev-parse HEAD`, `git ls-remote origin refs/heads/main`. Do not execute the gate as a speculative preflight; its request authorizes publication.

## Gate 4: authorized destination sync, parity, and handoff

Dependency: verified exact-SHA gate push and the target's explicit authorization already recorded; no target peer writes.

- [ ] Source coordinator checks the existing destination `E:/MyNewProjects/QFLIProjects/qflistudio-git` for clean status, GitHub-only fetch/push URLs and ff-only precondition. Perform the authorized fast-forward-only GitHub synchronization; stop on dirty/divergent state. Do not reset, re-clone over existing work, or ask target peers to pull independently.
- [ ] Verify source HEAD = GitHub `main` = target HEAD; compare full tree IDs, tracked path inventory and durable source/Trellis content. Classify line-ending/local-identity/cache differences without changing source history.
- [ ] Both source and target status must be clean. Keep all source branches/worktrees, old directory and private backup intact; no cleanup mutation is needed to claim parity of reviewed tracked content.
- [ ] Send final SHA/tree, branch dispositions, backup verification summary, CI receipt/limitations, follow-up path and inventory-only cleanup procedure to `w6N:p1`; obtain its exact acknowledgement and ownership-transfer receipt.
- [ ] Coordinator alone writes completion status only after actual parity/receipt gates pass, with platform gaps and **2026-12-05** expiry in `done.json` notes. This peer does not archive/complete the migration or write a done receipt.

## Cleanup and rollback boundaries

- Produce/review a path-by-path inventory and future retirement procedure only. No file/output deletion, worktree/branch retirement, private backup removal, WSL unregister/move/shutdown/compaction, or old-source removal is authorized by this migration.
- All five registered WSL distributions/backing roots remain outside this Git task. Historical cleanup proposals are not permission to act.
- Dirty/divergent clones, remote races, unresolved privacy, missing preservation evidence or incompatible payload changes: stop and record the blocker; preserve work, do not reset/clean/rewrite.
- Native producer/consumer failures or absent signing/runtime support do not authorize local builds or pin changes. Retain the working contract and leave implementation/promotion to the separate planning follow-up.
