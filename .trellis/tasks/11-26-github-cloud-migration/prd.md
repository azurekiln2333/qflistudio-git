# GitHub synchronization, branch preservation and cloud-only migration

## Goal

Make GitHub `main` the portable source of truth for qflistudio-git and preserve the durable Trellis migration record. This is a direct-main migration from `D:/MyNewProjects/qfli_git`; there is no feature branch or pull-request workflow for this task. The task remains `in_progress` until the coordinator completes its execution and handoff gates.

## Approved scope

**2026-11-27 18:50 update:** the user-approved external `ci-decoupled.md`
directive separates migration delivery from CI completion. Publish reviewed
source/progress, verify clean source/target/GitHub parity and obtain the exact-SHA
target ACK without waiting for CI; record `qflistudio-git.migrated.json` first.
`done.json` additionally requires CI evidence and the directive's failure triage.
One Pi watches CI while others finish independent migration work. The bounded
`example-ios` workflow diagnostic repair is approved migration work; product
source/native inputs and consumer pins remain unchanged. This task stays
in progress until final CI disposition and documentation closeout.

The controlling decision is `D:/MyNewProjects/_orchestra/decisions/qflistudio-git.md` (approved 2026-11-27). The migration owns repository/history inventory, safe source and Trellis preservation, cloud-only policy, current CI evidence, GitHub-main synchronization, parity, and handoff.

- Preserve every local branch and registered worktree; delete no refs, worktrees, files, or WSL distributions.
- Exclude the `dv/pi-a` ancestry from public history because it contains sensitive device history. Preserve sensitive material only in the private dated backup root and publish only the sanitized disposition. Coordinator-authorized peer `w5T:p4` owns sanitizing the four flagged current reports without rewriting already-published history.
- Keep the four `xc/pi-*` branches and their canonical report content without merging duplicate/history-only ancestry.
- Fast-forward local `main` to the verified GitHub `main` when the coordinator's read-only preconditions hold, then commit reviewed durable migration/Trellis progress directly on `main`. Target `w6N:p1` has explicitly authorized source-controlled ff-only destination sync after a verified gate push; target agents remain read-only until handoff.
- Retain existing API 3 pins, lock, CA, and seven tracked native payloads byte-for-byte during this migration. Native publication, hydration, pin promotion, and payload removal belong only to the planning follow-up `11-27-native-api3-immutable-hydration`.
- Record current GitHub Actions evidence and limitations honestly. The baseline is not six-platform delivery: it covers mobile native producers plus Linux host validation, with desktop adapters/producers and several app/runtime/signing gaps.
- Keep all builds, tests, analyzers, dependency/SDK installs, artifact downloads/hydration, emulators, native compilation, and WSL operations on GitHub-hosted runners or out of scope. Local work is source/text editing and read-only metadata only.
- Keep cleanup inventory-only. Record candidates and retirement procedures, but do not delete outputs, retire worktrees, unregister WSL, or remove shared data.

## Requirements

1. **Inventory and preservation:** account for all remotes, fetch/push URLs, local/remote branches, worktrees, stashes, tracked/untracked/ignored durable files, and project support directories. Preserve unique portable Trellis/source progress with provenance. Exclude generated output, caches, credentials, device originals, private documents, and machine runtime state.
2. **History safety:** document one disposition for every observed branch. Do not merge `dv/pi-a`, use an `ours`/history-only merge, or otherwise make sensitive ancestry reachable. Keep all branches and worktrees intact. The four `xc/pi-*` reports remain represented at their canonical paths without duplicate root files.
3. **Cloud-only policy:** retain clone-visible agent guidance and cloud hygiene rules. No local execution may create build/dependency/native output. Existing published API 3 payloads are compatibility inputs for this migration, not newly hydrated output.
4. **CI evidence:** record the latest available run/job/artifact metadata per platform, artifact expiry, signing state, runtime limits, and the distinction between plugin/native evidence and app installer evidence. State that the current evidence does not prove six-platform completion.
5. **Compatibility boundary:** keep ABI v3, current app/core/plugin pins, schema-2/API-3 lock, CA, and seven payloads unchanged. The follow-up may promote a pin or remove payloads only after exact producer **and** downstream consumer cloud evidence passes.
6. **Synchronization and handoff:** after authorized coordinator execution, verify GitHub `main`, source, and destination have the same full commit/tree and durable tracked content, with GitHub-only fetch and push URLs and clean worktrees. Obtain the target coordinator's explicit handoff acknowledgement through Herdr.
7. **Backup and cleanup:** create/verify the private dated migration-backup disposition for sensitive `dv/pi-a` material without publishing it. Keep the cleanup manifest inventory-only and exclude all five registered WSL distributions/backing roots from mutation.

## Acceptance criteria

- [ ] A complete branch/worktree/ref/stash disposition exists; all branches/worktrees are retained, `dv/pi-a` ancestry is excluded, and sanitized historical findings do not expose device data.
- [ ] Durable source/Trellis progress and the cloud-only policy are reviewed for GitHub `main`; no new generated native payload, credential, private device evidence, or cache is introduced.
- [ ] Existing API 3 lock/pins/CA/seven payloads remain unchanged in this migration, and the planning-only follow-up is linked with its producer/consumer promotion gate.
- [ ] Current CI evidence is recorded with run IDs, conclusions, artifact names/expiry, signing/runtime limits, and explicit desktop/mobile/app gaps; no six-platform success claim is made.
- [ ] The coordinator's direct-main execution records exact SHA/tree parity, GitHub-only remotes, clean source/target state, and target handoff acknowledgement.
- [ ] Cleanup is represented only as an inventory/procedure; no deletion, branch/worktree retirement, WSL unregister, build, test, download, or local hydration is performed by this task.

## Out of scope and non-goals

- API 3 immutable native release publication, read-only hydration implementation, lock/pin promotion, tracked-payload removal, or producer/consumer implementation. These are follow-up planning work.
- Mandatory six-platform native/application delivery, desktop adapters, app installer changes, signed packages, installed-device/runtime claims, or app-owner workflow changes.
- Merging private or report-only branch ancestry merely to make tips ancestors; rewriting history; deleting local/remote refs or worktrees; or cleaning files from shared locations.
- A fake PR branch or a second planning approval gate. The approved task is already `in_progress` on `main`; the coordinator proceeds through the documented gates.

## Current limits

The existing research reports are historical/read-only evidence and are not rewritten as part of this reconciliation. `research/README.md` indexes the current operative policy/decisions and preservation/privacy/cleanup receipts; new receipts must describe actual execution, not overwrite historical audits. The full-candidate scan is a snapshot and must be rerun by the coordinator after final task-document edits and before any publication gate. The migration is not complete merely because the documents are reconciled; execution, parity, cloud evidence, and handoff remain outstanding.
