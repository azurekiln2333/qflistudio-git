# Migration evidence index

## Current authority

The user approved execution on 2026-11-27. The operative `prd.md`, `design.md`,
`implement.md` and `task.json` describe the narrowed migration. Earlier research
is retained as historical evidence, including its then-current blockers and
unperformed proposals; those proposals are not instructions to execute today.

- Preserve portable source and Trellis progress, publish reviewed text through
  the exact-SHA push gate, synchronize the E-drive clone, and hand off through
  Herdr. Local builds, tests, analyzers, dependencies and artifact downloads are
  prohibited.
- Retain all branches and worktrees. Do not merge `dv/pi-a` or rewrite history.
  `branches-disposition.md` records the disposition of every audited branch.
- Retain the seven existing native libraries, three framework plists, API-3
  lock and consumer pins unchanged. New native releases, hydration, desktop
  implementation and payload removal belong to the planning-only task
  `11-27-native-api3-immutable-hydration`.
- Cleanup is inventory only. All five registered WSL distributions and backing
  roots are unconditionally outside this task, including after final handoff.

## Receipts and boundaries

`publication-checkpoint.md` records the published migration identity, exact gate,
clean three-way parity, hosted job/artifact metadata, target checkpoint acceptance,
the core-last ruling and the final closing protocol. Its explicit observed CI
state takes precedence over the earlier baseline reports. It is not final
ownership activation or an immutable native-release contract.

The user-approved `ci-decoupled.md` ruling of 2026-11-27 separates clean
publication/parity/handoff (`migrated.json`) from final CI evidence (`done.json`).
Pending CI does not block the former. `ios-cloud-diagnostics.md` records the
bounded workflow change after the checkpoint's prolonged simulator runs; it
does not claim a diagnosed product defect or a hosted validation pass.

`preservation-receipt.md` and `preservation/` describe portable historical
material and private exact-copy backups. `privacy-disposition.md` records
current-report redaction; old published Git history is not privacy-clean.
`dv-pi-a-sanitized.md` preserves the useful cancellation finding without merging
its sensitive original ancestry. `cleanup-procedure.md` defines the old-directory
retention and future cleanup boundary.

`full-candidate-scan.md` is the first scan at baseline `697291a`, before the
approved edits; its overlay digest is not a final publication receipt. A new
full-candidate review must bind the complete reviewed tree before gate submission.
The gate's incremental scan is a backstop, not a replacement for that review.

`unified-cloud.md`, `ci.md` and `hygiene.md` contain baseline cloud identities and
limitations. Their runs predate migration. Post-publication evidence must name
the exact migration SHA and run; an old green run is not a new validation pass.
An iOS simulator result, desktop CLI fallback or unsigned debug build does not
establish six signed application installers or six native runtime successes.

## Target ownership

On 2026-11-27 target Codex `w6N:p1` explicitly authorized the source coordinator
to perform a clean ff-only sync after verified gate publication. Target agents
remain read-only during that sync. Ownership starts only with the explicit final
full-SHA/tree handoff and the target's receipt. No target build or test is allowed.

Final exact-SHA parity, cloud results and handoff receipts are recorded by the
coordinator. Any subsequent tracked edit requires another commit, gate publication,
sync and updated handoff. A final self-referential commit hash is recorded in the
external orchestration receipt rather than guessed inside the commit itself.
