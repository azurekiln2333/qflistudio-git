# Cloud execution and publication

**Current ownership:** the 2026-11-27 final handoff transferred the target clone
to `w6N:p1` at commit `93ec9e5be0b65be25b9f54bc3c713a6b614275c6`, tree
`5b8e946904052c69c230c0ba98b5aa8ee0181efd`. The migration gate/source-coordinator
rules below describe that historical operation. For subsequent development,
the user-approved 2026-12-02 policy in AGENTS.md and section 8 below governs
target commits, PRs, pushes and branch closure. Hosted-only execution and the
native baseline protections continue to apply.

## 1. Scope / Trigger

Applies to migration publication/handoff, `.github/workflows/native.yml` and native
producer/consumer boundaries. These infrastructure boundaries need concrete
contracts. The approved 2026-11-27 decision defers native redesign to
[11-27-native-api3-immutable-hydration](../../tasks/11-27-native-api3-immutable-hydration/prd.md).
This spec implements no guard, CI change or new hydration CLI.

The verbatim parent policy is outside the managed block in
[AGENTS.md](../../../AGENTS.md). Local work is source/text edits, Git/API metadata
and small durable reports only. Builds, tests, benchmarks, analyzers/formatters,
restores/installs, SDKs, emulators, compilation and artifact hydration/downloads run
**only on GitHub-hosted runners**, never local/self-hosted machines or WSL. Older
fixture/local-static-check instructions do not override this ban; keep artifacts,
releases and caches on GitHub.

## 2. Signatures

Read-only metadata commands (not product validation):

```text
git --no-optional-locks -C <clone> status --porcelain --untracked-files=all
git -C <clone> remote -v
git -C <clone> rev-parse HEAD "HEAD^{tree}"
git -C <clone> ls-tree -r --name-only <full-sha>
git -C <source> ls-remote origin refs/heads/main
gh run view <run-id> --repo azurekiln2333/qflistudio-git --json headSha,conclusion,jobs,url
gh api repos/azurekiln2333/qflistudio-git/actions/runs/<run-id>/artifacts
```

Existing native CLI, **cloud only**, as defined in `tool/import_artifacts.py`
and `tool/ci/check_native_install.py`:

```text
python3 tool/import_artifacts.py --artifact <dir> [--artifact <dir> ...] --commit <40-hex> --run <https-run-url> [--repo-root <root>] --contract tool/ci/native_contract.json
python3 tool/import_artifacts.py --release <tag> [--platform <android|ohos|ios> ...] [--repo-root <root>] --contract tool/ci/native_contract.json
python3 tool/ci/check_native_install.py --repo-root . --contract tool/ci/native_contract.json
```

The importer installs payloads **and rewrites the lock**; it is not read-only
hydration. Directory imports require full commit and HTTPS provenance; the release
path does not enforce `--commit`. Optional auth uses `GITHUB_TOKEN`, then `GH_TOKEN`;
never persist tokens. `QFLI_GIT_LIBRARY` selects the same-run host test library, not
a desktop distribution. No environment variable waives the local execution ban.

## 3. Contracts

### Historical migration source publication gate

Only coordinator `w5T:p1` approves commits, requests publication and records
progress/status; peers never commit, push, dispatch CI or perform unsupervised
repository mutations. After the coordinator supplies an exact gate receipt, a
named source Pi may perform only the coordinator-controlled target
`git pull --ff-only` and parity check. External gate:
`D:/MyNewProjects/_orchestra/orchestrate.py:gate(path)`. Request only after
preserving work, committing reviewed files and recording an independent
**full candidate-tree** forbidden-file/secret/privacy scan, including unchanged
paths and extensionless binaries:

```json
{"repo":"qflistudio-git","commit":"<full 40-character HEAD SHA>","allow":[{"path":"<exact repository-relative path>","reason":"<reviewed justification>"}]}
```

Request: `D:/MyNewProjects/_orchestra/push/qflistudio-git.json`; use `allow: []`
when none is needed. Result: sibling `qflistudio-git.result.json`; normal fields
are `repo`, `commit`, `remote`, `remote_main_before`, `ok`, `problems`, `warnings`,
`allowed`, and `push_rc`/`push_output` when attempted; early errors may omit fields.
The orchestrator adds `checked_at`. Require `ok == true`, exact requested/result
SHA equality and matching remote main.

The gate checks main/clean status, fast-forward ancestry, new-history attribution,
changed paths/new blobs and added-line secret patterns. Checks and its internal
`git push <remote> <sha>:refs/heads/main` use one resolved object. Supply the full
SHA even though the parser accepts a prefix. It is **only a backstop**, not a
full-tree privacy audit. Never waive real secrets or hard-forbidden outputs;
soft path/size exceptions require exact paths/reasons. No-op PASS proves neither
a new commit nor a CI run. Never bypass the gate with direct push.

### Preservation, privacy and target parity

- Preserve every local branch/worktree; record a disposition per local/remote
  branch. Never merge `dv/pi-a` or publish sensitive ancestry/device data. Coordinator
  preserves private history/evidence under
  `D:/MyNewProjects/_migration-backup/qflistudio-git-20261127/`, verifies preservation
  and publishes only reviewed sanitized findings on clean main ancestry.
- Preserve portable tasks/specs/research/journals/workflow/instructions, native
  source/helpers and durable sibling handoff/briefs/tools/spike source. Ignored
  scratch can be source. Use migration `research/` inventories; never bulk-stage
  caches, private documents/screenshots/device logs, credentials or Trellis
  identity/runtime/session state.
- Cleanup is **inventory only**: record resolved path, owner, size/provenance and
  preservation decision; delete nothing. Keep old source, worktrees, sibling stores
  and all five registered WSL distributions/backing roots intact.
- Source `D:/MyNewProjects/qfli_git` reaches target
  `E:/MyNewProjects/QFLIProjects/qflistudio-git` **through GitHub**, not folder copies.
  Both fetch/push URLs must be solely
  `https://github.com/azurekiln2333/qflistudio-git.git`. Target peers stay read-only;
  source-coordinator-controlled `pull --ff-only` requires a clean/nondivergent target.
- Handoff requires source HEAD = GitHub main = target HEAD, equal tree IDs/tracked
  inventories, matching durable source/Trellis content and empty porcelain status
  in both clones. Exclude Git internals, identity/runtime/caches from content parity,
  not durable progress. `w6N:p1` must acknowledge exact SHA/tree before ownership
  transfers. Later durable receipts require publication/sync/parity again; never
  reset/clean the target to manufacture parity.

### Current native baseline versus deferred publication

Keep `native_libs.lock.json` byte-for-byte: `schemaVersion: 2`, `apiVersion: 3`,
29 `requiredExports`, `source.commit: 194a6c9dd70873a472e441b67875766541572372`,
`source.run` ending `/44863517943`, `source.release: null`,
`contractSha256: d12d803c7ec7fc6d6ccb3d3abbb705b9748452da1873de86a699e37459c4486a`.
Its ten `files` records (`path`, `platform`, `abi`, `bytes`, `sha256`) cover the
seven baseline payloads explicitly listed in AGENTS.md plus three XCFramework
plists. Preserve those bytes, the pinned CA and app/core pins; this narrowly scoped
exception permits no new binary imports or local hydration. Android has three
ABIs, OHOS two, iOS device/simulator slices; Linux host FFI is not desktop packaging.

Current workflow uploads `qfli-git-{host,android,ohos,ios}-<github.sha>` with 14-day
retention. Historical API-3 artifacts expire **2026-12-05**; they are not durable
releases. `native-v0.1.1` predates API 3 and cannot hydrate current bindings. Record
run ID, exact SHA, per-job conclusion, artifact name/expiry, checksum/provenance and
signing/runtime limits in Trellis; app installers belong to `w65:p1`.

Immutable API-3 release assets, non-lock-rewriting cloud hydration, desktop
adapters, payload removal, pin promotion and six-platform completion are deferred.
Future promotion needs successful exact-candidate producer **and consumer** checks,
all required platforms/ABIs, contract/export/hash/license verification and immutable
assets before changing pins/removing payloads. Current `release` uses `!cancelled()`,
only mobile `needs`, download-all and `--clobber`; it does **not** enforce that future
contract. Do not claim this spec fixes it or that skipped/unsigned/simulator-only
jobs establish signed installable applications or installed-device runtime.

## 4. Validation & Error Matrix

| Condition | Boundary behavior / required action |
|---|---|
| Local build/test/analyze/install/download/WSL proposed | Refuse; route validation to hosted Actions, not a local smoke check. |
| Gate unreadable/unknown repo, dirty/non-main/divergent source, forbidden path/secret or unapproved soft exception | Gate `ok: false` with `problems`; stop publication, preserve work, coordinator reviews a new candidate/request. |
| Full-tree privacy finding, even if unchanged or gate says PASS | Block publication; preserve privately/sanitize without merging sensitive ancestry. |
| Import missing/malformed commit/run, bad contract/archive/hash or unavailable artifact | Existing importer prints `import_artifacts: <error>` and returns 1; never use it as a migration workaround. CLI usage errors return 2. |
| Locked file/API/export/CA mismatch | Install checker prints `check_native_install: <error>`, returns 1; success is `PASS qfli_git native API ...`. Do not weaken hashes or skip the gate. |
| Failed/skipped job, expired artifact or missing signing | Record the actual limitation; no six-platform/native-publication acceptance claim. |
| Dirty/divergent target or SHA/tree/content mismatch | Stop sync/handoff; no reset, deletion, ownership transfer or false clean report. |

## 5. Good / Base / Bad Cases

- **Good:** full-tree-reviewed source-only changes, unchanged baseline payloads,
  exact-SHA gate receipt, honest cloud evidence and verified three-way parity/ack.
- **Base:** candidate already equals remote main; no-op gate PASS is recorded as
  such, existing CI retains its original SHA/date and deferred work remains open.
- **Bad:** merge private device history, add binaries via `allow`, substitute the
  old release, run local checks, or equate a simulator/native success with six
  signed installers. These remain blocked regardless of a superficial green gate.

## 6. Verification / Tests Required

These are assertion points, **not claims of tests run**. No local product test,
analyzer, build or dependency command is permitted.

- Source/text review: exact ordinal string comparison of the full parent policy
  inside AGENTS.md and unchanged managed block; backend index link resolves.
- Pre-publication metadata review: independent entire-tree privacy/output scan,
  seven payload/lock/plist/CA baseline blob equality, every ref's disposition,
  private backup preservation receipt and no unintended new files.
- Hosted Actions only: inspect `headSha` and every required job result; retain run,
  artifact/expiry, checksum and signing limits. Future producer/consumer regression
  cases must reject wrong SHA/API/ABI/hash, missing platform and partial hydration;
  assert consumer hydration never changes the lock and failed checks cannot publish.
- Handoff metadata review: exact source/remote/target SHA/tree, durable inventories,
  both clean statuses, GitHub-only fetch/push URLs and destination acknowledgement.

## 7. Wrong vs Correct

### Migration receipt and CI disposition

Under the 2026-11-27 `ci-decoupled.md` ruling, publish and verify clean three-way
parity plus the exact-SHA target ACK without waiting for running CI. Record this
as `migrated.json`, with actual pending run IDs. `done.json` adds exact-final-SHA
CI evidence and disposition: retry infrastructure failure once, repair workflow
configuration after repeat failure, defer a failure evidenced at pre-migration
main, and fix migration-caused regressions before final completion. A pending,
skipped or cancelled job is never a success claim. Refresh parity and ACK whenever
the publication SHA changes. Retain core coordination pin `476a30a` until the
separately coordinated post-core update; this plugin itself has no core dependency.

For prolonged hosted iOS tests, the integration step logs Xcode and the selected
runtime with two required 60-second metadata probes, streams verbose Flutter
output, and enforces a 720-second Flutter command deadline inside a 16-minute
step. With at most 20 seconds of cleanup per command, the conservative budget is
900 seconds, leaving 60 seconds for startup and annotations. The annotation wrapper preserves nonzero
status; bounded process-group cleanup does not turn timeout into success. Review
and run such code only on hosted runners. A completed Xcode build alone does not
establish simulator installation, launch, attachment or test execution.

**Wrong:** run `python3 tool/ci/check_native_install.py` locally, import
`native-v0.1.1` to make it pass, then push directly or call a no-op gate PASS CI.

**Correct:** leave baseline bytes/pins intact; review source and Git metadata
locally, use hosted Actions for executable checks, record actual exact-SHA results,
and let the coordinator request the SHA-pinned publication gate after the independent
full-tree scan. Keep unresolved native/signing work explicitly deferred.

## 8. Post-migration development and PR validation

### Scope / Trigger

Applies to development after the acknowledged target handoff. The December 2
rollout adds PR validation to the existing native workflow without changing its
builds, assertions, artifact identities or native baseline.

### Signatures

```text
gh pr checks <number>
gh run list --branch main --commit <full-sha>
gh run view <run-id> --json headSha,status,conclusion,jobs,url
gh run view <run-id> --log-failed
git -C <temp-worktree> switch --detach
git worktree move <temp-worktree> <ARecyclerBin-destination>
```

### Contracts

- Code/workflow changes are committed on a branch, pushed and opened as a PR.
  Merge only after all applicable PR workflows succeed. Documentation/Trellis-only
  changes may push directly to main. Inspect status and stage only owned files.
- Native CI includes `pull_request.branches: [main]`. Producer/consumer artifacts
  use the same run's `github.sha`, including the PR merge SHA. Keep `contents: read`
  and the release job's `refs/tags/native-v` guard; PRs do not publish releases.
- Keep only main after integration. Archive obsolete divergent tips with verified
  remote `archive/<branch>` tags before removing their branch refs. Never publish
  private historical ancestry. Already-merged refs need no archive tag.
- Temporary files/copies/worktrees belong under the approved Temp directory.
  After validation and integration into main, detach and move linked worktrees to ARecyclerBin before
  deleting their branch refs. Do not delete files or move outside-Temp worktrees.

### Validation and error matrix

| Observation | Action |
|---|---|
| PR run fails | Inspect failed logs, repair on the branch, obtain successful PR CI. |
| Main run is queued/running | Keep tracking its exact SHA; completion is pending. |
| Tag publisher skipped on main/PR | Record the expected release guard, not a release success. |
| Old ref is divergent | Preserve reviewed public history with a verified archive tag or complete via PR. |
| Temp worktree has uncommitted work | Preserve it; review and integrate before recycling. |

### Good / Base / Bad cases

- Good: a minimal trigger PR passes eight existing validation jobs before merge.
- Base: a docs-only main push passes the same native workflow without a release.
- Bad: merge pending PR CI, disable an assertion, or delete a worktree's files.

### Required verification

Review exact diff and protected native blob equality as Git metadata. Hosted
Actions executes the existing checks. Verify PR workflow event, same-run artifact
consumption, all applicable job conclusions, final main SHA and empty open PR list.
The final pane receipt records the final record-commit run without recursively
creating another commit just to name its own CI run.

### Wrong vs correct

Wrong: use local linters or the completed migration's source ownership as the
current development process. Correct: edit source locally, push each reviewed
logical commit, validate on hosted Actions and merge code/workflow PRs only green.

## 9. Hosted Flutter simulator log readiness

### Scope / Trigger

Use this temporary backport only in `example-ios` with Flutter 3.41.9. Repeated
VM Service discovery failures launched the app before the unified-log reader was
ready. Flutter PR 193142, commit `c3ed85ef987759ee54a6bce275490cde2a238dc1`,
adds a readiness barrier. The helper adapts those edits to this SDK's older
`DeviceLogReader`; it does not change the engine, application or native payloads.
Remove the helper and its workflow integration when a selected supported SDK
contains the fix and passes the same full hosted validation.

### Signatures

```sh
# GitHub-hosted example-ios only, before the first Flutter build:
python3 tool/ci/patch_flutter_ios_log_reader.py --flutter-root "$FLUTTER_ROOT"
```

The host-smoke job runs `tool/ci/test_patch_flutter_ios_log_reader.py` through
its existing Python unittest discovery. Neither command runs on a local machine.

### Contracts

- Mutation requires macOS, `GITHUB_ACTIONS=true`,
  `RUNNER_ENVIRONMENT=github-hosted` and `RUNNER_OS=macOS`. The explicit SDK path
  must match `FLUTTER_ROOT` and resolve inside `RUNNER_TOOL_CACHE`.
  `RUNNER_TEMP` must be an existing writable directory outside the SDK.
- Require framework revision `00b0c91f06209d9e4a41f71b7a512d6eb3b9c694` and
  SHA-256 `0ee46405f3d6e1533192e0df28b5da222648ed66272b554e98d7cebb1db539e8`
  for `packages/flutter_tools/lib/src/ios/simulators.dart`. Validate all six
  unique source anchors and cache paths before mutation; no fuzzy patching.
- Accept a repeated application only when reversing the complete patch recovers
  the exact original bytes. Preserve a cache rebuilt after that initial patch.
- Keep the example-ios SDK setup's `cache: false`. A fresh hosted job starts with
  the original SDK; helper ordering then guarantees postimages follow cache
  invalidation. Enabling cross-job SDK caching requires a new provenance review.
- On first application, move `flutter_tools.snapshot` and `flutter_tools.stamp`
  into a unique directory under `RUNNER_TEMP` before writing the patched source.
  Flutter then rebuilds its tool snapshot. Source modification alone is not
  enough: Flutter's tool cache uses a revision-based key.
- Subscribe to protocol discovery, await this listener's readiness, then launch
  the app. The first stdout line completes readiness. Process exit also completes
  the wait so existing failure handling can run. Capture the listener's completer
  so an older process cannot satisfy a newer listener's wait.
- Keep the upstream 30-second warning, the outer 720-second command deadline,
  two 60-second metadata probes, bounded process cleanup and 16-minute step.
  A log-stream exit trace is distinct from a successful readiness trace.
- Keep global Flutter `3.41.x` for other jobs. All eight validation jobs and every
  existing integration assertion remain required; publishing stays tag-only.

### Validation & Error Matrix

| Observation | Required behavior |
|---|---|
| Wrong environment, SDK revision, source bytes or anchor count | Return nonzero before source/cache mutation. |
| Invalid SDK/cache path or unusable preservation directory | Fail preflight; do not apply a partial source transform. |
| Exact original source | Preserve the old tool cache, apply all edits, log source identity. |
| Exact recognized postimage | Return success without applying the edits twice. |
| Stream emits its first stdout line | Emit `stream ready: first stdout line`, complete this listener's wait. |
| Log process exits before readiness | Emit `log process exited before readiness`; retain downstream launch/discovery failure behavior. |
| Discovery remains stalled | Existing deadline returns 124 after bounded cleanup; never label it a test pass. |

Helper failures emit `::error title=flutter-ios-log-reader::...` and return 1;
invalid CLI usage returns 2. No SDK download or network lookup occurs in the helper.

### Good / Base / Bad Cases

- Good: exact hosted SDK, rebuilt tool, stdout readiness before launch, VM URL,
  `remote verified` and `All tests passed` in the complete flow.
- Base: a second helper invocation recognizes its exact postimage and retains
  the tool snapshot already rebuilt from that source.
- Bad: call the helper locally, broaden version matching, treat process exit as
  proof of a ready stream, or increase the test deadline to hide lost logs.

### Tests Required

Hosted Python tests cover original/postimage transforms, missing/duplicate
anchors, malformed source, rejected environment/revision/path without mutation,
cache preservation and repeated invocation. They check the inserted ordering and
captured completer; the actual hosted iOS run compiles and exercises Dart behavior.

Before merge, require eight PR validation jobs and a second successful iOS run on
the same revision. Inspect traces for stdout readiness before `simctl launch`,
VM Service discovery and every flow assertion. Then require the exact merged main
revision's workflows to succeed. Repeated success is evidence of this repair;
it is not a claim that hosted infrastructure cannot fail.

### Wrong vs Correct

Wrong: change `simulators.dart` while keeping the original cached tool snapshot,
or assume a newer stable version contains the upstream fix without checking it.
Correct: verify exact source identity, preserve/invalidate the old cache, apply
the bounded backport and inspect complete hosted launch/test evidence.

## 10. Hosted validation and evidence

### Scope / Trigger

Applies to every validation claim made about this repository. The rule set lives in
AGENTS.md and binds all agents and panes:

| Rule | AGENTS.md |
|---|---|
| No local builds, tests, benchmarks, emulators or native compilation | line 28 |
| No dependency/SDK install or restore | line 29 |
| No artifact, installer, SDK or cache downloads into the workspace | line 30 |
| No Flutter/Dart/Gradle/CMake/Ninja/Xcode/Hvigor or output-generating package-manager commands | line 31 |
| Local work is source, text and Git metadata only | line 32 |
| Validation runs through GitHub Actions; results read via API or logs | line 33 |
| Artifacts stay on GitHub; record source revision, run IDs, job conclusions, checksums and signing limitations in Trellis | line 34 |
| No local builds/analysis/installs; `gh` is the read path | line 57 |
| Fix to green CI before reporting | line 58 |
| No signing keys in this repository; formal signing only in `qflistudio-release`; CI produces unsigned or debug-signed packages | line 59 |
| Code/workflow changes go through a PR that is green before merge; docs/Trellis-only may push to main | line 60 |
| Build and test workflows must carry `pull_request` | line 61 |
| CI status is read with `gh run list --branch main`; every workflow on the latest main commit must be `success` | line 63 |
| Build/test/CI/signing/acceptance records belong in docs/development.md | line 65 |

The ban is absolute for this repository. `agent`-scoped convenience, a fast
local smoke check, or a partially cached toolchain does not create an exception.

### Signatures

Permitted reads. All are metadata reads; none execute product code:

```text
gh run list --branch main [--commit <full-sha>] [--limit <n>]
gh run view <run-id> --repo azurekiln2333/qflistudio-git --json headSha,status,conclusion,jobs,url,event,workflowName
gh run view <run-id> --repo azurekiln2333/qflistudio-git --log-failed
gh api repos/azurekiln2333/qflistudio-git/actions/runs/<run-id>/artifacts
gh api repos/azurekiln2333/qflistudio-git/git/ref/heads/main -q .object.sha
gh pr checks <number>
git --no-optional-locks -C <clone> status --porcelain --untracked-files=all
git -C <clone> rev-parse HEAD "HEAD^{tree}"
git -C <clone> rev-list --left-right --count origin/main...HEAD
```

Forbidden in this workspace and every pane working in it:

```text
flutter build | flutter test | flutter analyze | flutter pub get
dart analyze | dart test | dart pub get
gradle | ./gradlew | cmake | ninja | xcodebuild | hvigorw | node-gyp
python3 tool/ci/check_native_install.py | python3 tool/import_artifacts.py
gh run download | actions/checkout-style artifact fetches | gh release download
```

The two `tool/` commands in that list are cloud-only: section 2 permits them on a
GitHub-hosted runner, and the matrix at line 147 routes a local invocation to refusal.
Running the whole workflow locally via any runner emulator is likewise refused.

### Contracts

- **Triggering is not validating.** A run exists to produce evidence; a run that is
  `queued`, `in_progress`, `cancelled` or has any job not `success` proves nothing.
  Report the exact observed state.
- **Cite the SHA the run actually used.** Read `headSha` from `gh run view` and quote
  it. A green run at an ancestor is not a green run at the tip.
- **Enumerate jobs.** Every job in `jobs[]` must be accounted for by name. A `skipped`
  job is recorded as skipped, never folded into "all green".
- **Artifacts stay on GitHub.** Read names, IDs and `expires_at` through the API.
  Never download them into the repository, the workspace or a parent directory.
- **Records land in two places.** Human-facing acceptance/build/CI/signing record
  goes to [docs/development.md](../../../docs/development.md). Durable per-task
  evidence `—` run ID, exact SHA, per-job conclusion, artifact name/id/expiry,
  checksum, signing limitations `—` goes into the owning `.trellis/tasks/<task>/research/`
  file. This extends section 3 line 131 and section 6 line 176.
- **Signing has one owner.** No pane in this repository signs anything. Formal
  signing is `qflistudio-release` only (AGENTS.md line 59). Anything produced here
  is unsigned or debug-signed and must be described that way.

### Validation and error matrix

| Observation | Required action |
|---|---|
| Run `queued`/`in_progress` | Report pending with the current job breakdown; claim no result. |
| Job `skipped` (for example `Publish release artifacts` off a `native-v*` tag) | Record as skipped by design; no release claim. |
| Job `failure` | Read `--log-failed`, repair on a branch, re-run on hosted CI. Never reproduce locally. |
| Head SHA ≠ the commit being reported | Ignore the result for that commit; find or trigger the run for the exact SHA. |
| Artifact expired or absent | Record the expiry; the evidence is gone and must be regenerated, not reconstructed. |
| Someone proposes a local build/test to "save a CI cycle" | Refuse, cite AGENTS.md lines 28\u201333. |
| Someone proposes signing here | Refuse; route to `qflistudio-release` (line 59). |

### Good / Base / Bad cases

- **Good:** cite run ID, exact `headSha`, per-job conclusions and artifact expiries
  read through `gh`, with the unsigned/debug signing limitation stated.
- **Base:** no run exists yet for the tip `—` say so, name the SHA that lacks
  evidence, and leave the claim open.
- **Bad:** "CI is green" from a queued run, a run at an ancestor SHA, an unlabelled
  skipped release job, a locally reproduced test, or a signed-installer claim.

### Required verification

Before any completion or acceptance claim: `gh run view <run-id> --json
headSha,status,conclusion,jobs` shows the exact commit and every job `success`
except those explicitly `skipped` by design; `gh api .../actions/runs/<run-id>/artifacts`
returns the expected names with unexpired `expires_at`; the record exists in
`docs/development.md` and in the owning task's `research/` file; and no step in the
process executed product code locally.

### Wrong vs correct

**Wrong:** "Tests pass" after reading a stale run or a queued run, downloading an
artifact to inspect it locally, or calling an unsigned CI archive a signed release.

**Correct:** read the run metadata with `gh`, quote run ID plus exact SHA plus job
conclusions, record expiries and the signing limitation in Trellis and
`docs/development.md`, and leave the claim open until the hosted evidence exists.
