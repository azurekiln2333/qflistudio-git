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
