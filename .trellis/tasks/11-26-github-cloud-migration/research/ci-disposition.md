# CI disposition - Native libraries run 47061514375

Metadata read back on **2026-12-05 (UTC)**. No local build, test, analyzer,
dependency installation, artifact download or archive inspection was performed.

## Receipt verdict at d3bb8fd

**PASS for the hosted plugin/native + Linux host checks at exact source SHA
`d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`; not six-platform app delivery and
not release publication evidence.**

| Run metadata | Value |
| --- | --- |
| Workflow | Native libraries |
| Run ID / attempt | `47061514375` / `1` |
| Event | `workflow_dispatch` |
| headSha | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` |
| Status / conclusion | `completed` / `success` |
| createdAt (UTC) | `2026-12-03T07:52:16Z` |
| updatedAt (UTC) | `2026-12-03T09:12:41Z` |

Both `gh run view` and the run REST GET return the timestamps above. The supplied
updatedAt `2026-12-05T04:12:41Z` differs from the verified GitHub value;
**2026-12-05 is the metadata read-back date**, not this run's updatedAt date.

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

Eight jobs succeeded. **Publish release artifacts was skipped**, so this run
provides **no publication evidence**. A successful workflow conclusion and
retained CI archives do not establish that release assets were published.
The skipped job is not counted as a successful publication step.

Three mobile native producers, Linux host FFI and example checks do not establish
six-platform packaging, installation, signed device runtime or app delivery.
Windows/macOS native producers and desktop adapters, OHOS cloud app/runtime,
signed device packages and app installers remain follow-ups. This receipt does
not authorize native pin promotion, locked-payload replacement or removal.

## Artifact inventory and expiry (metadata only)

The requested command `gh run view 47061514375 --json artifacts` failed with
`Unknown JSON field: "artifacts"`. This CLI does not expose that field.
The four records below come from the GitHub Actions artifacts REST endpoint via
`gh api` GET instead; no artifact archive was downloaded. Each record reports
`workflow_run.id = 47061514375` and
`workflow_run.head_sha = d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`.

| Artifact name | Artifact ID | expires_at (UTC) | expired |
| --- | --- | --- | --- |
| `qfli-git-ios-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `15701112510` | `2026-12-17T08:48:52Z` | `false` |
| `qfli-git-ohos-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `15698501691` | `2026-12-17T08:11:35Z` | `false` |
| `qfli-git-android-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `15698453297` | `2026-12-17T08:11:05Z` | `false` |
| `qfli-git-host-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `15697673360` | `2026-12-17T08:02:48Z` | `false` |

GitHub-reported digests, not locally calculated or archive-verified:

| Artifact ID | digest |
| --- | --- |
| `15701112510` | `sha256:0a693abb2ebfda0b293c798ece92bb22eaa4b443b2987cea50a2fdb64498174c` |
| `15698501691` | `sha256:23b9569a5361e94a273322d38f0431d13bac5bc8f554fb4953c12c86b28efb65` |
| `15698453297` | `sha256:1f0f85c1c981e4d33bd0f501c4b42a60849978b1e26c370ffc42c413f7534672` |
| `15697673360` | `sha256:688b7de1f693e5759f749732cb3471033a00b1332e424f720f288f1332c8379c` |

These expiring CI archives are not immutable release assets. Their December 17
expiry dates do not replace the historical **2026-12-05** API-3 artifact expiry
or change the locked native identities.

## Supersession of the historical done.json CI reference

The existing coordinator receipt at
`D:/MyNewProjects/_orchestra/status/qflistudio-git.done.json` records
`github_main` and `target_head` as
`93ec9e5be0b65be25b9f54bc3c713a6b614275c6`. Its `ci` entry cites **Native
libraries run `45999798442`, attempt `2`, conclusion `success`** at that older
checkpoint, with release publication skipped.

**Run `47061514375` at `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` supersedes
the done.json CI reference to run `45999798442` at
`93ec9e5be0b65be25b9f54bc3c713a6b614275c6` as the latest exact-SHA evidence.**
The live exact-SHA workflow listing contains run `47061514375` (`success`,
created `2026-12-03T07:52:16Z`) followed by run `46927404795` (`cancelled`,
created `2026-12-02T16:38:07Z`).

Supersession applies to the CI evidence reference, not to the historical
checkpoint's preservation, push-gate, parity or ownership receipts. The external
`done.json` is unchanged. This evidence covers `d3bb8fd`, not later
documentation commits, and does not establish new source/GitHub/target parity or
a new final handoff. No additional `implement.md` gates are checked here.

## Metadata commands

```powershell
gh run view 47061514375 --json name,headSha,status,conclusion,createdAt,updatedAt,event
gh run view 47061514375 --json jobs -q '.jobs[] | "\(.name): \(.conclusion)"'
# Unsupported by this CLI: gh run view 47061514375 --json artifacts
gh api repos/azurekiln2333/qflistudio-git/actions/runs/47061514375 --jq '{id,name,event,head_sha,status,conclusion,created_at,updated_at,run_started_at,run_attempt}'
gh api --paginate repos/azurekiln2333/qflistudio-git/actions/runs/47061514375/artifacts --jq '{total_count,artifacts: [.artifacts[] | {id,name,created_at,updated_at,expires_at,expired,digest,workflow_run}]}'
gh run list --workflow native.yml --commit d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 --limit 10 --json databaseId,headSha,status,conclusion,createdAt,updatedAt,event,workflowName
```

## Artifacts (metadata only, not downloaded)

The artifact list is **not empty: four artifacts**. The requested command
`gh run view 47061514375 --json artifacts -q '.artifacts[] | "\(.name) id=\(.id) size=\(.size_in_bytes) expires=\(.expires_at)"'`
returned `Unknown JSON field: "artifacts"`. The metadata-only fallback was:

```powershell
gh api repos/azurekiln2333/qflistudio-git/actions/runs/47061514375/artifacts -q '.artifacts[] | "\(.name) id=\(.id) expires=\(.expires_at)"'
```

Verbatim fallback output:

```text
qfli-git-ios-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 id=15701112510 expires=2026-12-17T08:48:52Z
qfli-git-ohos-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 id=15698501691 expires=2026-12-17T08:11:35Z
qfli-git-android-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 id=15698453297 expires=2026-12-17T08:11:05Z
qfli-git-host-d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03 id=15697673360 expires=2026-12-17T08:02:48Z
```

No artifact was downloaded. This retained CI artifact inventory does not change
the skipped release-publication verdict above.

## Final state - run 47559209427

**Verified completed-run verdict.** `gh run view 47559209427 --json status,conclusion,jobs`
returns `status: completed`, `conclusion: success`, eight `success` jobs, one
`skipped` job and zero `failure`/pending jobs. The earlier observation of this
section stopped while `Example iOS simulator build and test` was `in_progress`;
that job has since completed successfully, so no queue or in-progress wording
below is retained.

- Workflow: **Native libraries**; run `47559209427`, attempt `1`.
- Event/branch: `push` / `main`.
- Exact head SHA: `33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`.
- Exact tree: `2e8bf26b1171369ddabd6e17ea9bf8510c3ea05c`, verified through GitHub commit metadata.
- Run status/conclusion: `completed` / `success`.
- Created at: `2026-12-05T19:22:18Z`.

| Job | Job ID | Status | Conclusion |
| --- | --- | --- | --- |
| Host smoke test | `145796304737` | completed | success |
| Contract, bindings and native lock | `145796305182` | completed | success |
| iOS (device and simulator) | `145796692824` | completed | success |
| Android (3 ABIs) | `145796692826` | completed | success |
| Dart analyze and tests | `145796692836` | completed | success |
| OpenHarmony (2 ABIs) | `145796692883` | completed | success |
| Example Android APK | `145797701738` | completed | success |
| Example iOS simulator build and test | `145798579751` | completed | success |
| Publish release artifacts | `145798581762` | completed | skipped |

Eight validation jobs succeeded at this exact SHA. `Publish release artifacts`
was `skipped`, which is the expected `refs/tags/native-v` guard on a `push` to
`main`; it is not release-publication evidence, and this receipt does not
establish a signed app or six-platform delivery. The historical successful run
at `d3bb8fd` above remains a distinct exact-SHA receipt; its result cannot be
transferred to `33170bb`, and this result cannot be transferred to any later SHA.

### Artifacts for run 47559209427 (metadata only)

The artifact GET at `2026-12-05T19:36:33Z` returned four records, all
`expired: false`, each bound to run `47559209427` and the exact head SHA above.
Names are `qfli-git-<platform>-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`.

| Platform | Artifact ID | Size (bytes) | Expiry (UTC) |
| --- | --- | --- | --- |
| android | `15950055094` | 5226940 | `2026-12-19T19:26:44Z` |
| host | `15949386520` | 1952086 | `2026-12-19T19:23:27Z` |
| ohos | `15949217426` | 4270234 | `2026-12-19T19:26:44Z` |
| ios | `15948887983` | 5007185 | `2026-12-19T19:29:44Z` |

### Watch and confirmation boundaries

Run checks started at UTC `19:36:33`, `19:37:49`, `19:40:05`, and `19:41:05`
on 2026-12-05: no more than one check per 60 seconds, and 4 minutes 32 seconds
from first to last observation, within the ten-minute limit. All shell commands
were bounded to at most 30 seconds; no individual sleep exceeded 20 seconds.
No rerun, cancellation, dispatch, artifact download or local product execution
was performed.

The publication-owner question and the preparation-time job/artifact snapshot
are held, **not sent**, in [publication-request.md](publication-request.md).
Owner confirmation of the intended published state remains outstanding. Neither
file was committed or pushed by this assignment; p6 or p1 owns the commit.

Metadata sources: `gh run view 47559209427 --repo azurekiln2333/qflistudio-git
--json databaseId,headSha,status,conclusion,updatedAt,jobs`,
`gh api repos/azurekiln2333/qflistudio-git/actions/runs/47559209427/artifacts`,
and `gh api repos/azurekiln2333/qflistudio-git/git/commits/33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`.

## Final state - run 47564438047

**Verified completed-run verdict: `cancelled`, not success.** Captured with
`gh run view 47564438047 --json databaseId,headSha,event,status,conclusion,createdAt,updatedAt,jobs`.
No job failed, but two example-app jobs were cancelled, so the attempt is not a
validation receipt for this commit.

- Workflow: **Native libraries**; run `47564438047`, attempt `1`.
- Event/branch: `push` / `main`.
- Exact head SHA: `bc6599ef7e60c354e22438a326dc532e10090703`.
- Created at: `2026-12-05T20:16:35Z`; updated/completed at `2026-12-05T20:29:20Z`.
- Run status/conclusion: `completed` / `cancelled`.
- Job counts: 9 total, 6 `success`, 2 `cancelled`, 1 `skipped`, 0 `failure`.

| Job | Job ID | Status | Conclusion | Started (UTC) | Completed (UTC) |
| --- | --- | --- | --- | --- | --- |
| Host smoke test | `145812896434` | completed | success | 20:17:14 | 20:17:51 |
| Contract, bindings and native lock | `145812896866` | completed | success | 20:17:53 | 20:18:03 |
| Android (3 ABIs) | `145813263687` | completed | success | 20:18:31 | 20:20:19 |
| iOS (device and simulator) | `145813263698` | completed | success | 20:19:57 | 20:21:53 |
| Dart analyze and tests | `145813263719` | completed | success | 20:20:49 | 20:22:30 |
| OpenHarmony (2 ABIs) | `145813263725` | completed | success | 20:20:06 | 20:22:30 |
| Example Android APK | `145814028958` | completed | **cancelled** | 20:21:42 | 20:26:17 |
| Example iOS simulator build and test | `145814523844` | completed | **cancelled** | 20:21:58 | 20:29:20 |
| Publish release artifacts | `145814724169` | completed | skipped | 20:22:30 | 20:22:30 |

`gh run view 47564438047 --log-failed` returned no output and exit `0`: a cancelled
run produces no failure log, so there is no error line to record. No workflow or
product change was made.

Two consecutive tip runs are cancelled rather than green: `47563902158` at
`1e18703` (2 success, 7 cancelled) and `47564438047` at `bc6599e` (6 success,
2 cancelled, 1 skipped). The only green tip run in this sequence remains
`47562712243` at `c9a1123` (`completed` / `success`, 8 jobs success, release
skipped). Each cancel coincides with a newer push superseding the run: `1e18703`
by `bc6599e`, and `bc6599e` by `dd5c99d` (run `47565375939`). The cancellation
cause is therefore supersession by the next push, not a check failure. This
receipt does not claim `bc6599e` or `1e18703` passed validation; their newest
attempts were cancelled before the example-app jobs finished.
