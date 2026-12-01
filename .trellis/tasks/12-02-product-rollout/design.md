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
