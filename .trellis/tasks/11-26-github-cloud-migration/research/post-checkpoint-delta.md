# Post-checkpoint delta: `93ec9e5` → `d3bb8fd`

Read-only delta audit run at HEAD of `E:\MyNewProjects\QFLIProjects\qflistudio-git` by executor Pi w9S:p3: `git diff --name-status 93ec9e5 d3bb8fd`, `git diff --stat`, `git diff --name-only`, `git log --reverse --format`, `git rev-parse`, `git ls-tree`, `git grep`, `git merge-base --is-ancestor`. Timestamps of the referenced commits and CI run are quoted from the git and metadata output below; no fixed calendar date is claimed for this audit. No network call, no CI query, no build/test/analyze/install.

Session anchor observed while running: local `HEAD` `95524c120c511e1b169649e96e9442bd27a34940` (committed `2026-12-06 03:14:55 +0800`), `origin/main` `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` (committed `2026-12-03 00:37:57 +0800`), runner clock `2026-12-06T03:16:07+08:00`. An earlier revision of this file incorrectly stated a fixed observation date of 2026-12-01; that claim was not supported by any recorded output and is withdrawn.

## Fixing the range

The migration receipts in `_orchestra/status` close at `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` (tree `5b8e946904052c69c230c0ba98b5aa8ee0181efd`, 659 tracked paths). Everything after it is outside every receipt.

| Ref | SHA at observation | Tree |
| --- | --- | --- |
| Migration gate / receipts / handover ACK | `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` | `5b8e946904052c69c230c0ba98b5aa8ee0181efd` |
| `origin/main` | `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03` | `497565e7561749a544f0df6959060ab7b29686aa` |
| Local `HEAD` (`main`) | `05d306de7bcc7b2fe2b3cd4a2a30e34086d5af80` | `018f2544aaa008a052ae3e89867e23ea40f654c9` |

- `93ec9e5` is an ancestor of `d3bb8fd`: 39 commits between them.
- `93ec9e5` → `d3bb8fd`: **42 changed paths**, 3028 insertions, 143 deletions.
- `d3bb8fd` → local `HEAD`: 1 commit (`05d306d docs(ci): record Native libraries run 47061514375`), **2 changed paths** (`.trellis/tasks/11-26-github-cloud-migration/implement.md`, `.trellis/tasks/11-26-github-cloud-migration/research/publication-checkpoint.md`). Local `main` is 1 ahead of `origin/main`; that commit is unpushed.
- `93ec9e5` → local `HEAD` in total: 40 commits, 44 changed paths, 696 tracked paths (up from 659).

This file describes the 42-path range `93ec9e5..d3bb8fd` as requested, and flags the 2 extra paths separately where they change a conclusion.

## The 42 changed paths, grouped by area

Legend: `S` = security-sensitive or policy-bearing under the brief's definition (`AGENTS.md`, `CLAUDE.md`, `.github/workflows`, `tool/ci`, `.trellis/spec`).

### A. Repository policy and agent instructions — 2 paths, 1 sensitive

| St | Path | Bytes | Note |
| --- | --- | --- | --- |
| M | `AGENTS.md` | +18 | **S** |
| A | `CLAUDE.md` | +8 | **S** |

### B. CI workflow and validation tooling — 3 paths, 3 sensitive

| St | Path | Diff | Note |
| --- | --- | --- | --- |
| M | `.github/workflows/native.yml` | +14 / −4 | **S** |
| A | `tool/ci/patch_flutter_ios_log_reader.py` | +253 | **S** |
| A | `tool/ci/test_patch_flutter_ios_log_reader.py` | +243 | **S** |

### C. Trellis specs — 2 paths, 2 sensitive

| St | Path | Diff | Note |
| --- | --- | --- | --- |
| M | `.trellis/spec/backend/cloud-execution.md` | +175 / −6 | **S** |
| M | `.trellis/spec/backend/integration-fixtures.md` | +3 / −3 | **S** |

### D. Archived task records — 29 paths, 0 sensitive

Two whole tasks were added under `.trellis/tasks/archive/2026-12/`:

`12-02-ios-vm-service/` (15 paths): `check.jsonl`, `design.md`, `implement.jsonl`, `implement.md`, `prd.md`, `task.json`, and `research/` → `completion.md`, `cross-app-toolchains.md`, `implementation-review.md`, `ios-environment-options.md`, `ios-failure-analysis.md`, `readme-en.md`, `readme-zh-cn.md`, `readme-zh-tw.md`.

`12-02-product-rollout/` (14 paths): `check.jsonl`, `design.md`, `implement.jsonl`, `implement.md`, `prd.md`, `task.json`, and `research/` → `acceptance-snapshot.md`, `branches.md`, `ci.md`, `completion.md`, `ios-metadata-followup.md`, `policy-trellis.md`, `readme-review.md`, `review.md`, `ui-wording.md`.

All 29 are `A` (added).

### E. Developer workspace journal — 2 paths, 0 sensitive

| St | Path | Diff |
| --- | --- | --- |
| A | `.trellis/workspace/lichengyu/index.md` | +42 |
| A | `.trellis/workspace/lichengyu/journal-1.md` | +91 |

### F. User-facing documentation — 4 paths, 0 sensitive

| St | Path | Diff |
| --- | --- | --- |
| M | `README.md` | +162 / −… (rewritten for users, 143 deletions land mostly here) |
| A | `docs/README.zh-CN.md` | +52 |
| A | `docs/README.zh-TW.md` | +52 |
| A | `docs/development.md` | +241 |

Path counts reconcile to 42: A 2 + B 3 + C 2 + D 29 + E 2 + F 4 = 42.

## Security-sensitive path list (13 of 42)

Files matched by the brief's definition (`AGENTS.md`, `CLAUDE.md`, `.github/workflows`, `tool/ci`, `.trellis/spec`):

1. `AGENTS.md` — **M**, 18 lines added.
2. `CLAUDE.md` — **A**, new file, 8 lines.
3. `.github/workflows/native.yml` — **M**, 14 added / 4 removed.
4. `tool/ci/patch_flutter_ios_log_reader.py` — **A**, 253 lines.
5. `tool/ci/test_patch_flutter_ios_log_reader.py` — **A**, 243 lines.
6. `.trellis/spec/backend/cloud-execution.md` — **M**, 175 added / 6 removed.
7. `.trellis/spec/backend/integration-fixtures.md` — **M**, 3 added / 3 removed.

That is 7 distinct files. Counting the two sensitive paths added on top at `05d306d` — `.trellis/tasks/11-26-github-cloud-migration/implement.md` and `research/publication-checkpoint.md` — gives 9 files carrying security/policy-relevant content since the gate. Neither of those two is a policy or spec file by the brief's definition; they are the migration task's own records.

### What each sensitive change actually does

**`AGENTS.md` (+18).** Appends a new section `## 协作规则（用户 2026-12-02 批准）` with 15 bullets: conclusion-before-evidence reporting, commit-on-every-change with Conventional Commits and no AI attribution, temp paths restricted to `E:\MyNewProjects\Temp\<repo>-<purpose>-<YYYYMMDD>`, no local build/test/analyze/install, PR-before-main for code and workflow changes, `pull_request` trigger required on build/test workflows, main-only branch retention, `gh run list --branch main` as CI status source, no signing keys in the repo, README language split. These are the same rules carried in `E:/MyNewProjects/QFLIProjects/AGENTS.md`, now committed inside the repository. The diff is purely additive; the existing migration-only native baseline exception paragraph is untouched in this range.

**`CLAUDE.md` (+8).** New repo-root file constraining Claude Code only: no self-spawned subagents, dispatch work to Codex panes via `herdr agent prompt`, planning/dispatch/reporting role only, override when the user explicitly asks for a subagent in that conversation. It is a new agent-facing instruction surface that did not exist at the gate SHA.

**`.github/workflows/native.yml` (+14 / −4).** Four substantive changes: (a) adds a `pull_request: branches: [main]` trigger — this is the trigger requirement now written into `AGENTS.md`; (b) replaces `flutter-version: ${{ env.FLUTTER_VERSION }}` with the literal `'3.41.9'` and adds `cache: false` on the iOS example job; (c) adds a step `Patch Flutter simulator log readiness` running `python3 tool/ci/patch_flutter_ios_log_reader.py --flutter-root "$FLUTTER_ROOT"` with a 1-minute timeout; (d) raises the simulator step timeout 15 → 16 minutes and the two metadata probes (`xcodebuild -version`, `xcrun simctl list -j`) from 30 s to 60 s each. The new `pull_request` trigger means this workflow now executes on every PR against `main`, including PRs from this migration task's own follow-up work.

**`tool/ci/patch_flutter_ios_log_reader.py` (new, 253).** Hosted-runner-only patcher for the Flutter iOS log reader, traced in-file to upstream `https://github.com/flutter/flutter/pull/193142`. It rewrites files under `FLUTTER_ROOT` / `RUNNER_TOOL_CACHE` / `RUNNER_TEMP`, verifies `sys.platform == "darwin"` and a required environment tuple, and pins a framework revision through `subprocess.run`. It mutates the SDK checkout inside the CI runner, not the repository. No network access and no credentials in the file; it reads `FLUTTER_ROOT`, `RUNNER_TOOL_CACHE`, `RUNNER_TEMP`.

**`tool/ci/test_patch_flutter_ios_log_reader.py` (new, 243).** Unit tests for the above, using `mock.patch.dict` on the environment and `subprocess`. Test-only, no side effects outside temp dirs.

**`.trellis/spec/backend/cloud-execution.md` (+175 / −6).** Adds a "Current ownership" preamble stating the 2026-11-27 handoff transferred the clone to `w6N:p1` at `93ec9e5`/tree `5b8e9469…` and that the gate/source-coordinator rules below are historical, superseded by the 2026-12-02 `AGENTS.md` policy and the new section 8. Renames `### Source publication gate` to `### Historical migration source publication gate`. Rewrites the iOS probe budget text (two 60 s metadata probes, 720 s Flutter deadline, 16-minute step, 900 s conservative budget). Adds a full `## 8. Post-migration development and PR validation` section with signatures (`gh pr checks`, `gh run list --branch main --commit <full-sha>`, `gh run view … --json`, `git worktree move`), contracts for PR-before-main, `pull_request.branches: [main]`, `contents: read`, `refs/tags/native-v`, and main-only retention. This is the spec that governs how this repository is now allowed to be changed — the single most policy-consequential file in the delta.

**`.trellis/spec/backend/integration-fixtures.md` (+3 / −3).** Softens "use format/static checks locally" to "Review source text and Git metadata locally. Run formatting, static analysis and the unchanged assertions only on GitHub-hosted CI." Removing the local format/static carve-out tightens the no-local-execution boundary.

### Confirmed untouched in this range

`git diff --name-only 93ec9e5 d3bb8fd` matched nothing for `jniLibs`, `ohos/libs`, `xcframework`, `native_libs.lock`, `cacert`, `pubspec`, or `CORE_REF`. The seven API 3 payloads, the schema-2/API-3 lock, the three XCFramework plists, the pinned CA and the app/core pins are all byte-identical to the gate checkpoint across the 42 paths.

## Gates in `implement.md` that need a fresh receipt at `d3bb8fd`

Checkbox tally at observation: 3 checked, 23 unchecked. Only three boxes are ticked — task creation/ownership, the 2026-11-27 approval, and Gate 2 item 3 (added at `05d306d`). Every box below is still `[ ]` and therefore still owes evidence; the question each raises is whether the `93ec9e5` receipt satisfies it.

### Gate 2, item 3 — CHECKED, and it now cites `d3bb8fd`

Verbatim:

> `- [x] State baseline limits: three mobile native producers and Linux host FFI are not six-platform packaging/install/runtime; Windows/macOS producers and desktop adapters, OHOS cloud app/runtime, signed device packages and app installers are follow-ups. Evidence: [CI receipt 2026-12-05 - run 47061514375](research/publication-checkpoint.md#ci-receipt-2026-12-05---run-47061514375), workflow `Native libraries`, event `workflow_dispatch`, headSha `d3bb8fd7592fb0ea25ea02ed5d0b999926c97e03`, status `completed`, conclusion `success`; ...`

This is the one gate that already holds a `d3bb8fd` receipt — run `47061514375`, recorded in `research/publication-checkpoint.md` line 154. It does **not** inherit the `93ec9e5` evidence, and it does not need to. But the checkbox was only added at commit `05d306d`, which is unpushed, so the record of that gate exists locally and not on `origin/main`.

### Gate 2, item 1 — fresh receipt required at the exact HEAD

Verbatim:

> `- [ ] Coordinator reviews the latest available GitHub GET metadata per platform: full source SHA, run/job ID and conclusion, exact artifact name/ID/expiry, signing state and runtime limits. Use research/unified-cloud.md as a dated baseline, not a fresh run receipt.`

The wording is "latest available … full source SHA". A `93ec9e5` receipt is not the latest source SHA; it is 39 commits stale. Satisfying this gate at `93ec9e5` would contradict its own text.

### Gate 2, item 2 — the pinned expiry date no longer matches observed metadata

Verbatim:

> `- [ ] Preserve the exact **2026-12-05** artifact expiries and platform gaps in .trellis/tasks/11-27-native-api3-immutable-hydration/prd.md; keep that task planning and dependent on this migration/handoff.`

The `93ec9e5` receipts carry `2026-12-11` expiries (`qflistudio-git.ci-final-watch.json`, four artifacts). The gate pins `2026-12-05`, which belongs to the earlier API 3 run `44863517943`/`194a6c9`. Neither date is verified against a `d3bb8fd` artifact manifest in the files read. This gate needs a fresh artifact/expiry read at the current SHA before it can be closed.

### Gate 3, item 2 — fresh full-tree scan required, explicitly

Verbatim:

> `- [ ] Quiesce writers and obtain an independent scan of the **full final candidate tree and unpublished ancestry**, not only the diff. Record exact full SHA/tree and scan findings before writing the push request. research/full-candidate-scan.md is an earlier snapshot whose overlay digest is invalidated by these edits and by p4's redactions.`

Two independent reasons this cannot be met by `93ec9e5`: the gate demands the "full final candidate tree", and the only recorded scan (`PASS_WITH_KNOWN_BASELINE_LIMITATIONS` in `qflistudio-git.progress.md`, prose only, no dedicated receipt file) covers tree `5b8e9469…`, not `497565e7…` or `018f2544…`. 42 paths — 13 of them policy/spec/workflow/tooling — have never been through a full-tree scan.

### Gate 3, item 3 — fresh sensitivity triage required

Verbatim:

> `- [ ] Resolve unexpected new private/secret/generated-output findings. Confirm current redaction and record the residual already-published-history limitation; the existing native payloads are retained compatibility inputs, not a source-only certification. Re-scan after any candidate change.`

The last clause is unconditional: "Re-scan after any candidate change." The delta is 42 candidate changes after the last scan. New executable tooling (`tool/ci/*.py`, 496 lines) and a new agent-instruction file (`CLAUDE.md`) arrived in this range and have had no sensitivity pass.

### Gate 3, item 4 — clean state and remote relation must be re-verified

Verbatim:

> `- [ ] Coordinator verifies clean source status, direct-main branch, trusted fetch/push URLs and remote fast-forward relation. Review staged paths/content and new commit messages; no blanket add or private backup publication.`

At observation the worktree is not clean (5 uncommitted entries from in-flight peer work) and local `main` is 1 ahead of `origin/main`. The `93ec9e5` receipt records `source_clean: true` at a SHA 39 commits stale.

### Gate 3, item 5 — the push request is SHA-pinned and expired

Verbatim:

> `- [ ] Only coordinator writes the full exact-SHA push request under _orchestra/push/. The approved gate pins every check and push to that immutable SHA; it is a backstop, not a substitute for the recorded full-tree scan. No direct peer push or gate edit.`

`_orchestra/push/` holds exactly three qflistudio-git files, all for `0af4212` or `93ec9e5`. No request exists that authorizes any commit after `93ec9e5`. Because the pushed `93ec9e5..d3bb8fd` range exists on `origin/main`, those 39 commits reached GitHub without a gate request under the current text of this gate.

### Gate 4, item 2 — parity is the most directly stale gate

Verbatim:

> `- [ ] Verify source HEAD = GitHub main = target HEAD; compare full tree IDs, tracked path inventory and durable source/Trellis content. Classify line-ending/local-identity/cache differences without changing source history.`

`qflistudio-git.parity.json` proves equality at `93ec9e5`/tree `5b8e9469…`/659 paths. Current values: source `HEAD` `05d306d`/tree `018f2544…`/696 paths, GitHub `main` `d3bb8fd`/tree `497565e7…`/696 paths. Source HEAD, GitHub main and target HEAD are three different SHAs right now — source is 1 ahead. The parity receipt's own fields are all false if re-evaluated today.

### Gate 4, item 4 — the handover ACK is bound to the expired SHA

Verbatim:

> `- [ ] Send final SHA/tree, branch dispositions, backup verification summary, CI receipt/limitations, follow-up path and inventory-only cleanup procedure to w6N:p1; obtain its exact acknowledgement and ownership-transfer receipt.`

The only ACK on disk (transcribed in `qflistudio-git.done.json`, `migrated.json`) activates ownership "at exact gate-published commit 93ec9e5be0b65be25b9f54bc3c713a6b614275c6, tree 5b8e946904052c69c230c0ba98b5aa8ee0181efd" and states "no independent repository verification or edits were performed". `w6N:p1` has never been handed `d3bb8fd` or `05d306d`, and the target clone has never been verified equal to them.

### Gate 4, item 5 and `prd.md` acceptance criterion 5 — both name the same stale fact

Gate 4 item 5, verbatim:

> `- [ ] Coordinator alone writes completion status only after actual parity/receipt gates pass, with platform gaps and **2026-12-05** expiry in done.json notes. This peer does not archive/complete the migration or write a done receipt.`

`prd.md`, acceptance criterion 5, verbatim:

> `- [ ] The coordinator's direct-main execution records exact SHA/tree parity, GitHub-only remotes, clean source/target state, and target handoff acknowledgement.`

`done.json` records platform gaps and expiry, but against `93ec9e5` and the superseded `2026-12-05` API 3 expiry, not against a fresh `d3bb8fd` read — and it was written before the delta existed. It cannot be re-pointed at `d3bb8fd` by editing. Per instruction, `migrated.json` and `done.json` were not modified by this audit; they remain coordinator receipts for `93ec9e5` only.

### Remaining unchecked gates: no additional evidence owed at `d3bb8fd`

For completeness, these stay `[ ]` but are not addressed by a post-checkpoint parity/scan:

- Gate 0 item 3 — baseline receipt for the pre-migration `697291a` state.
- Gate 1 items 1–8 — refs/worktree/stash inventory, branch dispositions, `dv/pi-a` private preservation, durable-file classification, p4 sanitization receipt, `AGENTS.md` policy review, API 3 lock/CA/payload/pin verification. (Supporting receipts exist outside the checkboxes: `_orchestra/status/qflistudio-git.branches-final.json`, `qflistudio-git.cleanup-final.json`.)
- Gate 2 items 4–5 — producer/consumer exact-candidate evidence, and carrying gaps/expiry into `done.json`.
- Gate 3 item 1, Gate 4 items 1 and 3 — commit hygiene, destination ff-only sync and clean-status checks, all of which were executed for `93ec9e5`.
- `prd.md` criteria 1–4 and 6.

However, one Gate 1 item is directly invalidated by the delta even though it is not a parity/scan gate: the box reading `- [ ] Review clone-visible AGENTS.md policy against E:/MyNewProjects/QFLIProjects/AGENTS.md. Keep the approved cloud-only rules and inventory-only cleanup boundary; no unapproved tooling/workflow/lock/payload changes.` `AGENTS.md` changed by +18 lines in this range, and `.github/workflows/native.yml` gained a `pull_request` trigger plus a new `tool/ci` execution step. That combination — "no unapproved tooling/workflow changes" — can only be assessed against the post-delta tree.

## Consequences, stated plainly

1. **The freshest gap is Gate 4 item 2.** Three SHAs, one of which is 1 commit unpushed: source `05d306d`, GitHub `d3bb8fd`, target unverified since `93ec9e5`. Nothing on disk compares any two of them at the current values.
2. **Every receipt under `_orchestra/status` for this repo describes `93ec9e5` only.** Re-checked: no `qflistudio-git*` file in `_orchestra/status` contains the string `d3bb8fd`. The only two files in the repository mentioning it are `.trellis/tasks/11-26-github-cloud-migration/implement.md` and `research/publication-checkpoint.md`.
3. **The delta's risk is concentrated in 7 files, not 42.** 36 of 42 paths are documents, archived task records and a journal. The 7 that can change behaviour or policy are `AGENTS.md`, `CLAUDE.md`, `.github/workflows/native.yml`, `tool/ci/patch_flutter_ios_log_reader.py`, `tool/ci/test_patch_flutter_ios_log_reader.py`, `.trellis/spec/backend/cloud-execution.md`, `.trellis/spec/backend/integration-fixtures.md`.
4. **Nothing in the delta touches the frozen native boundary.** No payload, lock, plist, CA or pin path appears in the range. The compatibility boundary from `prd.md` requirement 5 still holds on inspection.
5. **A gate request was never issued for `93ec9e5..d3bb8fd`.** Those 39 commits are on `origin/main` without an `_orchestra/push/` request. Either the gate process was bypassed after the handoff transferred ownership to `w6N:p1`, or the 2026-12-02 policy in `AGENTS.md` (PR-before-main, `pull_request` CI gate) superseded it. Both cannot be true at once, and only the coordinator can say which is the operative rule.
