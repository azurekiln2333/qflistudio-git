# Native workflow pull-request and run audit

Audit date: 2026-12-02  
Repository: `azurekiln2333/qflistudio-git`  
Inspected source revision: `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` (local `HEAD`, `origin/main`, GitHub `refs/heads/main`, and run 45999798442 `headSha` all match)

Scope: planning-only source/text and GitHub API/log inspection. Only this research document is owned by the CI peer; activation, implementation, Git mutations, PR creation and merge remain with the coordinator.

## Findings

### PR trigger gap and minimal change

[`.github/workflows/native.yml`](../../../../.github/workflows/native.yml#L3) currently declares `push` for `main`, `integration/**`, and `release/**`, tags `native-v*`, and `workflow_dispatch`, but no `pull_request` event. GitHub reports no `pull_request` runs for this workflow (`gh run list --workflow native.yml --event pull_request` returned an empty list). Opening or updating a PR targeting `main` therefore does not invoke native workflow validation; branch-push checks on the existing allowed branch patterns are not PR-event validation. This missing event is the concrete CI coverage blocker.

Minimal trigger addition, preserving existing events and filters:

```yaml
  pull_request:
    branches:
      - main
```

Add this under the quoted top-level `'on':` mapping (line 3), alongside—not in place of—`push` and `workflow_dispatch`. It scopes PR validation to PRs whose base is `main` and does not change release-tag behavior. Do not add a path filter: the native workflow validates shared source, bindings, plugin and example consumers. Preserve all nine existing jobs (`host-smoke`, `dart-checks`, `android`, `ohos`, `ios`, `native-lock`, `example-android`, `example-ios`, `release`), their `needs`/conditions, and every validation/build/test step. No job removal, weakened assertion, or trigger-dependent SHA override is needed.

### Permissions and release-only write access

The workflow grants `contents: read` globally ([lines 13–14](../../../../.github/workflows/native.yml#L13)). Checkout steps set `persist-credentials: false` (e.g. lines 35–37), and CI artifact upload/download use GitHub Actions artifact actions. No PR write permission is needed for the proposed event. The release job alone declares `contents: write` at lines 492–493, and its condition at line 490 requires a `refs/tags/native-v*` ref. A PR ref (`refs/pull/<number>/merge`) does not satisfy that guard, so PR runs cannot enter the publishing job. Keep both the existing narrow permissions and the release condition unchanged.

GitHub metadata also reports `main` has no branch protection (`gh api .../branches/main/protection` returned 404, “Branch not protected”) and `gh api .../rulesets` returned `[]`. Thus the repository does not currently enforce a required-check/PR gate server-side. This is a separate process-enforcement gap if the rollout expects GitHub itself to prevent merging before CI passes; the requested workflow edit alone only makes PR checks available. No protection/ruleset mutation is authorized in this research scope.

### Artifact/SHA coupling

The producer uploads host, Android, OHOS and iOS artifacts under names containing `${{ github.sha }}` (workflow lines 62–67, 149–156, 195–202, 254–261). The Dart and example consumers download those same names using the same `${{ github.sha }}` expression in the same workflow run (lines 89–92, 338–342, 374–377). Platform collection and import steps also record `${{ github.sha }}` (lines 149, 195, 254, 347–348, 383–384). `download-artifact` has no external `run-id` or repository override, so downloads resolve against that run's artifacts. For a `pull_request` event, producer, consumers and imports all use that PR workflow run's event SHA (normally the synthetic PR merge ref SHA); therefore the artifact names and provenance remain internally coupled. No SHA/artifact change is indicated for enabling PRs.

Concurrency is grouped by `github.ref` and cancels superseded runs (lines 16–18). PR merge refs are distinct from `main`; updates to the same PR may cancel an older run, as intended. This is not a current blocker.

### Exact result for current main run

GitHub run 45999798442 is `Native libraries`, event `push`, branch `main`, head SHA `93ec9e5be0b65be25b9f54bc3c713a6b614275c6`, latest attempt **2**, overall `completed` / `success` ([run URL](https://github.com/azurekiln2333/qflistudio-git/actions/runs/45999798442)). It was created at `2026-11-27T12:34:38Z`; attempt 2 started at `2026-11-27T13:05:05Z` and the run was updated at `2026-11-27T13:16:21Z`. `gh run view ... --json ... jobs` returned this latest-attempt job snapshot (not a claim that every job was re-executed in attempt 2):

| Job | Job ID | Conclusion |
|---|---:|---|
| Host smoke test | 140522620901 | success |
| Contract, bindings and native lock | 140522620076 | success |
| Dart analyze and tests | 140522664185 | success |
| Android (3 ABIs) | 140522664561 | success |
| OpenHarmony (2 ABIs) | 140522695313 | success |
| iOS (device and simulator) | 140522691014 | success |
| Example Android APK | 140522621893 | success |
| Example iOS simulator build and test | 140522619409 | success |
| Publish release artifacts | 140522621484 | skipped (expected: run is a branch push, not a `native-v*` tag) |

There is no failed or cancelled job in the latest attempt's snapshot. The release job being skipped is expected and must not be represented as a release. Every executed job reports runner group `GitHub Actions`, with `ubuntu-24.04` or `macos-15` labels, matching the workflow's hosted runner declarations.

**Attempt history matters:** attempt **1** was `failure`, specifically Example iOS simulator build and test job [140509536595](https://github.com/azurekiln2333/qflistudio-git/actions/runs/45999798442/job/140509536595). Its integration-test step failed at `2026-11-27T12:57:12Z`. The hosted log records `Waiting for VM Service port to be available...`, followed by `flutter exceeded 720s; terminating its process group.`, `No tests ran.`, and exit code `124`. This was a simulator/debug-attachment timeout before assertions, not a native compile or assertion failure. The deadline comes from workflow lines 405–480; it must not be bypassed or converted into success. The unchanged-SHA attempt 2 passed, so the earlier timeout is a known intermittent hosted iOS issue, **not an outstanding failed check** or proof that a source fix is required.

Successful iOS job [140522619409](https://github.com/azurekiln2333/qflistudio-git/actions/runs/45999798442/job/140522619409) has direct runtime evidence: Xcode `16.4` / build `16F6`; iPhone 17 Pro simulator, iOS `26.2` / build `23C54`; Flutter `3.41.9`, Dart `3.11.5`; initialization and all `[qfli-git-flow]` stages through `stage: remote verified`; and `00:10 +1: All tests passed!` at `2026-11-27T13:15:40.7219200Z`. The fixture is the existing clone/branch/conflict/merge-commit/push flow in `example/integration_test/flow_test.dart:59–144`. This establishes that fixture's simulator execution, not signed/device-installed application coverage.

GitHub artifact metadata for this run reports the following four producer artifacts; names carry exactly the run head SHA, all are unexpired, and all list expiration `2026-12-11` (14-day retention):

| Artifact | GitHub artifact digest (archive) |
|---|---|
| `qfli-git-host-93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `sha256:1fc829883f001330ebe3bf9b54d7c94d894450808285e17937dbf9b777a82c96` |
| `qfli-git-android-93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `sha256:1bed68dbdde728b8651cc8a4831b02e5b602ec16863c3f2bb09ecadeb26c07ac` |
| `qfli-git-ohos-93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `sha256:59a2a23cf0a61f75aedca4489ba43de4466e0eb8fb71e8ad1992a721ecb5d3d5` |
| `qfli-git-ios-93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `sha256:df1a25ebddfbebdd6478c1baa7c0eecfc9452bd7f31db50b303cf41520b32d59` |

These are GitHub artifact-archive digests, not native payload SHA-256 values. The current run artifacts expire Dec 11; the cloud-execution spec's Dec 5 date refers to an earlier run/artifact set and should not be applied to this run.

## Blocker summary

1. **CI coverage blocker:** no `pull_request` trigger exists; PRs do not run this workflow. Add the minimal `pull_request.branches: [main]` trigger.
2. **Server-enforcement gap:** GitHub reports no `main` branch protection and no repository rulesets. If the acceptance requirement is a hard merge gate rather than the documented human/process rule, repository administration must separately configure required PR checks; not in this research scope.
3. **No current-main job blocker:** exact-SHA run 45999798442 attempt 2 is green for all eight validation/build jobs; the only skipped job is the expected tag-guarded publisher. Attempt 1's iOS attachment timeout is recorded above; no failing current check remains. Producer artifacts remain available through 2026-12-11.

## Read-only evidence commands

```text
git status --short --branch
git remote -v
git rev-parse HEAD origin/main
gh api repos/azurekiln2333/qflistudio-git/git/ref/heads/main
gh run list --repo azurekiln2333/qflistudio-git --workflow native.yml --event pull_request --limit 20 --json databaseId,headSha,headBranch,event,status,conclusion,createdAt,url
gh run view 45999798442 --repo azurekiln2333/qflistudio-git --json databaseId,name,workflowName,headBranch,headSha,event,status,conclusion,createdAt,startedAt,updatedAt,url,jobs
gh api repos/azurekiln2333/qflistudio-git/actions/runs/45999798442
gh api repos/azurekiln2333/qflistudio-git/actions/runs/45999798442/attempts/1
gh api repos/azurekiln2333/qflistudio-git/actions/runs/45999798442/jobs?per_page=100
gh api repos/azurekiln2333/qflistudio-git/actions/runs/45999798442/artifacts
gh run view 45999798442 --repo azurekiln2333/qflistudio-git --attempt 1 --log-failed
gh run view 45999798442 --repo azurekiln2333/qflistudio-git --job 140522619409 --log
gh api repos/azurekiln2333/qflistudio-git/branches/main/protection
gh api repos/azurekiln2333/qflistudio-git/rulesets
```

No workflow changes, local builds/tests/analyzers, dependency operations, artifact downloads, or Git/ref/PR mutations were performed. One oversized console-log spill was preserved at `E:/MyNewProjects/Temp/qflistudio-git-ci-audit-20261202/attempt-1-failed-log.txt` after the tool created it in OS Temp; no file was deleted. Recycle that Temp directory after coordinator handoff.
