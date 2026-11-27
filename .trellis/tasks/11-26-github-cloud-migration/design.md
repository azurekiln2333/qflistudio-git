# Migration design

## Authority, status, and boundary

The 2026-11-27 18:50 user ruling `ci-decoupled.md` takes precedence over earlier
CI-wait language: exact-SHA publication, clean parity and target ACK produce
`migrated.json` while CI may remain pending; `done.json` adds final-SHA CI evidence
and failure disposition. The coordinator may delegate the controlled ff-only
sync to a named source Pi after an exact verified gate receipt. Target ownership
still requires an explicit full-SHA/tree handoff. The bounded `example-ios`
workflow diagnostics are migration CI work; native/product/pin boundaries remain.

The approved decision at `D:/MyNewProjects/_orchestra/decisions/qflistudio-git.md` (2026-11-27) controls this task. Status is `in_progress`; work is directly on `main` with `base_branch=main` and no PR. Approval/activation already occurred: do not send the migration back through another planning wait. This document reconciles the execution boundary, not a completion claim.

The behavior gap is portability and preservation: reviewed source/Trellis progress must reach GitHub and the independent E-drive clone without exposing private device history or disturbing the current native contract. Native API 3 immutable publication/hydration, new desktop support, pin changes, payload removal, and mandatory six-platform delivery are excluded and carried by the planning-only follow-up.

Only coordinator `w5T:p1` owns commits, push-gate requests, progress/status receipts
and final integration. Peers edit only disjoint assigned source/text paths. After
an exact gate receipt, a named source Pi may perform the coordinator-controlled
destination `git pull --ff-only` and parity check; target agents remain read-only.
This document-edit peer must not commit, push, dispatch CI, delegate, or perform
builds/tests/analyzers/installs/downloads/WSL operations.

## Evidence precedence

1. The approved decision and subsequent explicit coordinator receipts define current scope/authority.
2. `task.json`, this design, `prd.md`, and `implement.md` describe the current operative task.
3. `research/branches-disposition.md` and `research/dv-pi-a-sanitized.md` record the narrower preservation disposition; verify their claims against the final candidate before publication.
4. `research/full-candidate-scan.md` is a bounded candidate snapshot, not a permanent clean certificate. Any later file edit requires a fresh exact-candidate scan.
5. Original and `unified-*` research reports remain historical evidence. Their old planning status, ancestry-merge proposals, gate defects, payload-removal requirements, and cleanup recommendations are not execution authority. Do not rewrite them to pretend later execution occurred.

The approved gate fix pins all checks and the push to the full requested SHA. This supersedes the earlier gate audit's symbolic-HEAD race finding; the rest of that report remains useful bounded risk evidence, not proof of the current gate implementation.

## Source and history preservation

- Canonical remote is `https://github.com/azurekiln2333/qflistudio-git.git`; verify both fetch and push URLs and every configured push URL. The decision's logical `github/main` maps to this clone's verified `origin/main`; do not add a second remote merely to match spelling.
- Initial source `main` was `95cb99b538422de18e9a6dca906791f67294452e`, eleven commits behind published `697291a27818612ae9dc53d83d4f99fa5887908e`. The newer branch disposition records the coordinator's fast-forward. Recheck current metadata; never reapply the stale initial snapshot or force-reset shared work.
- Preserve all sixteen local branches/worktrees and account for all remote branches. Already-integrated tips need no replay. Four `xc/pi-*` report blobs are already represented at canonical Trellis paths; retain their branches without duplicate root reports or history-only merges.
- Never merge/cherry-pick sensitive `dv/pi-a` ancestry, including an `ours` merge. Preserve its sensitive device-history material privately at `D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`; verify the backup without copying private bytes into Git. Publish only the independently sanitized finding based on clean `main` ancestry.
- Preserve unique portable tasks, research, specs, journals, workflow and source progress with provenance. Inventory archived/per-worktree Trellis and the bounded sibling handoff/briefs/tools/evidence/spike/native-scratch candidates. Do not blindly stage ignored trees, replay superseded fixes, or publish screenshots/raw logs/private/device material. Unclassified material stays intact and is reported, not deleted.
- The coordinator has authorized `w5T:p4` to sanitize the four current reports identified by the scan while leaving published history intact. This is current-file redaction, not a purge or history rewrite. Wait for p4's receipt, review the new current-tree bytes, and explicitly retain the historical privacy limitation.

## Compatibility and cloud evidence boundary

Keep the historical consumer contract unchanged: app `c5f4bc3afe9c81ba488fd3f544d43c3dac061512`, core `476a30acee21dc486ee2849dd8064a7be665e4d5`, plugin `697291a27818612ae9dc53d83d4f99fa5887908e`; schema-2/API-3 lock, public CA, seven tracked libraries, and the lock's three XCFramework plist records. These are compatibility baselines, not authority to change other repositories.

The committed mobile payload provenance is source `194a6c9dd70873a472e441b67875766541572372`, run `44863517943`; exact lock file hashes remain authoritative. `native-v0.1.1` predates API 3 and is not a replacement. Existing run artifacts expire **2026-12-05**; exact UTC times and platform gaps are copied into the follow-up PRD from `research/unified-cloud.md`.

This migration records, rather than implements, the present platform state:

- Windows: no native producer/artifact, desktop adapter/default DLL loader, job, installer, or runtime proof.
- Linux: successful x86_64 host `.so`/C smoke/real FFI checks via `QFLI_GIT_LIBRARY`, not a desktop adapter/package or app installer.
- macOS: an iOS build runner is not a macOS producer; no desktop adapter/podspec/default dylib loader or runtime job.
- Android: three ABI native checks pass; latest example APK job failed dependency resolution, while a prior run at the same SHA passed. No uploaded APK/emulator/runtime or production signing proof.
- iOS: device/simulator XCFramework and simulator integration pass; no uploaded example archive, signed device IPA, provisioning, or device-runtime proof.
- OHOS: two ABI native checks pass; no cloud Flutter HAP build/runtime; compatible full SDK/toolchain, signed HAP and device runtime remain unproven.

Latest recorded run `44872145265` failed in the Android example; same-SHA run `44867887807` passed all non-release jobs; neither is a new migration validation. Record actual latest metadata after gate publication without relabelling an old run as final-SHA evidence. Report missing/skipped checks and signing/runtime limitations in handoff and `done.json` notes. Six-platform success is not a migration gate; missing native/desktop/app work is follow-up scope, not a reason to invent results.

All builds/tests/analyzers/restores/installs/emulators/hydration run only on GitHub-hosted runners. The migration's policy deliverable is clone-visible cloud-only guidance matching `E:/MyNewProjects/QFLIProjects/AGENTS.md`. Do not expand it into unapproved native tooling, workflow, lock, or consumer changes.

## Publication, destination synchronization, and handoff

Direct-main review is file/content review plus independent exact-candidate inspection, not a fabricated PR. Keep one commit per approved requirement, no attribution trailers, and stage only classified paths. Existing payloads are retained byte-for-byte; the gate backstop does not certify a source-only tree.

Before the coordinator writes any push request, finish current-file sanitization and collect a fresh full-tree/privacy/secret/output scan against the final candidate and its unpublished ancestry. Record full SHA/tree and the actual findings, including any historical privacy limitation. Any unexpected new secret/private/output finding blocks publication until resolved; the old snapshot is not clearance for changed files. Quiesce writers from final review through the immutable-SHA gate receipt. A no-op PASS is acceptable only as a no-op, not as proof of new commits or a new CI run.

Coordinator update: target `w6N:p1` explicitly authorizes **source-controlled fast-forward-only synchronization after a verified gate push**. Target peers remain read-only until the final receipt. The source coordinator checks destination clean state and both GitHub URLs, performs only authorized ff-only synchronization, and stops on divergence/dirty state. Do not reset the target or let target peers pull independently.

Verify source HEAD = GitHub `main` = destination HEAD, tree IDs, tracked/durable file inventories, and clean status. Git blobs are authoritative for tree parity; classify any working-file line-ending/symlink differences separately. Check submodules/nested repositories only if present. Keep source, worktrees, and backups intact. The final receipt carries exact SHA/tree, CI metadata, branch disposition, follow-up/cleanup paths, limitations, and target acknowledgement. Only then may the coordinator write completion status; this peer leaves the migration `in_progress`.

## Inventory-only cleanup and rollback

All five registered WSL distributions/backing roots are excluded from mutation. Cleanup records may list resolved paths, ownership, size, tracked/source exclusions, and future preservation prerequisites, but authorize no file deletion, worktree/branch retirement, WSL unregister/move/shutdown/compaction, or old-source removal.

Rollback preserves work: stop on dirty/divergent clones, unresolved privacy findings, unclassified content, or remote races; never force-reset, clean, prune refs, or overwrite another agent's files. Use new reviewed commits for a source correction under coordinator control, not rewritten public history. Keep native pins/payloads intact; any new producer/consumer failure belongs to the separate planning follow-up and is debugged only in the cloud.
