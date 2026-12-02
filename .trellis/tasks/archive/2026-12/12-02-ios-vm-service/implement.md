# Implementation plan

## Planning gate

- [x] Receive task-creation and planning consent.
- [x] Compare failed and successful exact-SHA logs and official Flutter source.
- [x] Record evidence, scope and acceptance requirements.
- [x] Prepare design and curated implement/check context.
- [x] Present this plan for implementation review and receive approval.
- [x] Start the task with the session context and set status in_progress.

## Implementation

1. Delegate the guarded SDK helper, hosted regression tests and example-ios
   workflow integration to a trellis-implement agent. Ownership is limited to
   tool/ci/patch_flutter_ios_log_reader.py, its test file and native.yml.
2. Have a separate trellis-check agent inspect the complete patch, fail-closed
   preflight, bounded cleanup, source/SDK identity and unaffected native baseline.
   All executable validation is deferred to hosted Actions.
3. Review each Pi report. Commit each report separately. Apply only verified
   README findings; keep one separate commit per README as previously requested.
4. Record the toolchain-scope result without changing cross-app app packaging.
5. Update cloud-execution.md and docs/development.md for the actual final repair.
   Commit each completed logical change and push using Conventional Commits.
6. Open the CI repair PR. Track exact PR head/run/jobs with gh. Diagnose failures
   from logs and repair on the branch; no local builds/tests/install/analyzers.
7. After eight validation jobs pass, rerun the iOS integration job on the same
   revision once. Require readiness-before-launch trace, VM URL, remote verified
   and All tests passed on both successful validations.
8. Complete task/spec/session records, ensure PR head is still fully green after
   the final push, and merge without changing the reviewed head.
9. Fast-forward main and track the exact merged SHA through every applicable
   workflow. Main must have eight successful validation jobs. Record expected
   native-tag-only publishing skip separately.
10. Detach and move this Temp worktree to ARecyclerBin. Remove merged local/remote
    branch refs. Verify main/remote equality, clean status and zero open PRs.

## Read-only verification commands

- git status --short --branch
- git diff --check
- git diff --name-only <baseline> HEAD
- git ls-tree for protected native payload/lock/plist/CA blobs
- gh pr view <number> --json headRefOid,state,mergeStateStatus
- gh pr checks <number>
- gh run list --branch <branch> --commit <full-sha>
- gh run view <run-id> --json headSha,status,conclusion,attempt,jobs
- gh run view <run-id> --log-failed
- gh run view <run-id> --job <job-id> --log
- git branch -a
- gh pr list --state open

## Hosted-only validation

The existing host smoke workflow runs the new Python helper regression tests.
The iOS job validates the actual pinned SDK, applies the backport, rebuilds its
tool snapshot, builds the example, boots the selected simulator and executes the
unchanged complete Flutter flow. Existing contract, Dart, Android, OHOS and iOS
producer gates continue to run.

## Stop/change criteria

No merge with pending or failed applicable checks. No assertion weakening,
continue-on-error, runtime-test skip, native payload replacement or local product
execution. If evidence disproves the chosen failure mechanism, revise the design
and review that material change before implementing it.
