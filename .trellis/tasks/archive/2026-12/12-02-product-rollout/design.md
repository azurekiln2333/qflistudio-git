# Design

Native CI currently has push/workflow_dispatch triggers. Add pull_request for main
while preserving jobs, artifact identity and tag-only release behavior. Retain
read-only CI permissions except the existing guarded release job.

Parallel Pi streams own policy/Trellis, UI text, workflow/CI and branch research.
The coordinator serializes commits/pushes. Documentation may land directly on
main. Workflow/code changes use a Temp worktree/branch and green PR before merge;
recycle the detached worktree afterwards.

Classify branches using fresh refs, ancestry and git cherry. Archive obsolete
divergent tips rather than widening the task into unrelated features. Preserved
old source clones are outside cleanup scope.

Update the cloud-execution spec to distinguish historical migration ownership/gate
from the transferred target ownership and newer approved PR/push policy. Retain
historical receipts and the native baseline contract.

Rollback is a reviewed revert through the PR route for code/workflows. No history
rewrite, reset/clean, native payload replacement or file deletion.

## Hosted iOS metadata timeout repair

The first PR candidate exposed repeated hosted metadata startup timeouts before
any test assertion: simctl in PR attempt 2, then xcodebuild in PR attempt 3 and
the latest main run. Extend both metadata deadlines from 30 to 60 seconds and
the enclosing integration step from 15 to 16 minutes. Keep Flutter's 720-second
deadline, required metadata parsing and selected-UDID match, process-group
termination, bounded cleanup, error propagation and all test assertions intact.
The conservative budget is 2 * (60 + 20) + (720 + 20) = 900 seconds, leaving
60 seconds within the 960-second step for startup and annotations. The overall
example job remains limited to 60 minutes. Validate this repair on the same PR
before merge; the increased metadata budget is not itself a successful test.
