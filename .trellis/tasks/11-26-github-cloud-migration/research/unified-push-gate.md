# Unified push-gate audit — planning only

Snapshot: 2026-11-27. Owner: research peer for w5T:p1. **Do not submit a gate request yet.**
Only this report was written. No orchestrator execution/import, gate invocation, Git mutation, build/test/analyzer, installation, artifact download, WSL operation or agent spawning occurred.
Evidence reused: `hygiene.md`, `branches.md`, `ci.md`, `coordination.md`, `planning-review.md`, `design.md`, plus read-only Git metadata and the GitHub main-ref API.
Gate source inspected as text: `D:/MyNewProjects/_orchestra/orchestrate.py`; policy: `qfli-unified-migration.md`.
This is static review, not an executed gate/preflight or complete privacy audit. Stop scope: no further exploration after coordinator request.

## Current state and concrete blockers

- Source main: `95cb99b538422de18e9a6dca906791f67294452e`; tree `8d6f8f0decddb230c3798fd924da3c212f7d9448`.
- Published GitHub main and cached `origin/main`: `697291a27818612ae9dc53d83d4f99fa5887908e`; tree `6770986e10d5865eb2dec187c1bc577697a409b6`.
- Source is an ancestor, **11 commits behind / no new commits**; pushing current source cannot fast-forward published main.
- Normal status listed 12 untracked migration-task files before this report; the shared count can change. Gate requires empty `status --porcelain --untracked-files=all`.
- Observed origin fetch/push URLs both target `https://github.com/azurekiln2333/qflistudio-git.git`. Other fetch/push URLs were not observed.
- Main ancestry's 11 published-ahead commit messages were inspected; no attribution trailer appeared in that output. This does NOT audit all candidate branch messages, private content or cryptographic signatures.
- Existing branch audit identifies five unique documentation commits (`dv/pi-a`, four `xc/pi-*`), with device identifiers/screenshots requiring publication review; original ancestry must not be merged blindly.

## Actual gate scope: incremental, not whole tree

1. `github_remote()` selects the first push remote whose URL regex matches the intended GitHub owner/repository. It does not enforce exclusive remotes, all push URLs, fetch URL equality or an anchored trusted URL scheme/host.
2. `gate()` checks branch main, requested commit, normal status, then **runs fetch itself**. Submitting is an execution request, not a harmless preflight.
3. If cached remote main exists, it must be ancestor of HEAD. Fetch failure is not itself appended as a problem; stale tracking refs can be used.
4. Commit/object range is `HEAD --not --remotes=<selected-remote>`: everything already reachable from ANY tracking branch for that remote is excluded, not merely main.
5. Path scope unions nonmerge range-history `log --diff-filter=ACMRT --name-only` and final `diff --diff-filter=ACMRT <remote>/main HEAD`.
6. Therefore unchanged published-main files are normally unscanned; newly reachable historical paths can block even if deleted again before final HEAD. Deletion alone is excluded. Merge-only changes rely on final diff coverage.
7. If remote main cannot be resolved, path scope additionally becomes the full HEAD tree; no missing-main error is required. This fallback is NOT a general whole-tree audit.
8. Blob sizes cover newly reachable objects in the range, including historical blobs absent from the final tree. Already remote-reachable blobs are excluded.
9. Secrets cover added text in nonmerge range-history patches plus final remote-main-to-HEAD diff, not all current files, binary contents, commit messages or complete ancestry.
10. Commits already reachable from another remote branch but not main can be excluded from message/object history review; final diff only recovers their surviving content.
11. Several Git return codes and secret-scanner process exit status are ignored. Command failure/partial output is not consistently fail-closed.

## Hard blocks and policy discrepancies

- `HARD_EXT`: `.apk .aab .hap .ipa .dmg .msi .msix .msixbundle .appx .exe .dll .so .dylib .a .lib .o .obj .pdb .class .jks .keystore .pfx .mobileprovision` (case-insensitive).
- `HARD_DIR`: root `build/`; any `.dart_tool/ .gradle/ .cxx/ node_modules/ Pods/ .hvigor/ oh_modules/ CMakeFiles/ .pub-cache/` (case-sensitive regex).
- `HARD_NAME`: any `pubspec_overrides.yaml`, `local.properties`, `key.properties`, `.env`; filenames matching `luajava[^/]*\.(zip|jar|aar)$` (case-insensitive). This is not every archive anywhere under a luajava directory.
- Every newly reachable blob **over 20 MiB** blocks regardless of allow. Over 5 through 20 MiB needs allow; exactly 5 MiB has no size-only requirement.
- Hard path/size blocks cannot be waived. `.p12 .cer .p7b` have no extension-only block, but size/secret rules still apply; absence of blocking is not permission to publish signing material.
- Soft extensions are broader than directive prose: archives include `.tgz .xz .rar`; documents include `.doc .xls .ppt` as well as OOXML/PDF. Gradle wrapper JAR suffix is exempt from extension-only review, not size/secrets.
- Soft directories match only `/(build|target|out|dist)/`: nested output paths match; root `target/`, `out/`, `dist/` do not. Root build is hard-blocked separately.
- `.trellis` images need allow. Renaming binaries to extensionless paths or hiding archives in unmatched locations is not an acceptable policy workaround.

## Source versus published native payloads

All seven paths are ordinary tracked blobs, not LFS pointers. `git ls-tree -r -l` confirms each exists in BOTH trees, with different binary blobs; three generated XCFramework plists are unchanged.

| Tracked path | Source bytes | Published-main bytes | Gate interpretation if unchanged from published main |
| --- | ---: | ---: | --- |
| `android/src/main/jniLibs/arm64-v8a/libqfli_git.so` | 1,792,184 | 1,819,248 | Omitted by incremental path scope |
| `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so` | 1,314,556 | 1,333,740 | Omitted |
| `android/src/main/jniLibs/x86_64/libqfli_git.so` | 1,879,120 | 1,906,112 | Omitted |
| `ohos/libs/arm64-v8a/libqfli_git.so` | 2,133,776 | 2,166,616 | Omitted |
| `ohos/libs/x86_64/libqfli_git.so` | 1,914,728 | 1,944,568 | Omitted |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | 1,554,456 | 1,587,768 | Extensionless; no path/size-only block even if changed |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | 3,237,704 | 3,271,144 | Same extensionless gap |

- Five `.so` paths are unwaivable hard blocks **when within the scanned path set**, even if intentional. Already published, untouched payloads are not automatically blocked. API v3 published payloads total 14,029,196 bytes.
- Advancing source to published main without changing its payloads does not newly publish those binaries; final diff excludes them. This observation is not authorization to advance or push.
- Adding/changing a `.so` in a new unpublished nonmerge commit and deleting it in a later commit can still block through history scanning. Do not create temporary binary-import commits as rollout steps.
- Whole-tree source-only policy still requires explicit inventory/removal; a successful incremental gate cannot certify it. Generated plists and extensionless Mach-O files require semantic review.

## Preservation design and rollout ordering

- `hygiene.md` and design deliberately preserve payloads until durable producer/consumer hydration works; keep native source/helpers, templates/licenses, CA asset, lock/API/contract checks and distinct Trellis/history records.
- Published lock is schema 2/API 3, source `194a6c9dd70873a472e441b67875766541572372`, run `44863517943`; per-file size/hash and contract checks must remain authoritative.
- Existing research found API-v3 run artifacts expiring December 5, 2026, while release `native-v0.1.1` predates that contract. Availability/expiry/release inventory was **not refreshed in this turn**; do not assume a usable durable API-v3 release exists.
- Existing importer rewrites the lock; missing read-only pinned hydration remains a design gap. Existing mobile packaging/checks need installed payloads. Premature deletion breaks consumers.
- First source-only capability commits can leave published blobs untouched while cloud jobs produce/hydrate ignored outputs. Promote a validated immutable lock and remove exact generated paths only after producer AND consumer success; no local hydration and no history rewrite.
- If coordinator interprets unified policy as requiring zero tracked native payloads before ANY interim source push, it conflicts with staged preservation. Resolve that rollout policy with the owner before submission; do not exploit gate omissions or request a forbidden allow.

## Attribution, signatures and privacy ancestry

- `ATTRIB` matches `co-authored-by:`, `generated with` followed by optional `[` and `claude`, or robot-emoji `generated` (case-insensitive). It does **not** reject every generic `Generated with` line required by the directive.
- Matches block only when commit **committer timestamp >= orchestrator START minus one hour**; older matches merely warn. This is process-start-relative, not a reliable classification of unpublished/new commits.
- No commit cryptographic-signature verification, author/email privacy review, complete-message privacy scan or private-document classification exists. Signature status of candidate history is **unverified**.
- `SECRET` is a finite added-line regex set, not a complete credential audit. Deleted/reverted secrets in new nonmerge commits can still be caught; existing remote history and merge-resolution-only transient content can be missed.
- An allow-listed file turns matching secret findings into warnings without checking whether the value is a fake fixture. Never use allow to suppress real secrets/private content.
- Integrating original device/review commits preserves their original messages and private identifiers in ancestry even if later edited/deleted. Review originals first; document exclusions rather than silently importing unsafe history or rewriting published history.

## Request/allow schema and no-op/race risks

- Intended request: repository `qflistudio-git`, **full exact HEAD SHA**, `allow` array of `{path, reason}` using repository-relative forward-slash paths and specific publication justification.
- Implementation uses SHA `startswith`, not full equality/format validation. Allow accepts empty reasons, duplicate last-wins paths and unused entries; malformed types can raise exceptions. Use a minimal reviewed strict request, not these permissive behaviors.
- Allow can waive soft path/5–20 MiB checks and downgrade file secret hits, but NEVER hard extensions/directories/names or >20 MiB blobs. An empty allow array is preferable when no justified exceptions exist.
- **No dry-run/no-op guard:** HEAD equal to remote main can yield PASS, invoke push and verify the same SHA without creating a commit, triggering fresh CI or proving migration work complete.
- Status/head/branch are read once; no repository lock or final reread exists. Fetch/scans take time; another agent may edit files or move HEAD afterward.
- Push uses symbolic `HEAD:refs/heads/main`, not the previously scanned immutable SHA. Concurrent HEAD movement can publish a different commit before the final mismatch makes result FAIL; failure does not roll back that push.
- Ordinary push prevents non-fast-forward updates, but remote fast-forward/redundant-push races still require fresh evidence. Post-push `ls-remote` SHA is evidence only for its observation instant.
- Request is read without atomic publication/locking. Result overwrites `<repo>.result.json`; processed filename uses seconds. Coordinate one request/owner, correlate full SHA/result time, and avoid partial writes/retries while another request is active.

## Prerequisites for safe eventual submission — not actions performed

1. Coordinator approves implementation separately; retain planning now. Reconcile any whole-tree/no-interim-payload policy conflict with staged preservation.
2. Complete branch/content/privacy disposition, preserving safe distinct Trellis work and reviewing original ancestry, screenshots/device logs, attribution text and any secrets; do not blindly merge private originals.
3. Integrate verified published main without overwriting concurrent work. Produce an immutable reviewed candidate; do not create new binary-bearing commits. Preserve known-good rollback/pins.
4. Establish pinned durable API-v3-or-reviewed-successor release/hydration, non-rewriting lock validation, and exact-SHA producer/consumer cloud evidence before payload removal/pin promotion.
5. Independently review whole candidate tree AND unpublished ancestry for policy/privacy, including extensionless frameworks and deleted historical blobs; gate scope is insufficient. Keep all generic attribution lines out of new messages regardless of gate timestamp tolerance.
6. Recheck clean status, main/full SHA/tree, live published-main fast-forward relation, exact trusted fetch/push configuration including multiple push URLs, and successful remote refresh under execution authorization.
7. Quiesce all shared-worktree writers/HEAD movers from final review through receipt. Gate owner must address immutable-push/fail-closed shortcomings or provide an explicit safe serialized operating procedure; this peer must not modify the gate.
8. Only then have the authorized coordinator atomically publish one correctly named strict request with individually justified allow entries; no request, queue file or gate result was created here.
9. Treat PASS/no-op separately from migration/CI acceptance; verify actual published SHA, required new cloud runs/artifact metadata, source/target parity and handoff. Current blockers remain unfulfilled, not waived by this report.
