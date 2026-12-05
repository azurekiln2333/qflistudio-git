# Published migration checkpoint and closing protocol

Observed 2026-11-27. This receipt distinguishes the published checkpoint from
the later workflow/documentation publication and final ownership transfer.

## Published identity and preservation

- GitHub repository: `azurekiln2333/qflistudio-git`.
- Source: `D:/MyNewProjects/qfli_git`.
- Destination: `E:/MyNewProjects/QFLIProjects/qflistudio-git`.
- Published checkpoint: `0af4212c712209c714b79018f4ea0cbe432dca1b`.
- Tree: `b9b110f007ff5ae705831f14cb81a49ea3c9fbea`.
- The exact-SHA gate completed on 2026-11-27 at 16:49:27 local time:
  `ok=true`, `push_rc=0`, zero problems/warnings; eight individually reviewed
  preexisting template/resource icons were allowed. No direct push was used.
- Source, GitHub main and destination were verified at that SHA/tree. Both
  clones were clean with only the canonical GitHub origin for fetch and push.
  All **657 tracked working files were byte-identical** after source-only
  checkout newline alignment; the Git tree did not change.
- All 16 local branches and all 16 registered worktrees remain. Four remote
  branches remain. `branches-disposition.md` accounts for each tip. No merge
  exposed sensitive `dv/pi-a` ancestry; four `xc` reports were already canonical.
- The verified preservation inventory contains 147 private originals totaling
  4,811,852 bytes and 140 public archival payloads totaling 233,793 bytes
  (136 exact, four sanitized). Seven raw evidence/report files remain private.
  See `preservation-receipt.md`; the private incremental bundle requires its
  published parent and is not a standalone repository backup.
- A fresh closing recheck verified all 147 private original hashes, all 140
  public payload hashes, 16 branches and 16 worktree states. The only dirty
  linked worktree remains old `wt/pi-c` with its known untracked placeholder
  CA and local lock; it is preserved intact. No stashes were present.
- Current report identifiers were redacted. Already-published history remains;
  this is **not** certification of privacy-clean ancestry.

## Hosted validation snapshot

Workflow: `.github/workflows/native.yml`, **Native libraries**.
Run **45968663654**, attempt **1**, exact checkpoint SHA above; created
`2026-11-27T08:49:28Z`. As observed at `2026-11-27T09:13:29Z`, the run was
**in_progress**, not a completed green run.

| Job | Job ID | Observed result | Evidence boundary |
| --- | --- | --- | --- |
| Host smoke test | 140403417403 | success | Linux host native contract/smoke |
| Contract, bindings and native lock | 140403417902 | success | Header/bindings and committed lock |
| OpenHarmony (2 ABIs) | 140403781687 | success | arm64-v8a and x86_64 native libraries |
| Dart analyze and tests | 140403781693 | success | Hosted plugin/example checks and host FFI |
| iOS (device and simulator) | 140403781793 | success | Native device/simulator framework build |
| Android (3 ABIs) | 140403781795 | success | arm64-v8a, armeabi-v7a and x86_64 |
| Example Android APK | 140404536868 | success | Debug example build; no release installer/runtime claim |
| Example iOS simulator build and test | 140404444881 | in_progress | Build and simulator boot succeeded; integration still running |
| Publish release artifacts | 140405138863 | skipped | Main push, not a native release tag |

Attempt 1 subsequently completed **cancelled**: iOS job `140404444881` ended
at `2026-11-27T09:52:35Z`, after its 60-minute job limit. Its completed log
shows the integration-test Xcode build finished at `09:02:37Z`, followed by
no `[qfli-git-flow]` markers before cancellation and orphan `simctl` cleanup.
This establishes missing runtime evidence, not a diagnosed plugin defect.
The coordinator requested only that job's hosted rerun on the same source;
attempt 2 job `140436111472` started at `2026-11-27T10:01:00Z`. No workflow,
product source, native input or dependency was changed to obtain the retry.

GitHub metadata and completed text logs were read; no artifact archives or
generated build outputs were downloaded.
The following names append the full checkpoint SHA to `qfli-git-<platform>-`:

| Platform | Artifact ID | Archive SHA256 reported by GitHub | Expiry UTC |
| --- | --- | --- | --- |
| android | 15184276756 | 916675d457278b8c6e14fff28e9e1fa57426684cf9a979caa3b53e5e1a42c08e | 2026-12-11T08:52:00Z |
| host | 15183543904 | 7a0e574614c669d26c8a8ca3d01df20a79bb9111ef67eeb6ade67c3c9034756a | 2026-12-11T08:50:15Z |
| ios | 15183354797 | 5995c120691e9c44fd722650b3d5c32916a223f56d702a651099536587763cae | 2026-12-11T08:51:46Z |
| ohos | 15183224158 | a341e0e59db8a4f5491e6b7157bcb03c5dcbdc9de28108f8386b30a6f2254ebb | 2026-12-11T08:53:21Z |

These are temporary CI archives, not immutable API-3 release assets. Archive
contents were not locally opened. The iOS example builds with `--no-codesign`
for a simulator; Android is a debug APK. Production signing, installed-device
runtime and six complete application installers are not established here.
Windows/macOS native producers and desktop plugin adapters remain absent;
Linux host FFI does not establish a packaged desktop application. App installer
ownership remains with `w65:p1` in qflistudio-next.

## Compatibility and core-last ruling

The seven tracked libraries, three locked plists, schema-2/API-3 lock, CA and
production pins remain at the approved baseline bytes. The lock still identifies
native input source `194a6c9dd70873a472e441b67875766541572372` and historical run
`44863517943`; those original API-3 artifacts expire **2026-12-05**. New CI
archives do not replace these identities. `native-v0.1.1` remains ineligible.

The 2026-11-27 core-last ruling fixes coordinated core at
`476a30acee21dc486ee2849dd8064a7be665e4d5`. This plugin has no dependency on core
and no `CORE_REF` input; do not add a circular dependency. Consumers retain the
approved pin. A later **CORE_REF bump after the final core push** is pending
consumer coordination, not a blocker for this migration. No core/app pin was
changed here.

Immutable API-3 publication/hydration, desktop support, consumer validation,
pin promotion, payload removal, six-platform packaging and signing stay in
the planning-only `11-27-native-api3-immutable-hydration` follow-up. Promotion
requires exact producer AND downstream consumer evidence before payload removal.

## Target checkpoint acknowledgement and final closing boundary

Target `w6N:p1` accepted the exact published checkpoint and portable progress,
including the coordinator's clean/parity report. It explicitly did not claim
independent verification or activate ownership. Target agents remain read-only.

After this receipt is finalized, the coordinator packages the task's progress
record and journal, reviews the resulting immutable candidate, and uses the
same exact-SHA push gate. The next publication also contains the bounded iOS
workflow diagnostics described in `ios-cloud-diagnostics.md`; it changes the
hosted workflow and needs its own exact-SHA hosted evidence.
Its exact SHA/tree and hosted result must not be invented inside that same
commit: the final orchestration receipt binds them after publication, clean
ff-only destination sync, repeated full parity, and explicit final target ACK.
Any further tracked edits require another reviewed commit/gate/sync.

The 2026-11-27 18:50 local-time ruling at
`D:/MyNewProjects/_orchestra/decisions/ci-decoupled.md` supersedes any earlier
requirement to wait for CI before synchronization or handover. The coordinator
publishes source/progress, repeats clean parity and obtains the target's exact-SHA
ACK now, then writes `status/qflistudio-git.migrated.json`; pending CI is allowed.
That receipt is distinct from `status/qflistudio-git.done.json`, which additionally
records exact-final-SHA CI evidence and the prescribed failure disposition.
The task remains in progress while the diagnostic validation is outstanding.
No pending/cancelled run is relabelled as successful.

One Pi watches CI independently. Infrastructure failures receive one failed-job
rerun; a repeated infrastructure failure requires a workflow configuration fix.
A failure demonstrated at pre-migration main is recorded as follow-up rather than
blocking migration. A regression caused by migration is fixed and gate-published
again. The old checkpoint's first iOS timeout has already received its one rerun.
The diagnostic workflow addition supplies bounded verbose evidence for further
triage; it is not yet a proven simulator fix. Future publication changes the SHA,
so parity, target ACK and migration receipt must be refreshed for that SHA.

Cleanup remains inventory only under `cleanup-procedure.md`. The D-drive source,
15 linked worktrees, private backup and all five registered WSL backing roots
remain intact. No local build/test/analyzer/install/artifact download or WSL
operation occurred.

<a id="ci-receipt-2026-12-05---run-47061514375"></a>

## CI receipt - run 47061514375

Run timestamps (UTC): **createdAt `2026-12-03T07:52:16Z` / updatedAt
`2026-12-03T09:12:41Z`**. Both the live `gh run view` response and the run
REST metadata report these values. The supplied updatedAt
`2026-12-05T04:12:41Z` is not the value returned by GitHub.

Metadata read-back date: **2026-12-05** (UTC), separate from the run timestamps.
The previous dated heading is retained only as a link anchor for `implement.md`.
Commands:

```powershell
gh run view 47061514375 --json name,headSha,status,conclusion,createdAt,updatedAt,event
gh run view 47061514375 --json jobs -q '.jobs[] | "\(.name): \(.conclusion)"'
```

- Workflow name: **Native libraries**.
- Run ID: `47061514375`.
- Event: `workflow_dispatch`.
- headSha: `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.
- Status: `completed`.
- Conclusion: `success`.
- createdAt (UTC): `2026-12-03T07:52:16Z`.
- updatedAt (UTC): `2026-12-03T09:12:41Z`.

Verbatim job conclusion list:

```text
Contract, bindings and native lock: success
Host smoke test: success
Android (3 ABIs): success
iOS (device and simulator): success
Dart analyze and tests: success
OpenHarmony (2 ABIs): success
Example Android APK: success
Example iOS simulator build and test: success
Publish release artifacts: skipped
```

Eight jobs succeeded; **Publish release artifacts** was **skipped**. This
workflow-dispatch receipt does not establish release artifact publication.
For this exact SHA, `Example Android APK: success` supersedes the earlier
Android example dependency-resolution failure; the iOS simulator example job
also reports success rather than the historical pending/cancelled result.

**This is plugin/native + Linux host evidence and not six-platform app delivery.**
Three mobile native producers and Linux host FFI do not establish six-platform
packaging, installation or runtime. Windows/macOS native producers and desktop
adapters, OHOS cloud app/runtime, signed device packages and app installers
remain follow-ups; this receipt supplies no evidence closing those gaps.

Only the Gate 2 baseline-limits checkbox in `../implement.md` is satisfied by
this receipt. The two queries above do not provide artifact names/IDs/expiry/digests.
The metadata-only artifact inventory and supersession of the older `done.json`
CI reference are recorded in [CI disposition](ci-disposition.md). Neither receipt
establishes signing evidence, downstream consumer exact-candidate validation,
push-gate verification, source/GitHub/target parity, or final ownership acknowledgement.
All other unchecked gates remain open. The historical API-3 artifact expiry
**2026-12-05** and the planning-only native-hydration follow-up are unchanged;
this successful run does not replace the locked native identities or authorize
pin promotion or payload removal. No local build, test, analyzer, dependency
installation or artifact download was performed for this receipt.
