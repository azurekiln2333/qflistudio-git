# Hosted iOS metadata follow-up

On 2026-12-02, the PR validation run 46728535035 for
`d730a544cd63d9ce26bed820620a8cfe4755c748` completed seven validation jobs
successfully. The tag-only publisher was skipped as intended. The iOS example
remains the merge gate.

| Run / attempt | Failed job | Observed failure before assertions |
|---|---|---|
| 46728535035 / 1 | iOS producer | Hosted runner was not acquired; annotation reports macOS ARM64 capacity constraints |
| 46728535035 / 2 | 143143757921 | Build and boot succeeded; `xcrun simctl list -j` exceeded its 30-second metadata deadline, exit 124 |
| 46728535035 / 3 | 143152435390 | `xcodebuild -version` started at 02:00:30.995Z and exceeded 30 seconds at 02:01:02.507Z, exit 124 |
| 46787173579 / 1 | 143141609937 | Main SHA `b62fc2eacd798422fa21eaae1e35475b17f70fd8`; `xcodebuild -version` exceeded its 30-second metadata deadline, exit 124 |

These failures occur before the selected-simulator record and Flutter flow-test
startup. They are distinct from the historical 720-second VM-service wait in
run 45999798442 attempt 1, whose unchanged-SHA rerun passed all flow assertions.

The first response was a failed-job rerun with no source change. After the same
metadata deadline also failed on main and PR attempt 3, Pi p4 prepared a bounded
workflow repair in the existing PR worktree. Both metadata probes receive 60
seconds and the enclosing step receives 16 minutes. Flutter remains at 720
seconds. Required JSON parsing, selected-UDID validation, exit 124, process-group
cleanup and every product assertion remain unchanged. The task design records
the conservative 900-second command/cleanup budget and 60-second outer margin.
Pi p3 independently reviews the change; hosted CI must validate the new commit.

All evidence was read through gh job/run metadata and text logs. No local build,
test, analyzer, install, native import or artifact download was performed.
Intermittent local socket-address exhaustion also affected gh and Pi requests;
it was treated as a networking error, not a model rate limit. No action was
taken to close or restart Weixin.
