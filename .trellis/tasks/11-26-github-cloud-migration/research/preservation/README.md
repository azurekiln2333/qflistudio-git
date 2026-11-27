# Historical preservation archive

Snapshot: 2026-11-27. Task: 11-26-github-cloud-migration.

HISTORICAL INPUTS ONLY. Nothing under files/ is a current instruction, runnable tool, production dependency, active test or current CI result. Do not execute or restore these files over production source. Current cloud-only rules and the approved 2026-11-27 decision prevail over older briefs/handoffs, including requests for local builds, devices, commits or cleanup. Stale Herdr pane prompts and absolute toolchain/worktree paths remain only for provenance.

Scope is exactly the 146-candidate bounded addendum in ../branches.md: 119 sibling inputs and 27 native scratch inputs. No directory was bulk copied. All 146 originals were copied byte-for-byte and SHA-256 verified in the private support backup. The six raw device logs/screenshots are private-only; 140 reviewed archival copies are under files/. A seventh private-only source, the sensitive dv report, is recorded separately in private-device-report.json; its sanitized finding already exists at ../dv-pi-a-sanitized.md.

## Archive format

- Source extensions and original paths are retained in manifest.json. Except Markdown, existing .txt drafts and the eight resource PNGs, public archival filenames append .txt (including scripts, build/config files, patches and prior tests). They are historical text, not CI-discoverable scripts/tests. Ignore files are archived as .gitignore.txt, so they do not hide neighboring copies.
- native-scratch/{fx-a,pi-a}/ is an archival destination name, not a build tree. It avoids the repository-wide build/ ignore rule; the original native/build paths remain in the manifest.
- Every manifest row has original bytes/SHA-256, byte-verified private destination, public bytes/SHA-256 when applicable, original extension, sanitization and ancestry disposition. Hashes of sanitized copies intentionally differ.
- Four public files are sanitized: handoff private username path; device identifiers in two briefs; personal author/committer emails in saved main_run.json API metadata. Public GitHub account/URLs and inert project/toolchain paths are provenance, not private profile paths. Originals remain private.
- Eight public PNGs are launcher/resource inputs, all exact existing-main blobs; no raw screenshot/log is public.
- The six optional spike lockfiles plus verify-example lock are archived as dated data, never installed or imposed on production.

## Provenance and duplicates

ancestry-duplicates.json lists 51 exact input-blob matches in main history: 48 current-main matches and 3 older ancestral Dart fixture blobs. The other 95 candidates lack an exact/LF-normalized blob match; that is a distinct-input classification, not a claim of 95 missing implementations. All useful inputs are retained even when duplicated.

The existing audit already established semantic equivalence for full.patch and its 20 split hunks against fx/pi-a and main ancestry. That conclusion is carried forward without executing the splitter or applying patches. The native smoke/probe helpers remain superseded local-only research.

The four xc report blobs were rechecked at canonical Trellis paths (xc-already-main.json); they need neither an extra copy nor a merge. The verification Dart files are prior versions/fixtures, not fixes to replay.

## Exclusions and limits

The prior whitelist/pruning was reused exactly: dependency/cache/build roots and generated flutter_assets were pruned before traversal. Nineteen generated leaf files were excluded, including four .so files, wrapper JAR, four .iml files, three local.properties, generated registrants/plugin metadata/BuildProfile, buildinfo, generated package.json and flutter_01.log. spike/out, unpack-hap and native stage/upstream/build outputs were not copied. No APK/HAP/HAR, compiled library, installer, downloaded SDK or dependency tree is retained here.

worktree-recheck.json records all 16 normal statuses and ignored Trellis classifications, checked 15:08-15:09 +08:00. ROOT contains expected concurrent migration work; only pi-c has the known nonignored CA placeholder and old lock. No new ignored task/journal/report was found. Raw runtime/session names are kept only in the private snapshot.

This is a bounded support-preservation receipt, not a full-tree publication/privacy scan, cloud test result, cleanup permission or final parity assertion. Existing-main privacy findings in ../full-candidate-scan.md remain coordinator-owned. Do not merge sensitive dv/pi-a ancestry. Keep every branch/worktree and original support tree intact.

## Files

- manifest.json: all 146 input dispositions and digests.
- ancestry-duplicates.json: 51 exact main/ancestry duplicates.
- private-device-report.json: additional private report digest and provenance only.
- xc-already-main.json: four already-retained cross-check reports.
- worktree-recheck.json: bounded 16-worktree metadata snapshot.
- verification.json: final hash/path/content checks and counts.
- progress.md: bounded preservation actions.
- ../preservation-receipt.md: coordinator handoff and actual file counts.
