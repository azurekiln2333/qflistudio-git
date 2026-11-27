# Full candidate-tree scan

Snapshot: 2026-11-27 13:48 +08:00. Read-only scan after coordinator edits.

## Scope and method

- Candidate was the exact `HEAD` tree plus all nonignored overlay files present before this report was created: `AGENTS.md` and 22 untracked files under the two migration-related task directories. The report path itself was not scanned as an input.
- `HEAD`: `697291a27818612ae9dc53d83d4f99fa5887908e`; tree: `6770986e10d5865eb2dec187c1bc577697a409b6`.
- HEAD contains 478 tracked blobs / 17,036,957 bytes. The overlay contains 23 files / 162,847 bytes including `AGENTS.md`; counts and bytes were unchanged at the post-write recheck.
- Overlay manifest SHA-256: `7473c6bfcb7d216c93ead7050273a9ece6f93236692b4770b58b2bf98b12b048`. Construction: relative path TAB decimal file length TAB lowercase SHA-256, sorted by path, UTF-8, LF-separated with a final LF; excludes this report. HEAD/tree and empty index were rechecked at 13:53 +08:00.
- Read-only Git blob inspection was used for every HEAD blob; overlay files were read in place. No build, test, analyzer, install, download, fetch, commit, push, gate request, or product/gate edit was performed. Only this report was intentionally written.

## Findings

### Hard paths, generated output, and native payloads

- No hard-forbidden directory or filename was found in HEAD or the overlay: no root `build/`, dependency/cache output tree, `local.properties`, `key.properties`, `.env`, `pubspec_overrides.yaml`, or `luajava` archive.
- No symlink or gitlink/submodule was present. No blob exceeded 5 MiB (largest: 3,271,144 bytes); therefore no size-only >20 MiB or 5–20 MiB finding exists.
- HEAD intentionally contains seven API-3 native library payloads: five ELF `.so` files under Android/OHOS `jniLibs`/`libs`, and two extensionless Mach-O files inside the iOS XCFramework. They are hard-extension or semantic native payloads, not newly generated overlay output. They are identical to cached `origin/main` (not a fresh remote observation); the approved migration retains them, so this is not a source-only tree certification.

| Native payload path | Bytes | Classification |
| --- | ---: | --- |
| `android/src/main/jniLibs/arm64-v8a/libqfli_git.so` | 1,819,248 | Existing ELF / hard `.so` extension |
| `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so` | 1,333,740 | Existing ELF / hard `.so` extension |
| `android/src/main/jniLibs/x86_64/libqfli_git.so` | 1,906,112 | Existing ELF / hard `.so` extension |
| `ohos/libs/arm64-v8a/libqfli_git.so` | 2,166,616 | Existing ELF / hard `.so` extension |
| `ohos/libs/x86_64/libqfli_git.so` | 1,944,568 | Existing ELF / hard `.so` extension |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | 1,587,768 | Existing extensionless Mach-O |
| `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | 3,271,144 | Existing extensionless Mach-O |

- The seven libraries plus three XCFramework `Info.plist` records all match `native_libs.lock.json` size and SHA-256. The lock remains schema 2/API 3, source `194a6c9`, run `44863517943`; no repin or payload change was found.
- `assets/cacert.pem` is the 200,116-byte, hash-pinned public Mozilla/curl CA bundle. It is packaged source data, not a credential. The 26 PNGs are under example launcher/icon resource paths; no evidence/screenshot path is in HEAD.

### Secrets and credential-shaped content

- No private-key block, provider token, bearer token, live credential URL, phone-shaped secret, or other high-confidence credential was found in the overlay.
- The HEAD scan found no high-confidence secret value. Test/documentation fixtures contain deliberately literal examples such as `https://user:secret@example.com/...` or `https://user:token@...`; these occur only in the existing fixture/research paths and are placeholders, not observed credentials. The workflow `GH_TOKEN: ${{ github.token }}` is an ephemeral GitHub expression, not a stored secret.
- Token-shaped binary matches were only public TLS cipher-name strings in the native payloads; no non-cipher token match remained after classification.

### Private/device identifiers and local-environment disclosure

- **Privacy-clean certification blocker (already in the published baseline, not newly introduced):** the known historical Android device serial is present, unchanged, in four existing HEAD research files (value intentionally omitted here):
  - `.trellis/tasks/11-19-git-ci-validation/research/fix-reports/pi-a.md:51`
  - `.trellis/tasks/11-19-git-ci-validation/research/ohos-ffi-packaging.md:24,134`
  - `.trellis/tasks/11-19-git-ci-validation/research/pi-reports/pi-a.md:91`
  - `.trellis/tasks/11-19-git-ci-validation/research/pi-reports/pi-d.md:75`
- The overlay migration files do not repeat that serial, and `dv-pi-a-sanitized.md` omits device identifiers/raw evidence. This does not make the unchanged HEAD history privacy-clean; do not merge the sensitive `dv/pi-a` ancestry or claim a clean publication candidate without an approved redaction/private-history disposition.
- Existing HEAD research also contains historical absolute D:/C:/toolchain/worktree paths and device/signing discussion. Overlay reports contain source/worktree/backup/WSL paths and Herdr ownership handles. These are not credentials, but are machine/environment disclosure requiring owner review before public publication. Embedded native source paths resolve to generic GitHub `/home/runner/work/...` and `/Users/runner/work/...` build locations, not a newly observed personal profile.
- Redacting current files would not remove already-published history. Preserve the no-history-rewrite constraint; this scan authorizes no purge, force-push, backup publication, or product edit.
- Numeric hits in the overlay `unified-cloud.md` are run IDs, artifact sizes, and hashes by context; no personal phone/ID was established. No raw device serial was found in the overlay.

### Attribution and provenance

- 82 reachable HEAD commit messages were inspected: no `Co-Authored-By`, `Generated with`, robot-generated, or `Signed-off-by` marker was found.
- One overlay research sentence quotes the gate's `Generated with` detection rule; it is prose about policy, not a commit attribution trailer.
- Commit signatures were not verified. Author/committer metadata includes a non-noreply `qq.com` domain; ownership/privacy is unverified and should be reviewed before treating attribution as cleared.
- Native payload provenance and lock digests are internally consistent, but binary provenance/signatures were not cryptographically re-established by this scan. Root `LICENSE`, `third_party/README.md`, versions and upstream license notices are retained; their presence is not a full legal-compliance audit.

## Conclusion

The current candidate has no newly introduced secret or generated-output file in the overlay, and the existing native payloads are classified, lock-pinned compatibility inputs. It is **not publication-clean** because unchanged `HEAD` contains a raw device identifier and historical machine/environment disclosures. Hold any gate/publication request until the coordinator resolves those privacy findings; keep API-3 payloads, pins, and lock unchanged.

## Unverified limits

- This scan did not inspect unreachable historical commits, other worktrees, ignored files, sibling/out-of-tree support directories, the private migration backup, remote/target clones, GitHub server state, or artifact contents/signatures.
- Binary inspection used type/path/lock/hash and bounded string classification; it did not prove absence of embedded secrets, inspect screenshots visually, or validate native behavior.
- No commit-signature, complete author-consent, or organization/environment-secret audit was performed. Generic regex matches are not a substitute for human privacy review.
- The overlay is a concurrent-worktree snapshot. Re-scan the exact immutable candidate after any coordinator edit and before staging or gate submission.
