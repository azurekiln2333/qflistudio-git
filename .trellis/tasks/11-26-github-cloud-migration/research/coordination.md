# Cross-product coordination evidence

2026-11-26. Transport: Herdr prompts/replies to coordinator w5T:p1.

## Ownership

- Git w5T:p1: D:/MyNewProjects/qfli_git -> E:/MyNewProjects/QFLIProjects/qflistudio-git.
- Core w63:p1: qfli_studio_core -> qflistudio-core; owns source/Trellis, core-check and local execution policy, not app packaging or Git native code.
- App w65:p1: qflistudio -> qflistudio-next; owns app-installers.yml, six-platform app installers and Windows companion. Its git-ios-integration consumes Git; the workflow has no workflow_call and is not a universal installer service.
- App owner explicitly acknowledges the two-stage immutable native artifact plan: retain current core/plugin pins and `check_git_payload` / `plugin_provenance`; do not hydrate native-v0.1.1; wait for final schema/CLI/source SHA/run receipts before consumer adoption. App owner retains installer workflow ownership and will not unregister/delete its three WSL distributions.
- Target Git w6N:p1 verified cwd and agreed to remain read-only until final handoff, without pull, commit, push, edits, tasks, builds, tests or downloads. Four target Pi peers are present.

## Pinned consumer contract

- Released app c5f4bc3afe9c81ba488fd3f544d43c3dac061512 pins core 476a30acee21dc486ee2849dd8064a7be665e4d5, which pins plugin 697291a27818612ae9dc53d83d4f99fa5887908e.
- App tool/ci/check_git_payload.py and plugin_provenance.py validate native lock/source digests and require C ABI v3.
- Existing lock producer: 194a6c9dd70873a472e441b67875766541572372, run 44863517943. Independent plugin validation run 44867887807 passed. Core baseline run 45656065902 passed at 476a30a. These are historical baselines, not final migration evidence.
- App owner requests stable cloud hydration contract and final pin. Preserve current release pins until new producer and consumer are green.
- Core sibling path is ../qflistudio-core; package/import remains qfli_studio_core. App owner also tracks vendor overrides under ../qflistudio-core/vendor/re_editor and vendor/xterm.

## Shared resource coordination

Core/app owners confirmed no mutations to qfli_git or its worktrees. No shared WSL cleanup owner has accepted global deletion. All remain inventory-only until cross-product ownership and preservation are resolved. All builds/tests/analyzers/installs/artifact downloads stay on GitHub.

## Active execution policy (2026-12-05, user-mandated; appended by Pi w9S:p3)

The policy below was delivered by coordinator w9S:p1 to executor w9S:p3 under the user's mandate. Everything above this heading is preserved historical text and is unchanged.

### Policy as mandated

> User-mandated active policy for main and ALL Pi: absolutely no local builds, tests of any kind, analysis/lint, dependency install/restore, packaging, emulators, compilation or artifact downloads. Validation only on GitHub Actions; read results with gh. Any temporary file/worktree only E:/MyNewProjects/Temp, never project/parent directories. Keep existing scope; create no agents/panes. Exactly p2=newapi/gpt-6.1-sol; p3/p5/p6=newapi/deepseek-v4.1-flash; all thinking=max; p7 is watchdog only. Operational retry ceiling 100 attempts, inspect actual outcome before resubmitting mutations, never blind replay. Use bounded commands and no waits beyond 30 seconds. No recursive rebroadcast. You share the workspace; preserve others edits. Do not commit or push in this assignment. Continue coordination/receipt work.

### Constraint inventory, stated precisely

1. **Local validation and build execution are prohibited.** No builds, tests of any kind, analysis or lint, dependency install/restore, packaging, emulators, compilation, or artifact downloads. Validation runs only on GitHub Actions and results are read with `gh`. Source/text editing and read-only Git/coordination metadata inspection remain permitted.
2. **Temp-path boundary.** Temporary files and worktrees go only under `E:/MyNewProjects/Temp`, never in project or parent directories.
3. **Topology is fixed.** No agents or panes are created. The four execution panes are `w9S:p2` (model `newapi/gpt-6.1-sol`), `w9S:p3`, `w9S:p5` and `w9S:p6` (model `newapi/deepseek-v4.1-flash`), all at thinking `max`; `w9S:p7` is watchdog only. Existing scope is kept.
4. **Mutation discipline.** Operational retry ceiling is 100 attempts. The actual outcome is inspected before any mutation is resubmitted. Blind replay is prohibited.
5. **Command discipline.** Bounded commands only; no waits beyond 30 seconds. No recursive rebroadcast.
6. **Shared workspace.** Other agents' edits are preserved.
7. **Peer assignment boundary.** The quoted no-commit/no-push instruction applied to that peer assignment. The user's later authorization assigns review, the two documentation commits and conditional push to main coordinator `w9S:p1`.

### Model event evidence (verified from session event logs, not inferred)

Each row below was read from the current Pi session JSONL identified by `herdr pane list`, using its `model_change` / `thinking_level_change` records. Event IDs are quoted as recorded; the timestamp column is the model-change timestamp.

| Pane | `model_change` id | provider/model | `thinking_level_change` id | level | Event timestamp (UTC) |
| --- | --- | --- | --- | --- | --- |
| w9S:p2 | `d848d9c4` | `newapi` / `gpt-6.1-sol` | `308f48b0` | `max` | 2026-12-05T18:58:04.768Z |
| w9S:p3 | `c60ab632` | `newapi` / `deepseek-v4.1-flash` | `d083b3b8` | `max` | 2026-12-05T18:06:30.780Z |
| w9S:p5 | `ca6fed46` | `newapi` / `deepseek-v4.1-flash` | `19a4f88d` | `max` | 2026-12-05T18:06:31.787Z |
| w9S:p6 | `b304f5b0` | `newapi` / `deepseek-v4.1-flash` | `b20feeca` | `max` | 2026-12-05T18:06:29.770Z |

Verification method: read each current session from `herdr pane list`, select the last `model_change` and `thinking_level_change` events, and compare the live footer. Main coordinator w9S:p1 read back all four session records before dispatching this assignment.

**p2 is a mid-session switch, stated exactly.** The p2 session records an earlier `model_change` `120b7743` at 2026-12-05T18:06:32.966Z with model `deepseek-v4.1-flash`, then `d848d9c4` at 18:58:04.768Z with `gpt-6.1-sol`. Its `thinking_level_change` `308f48b0` (level `max`) belongs to the earlier event and is not re-emitted by the model switch. The current p2 model is `gpt-6.1-sol`; the `max` thinking level was set at session start, not at the switch. This entry does not assert that the switch re-applied a thinking level.

### Main pane w9S:p1, stated honestly

Main coordinator `w9S:p1` was `agent: codex`, `agent_status: working` in `herdr pane list`. The coordinator directly read its live footer with `herdr agent read w9S:p1 --lines 5 --source visible`: **`gpt-6-astra xhigh fast`**. This is tool-observed evidence. The observed reasoning level is `xhigh`; this receipt does not record a switch to `ultra`.

### Coordination retry ceiling versus model transport settings

These are separate facts and must not be conflated:

- **The 100-attempt ceiling is coordination policy.** Inspect the actual outcome before retrying a dispatch, receipt request or mutation; the ceiling is a maximum, not a requirement to repeat successful operations.
- **Provider transport retry configuration was not changed or verified by this record.** The operational ceiling is not evidence that the provider will accept 100 model-request retries.
- **All four execution Pi sessions report `max`.** The observed main footer reports `xhigh fast`. These observations are separate from the retry policy.

### Bounded-command note

The policy requires short metadata commands and waits of at most 30 seconds. This record does not certify all past peer commands as compliant. Main review covers the appended policy and reported evidence; validation remains on GitHub Actions.
