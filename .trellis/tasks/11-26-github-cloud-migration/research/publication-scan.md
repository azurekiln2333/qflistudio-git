# Immutable candidate publication scan

**Disposition: bounded PASS for the approved gate, with the exceptions below.**
This receipt covers only candidate `570833f1b0720759835b67915a34f23bce165cd4`,
tree `3a8aef0486ec6b31654e3e74a7af5c45cf0ff716`, against baseline
`697291a27818612ae9dc53d83d4f99fa5887908e` (baseline tree
`6770986e10d5865eb2dec187c1bc577697a409b6`).

## Scope and result

- Read every committed candidate tree entry: **656 path blobs / 448 unique blobs**,
  17,702,939 path bytes. The unpublished linear ancestry is four commits and
  contains 454 unique blobs across its tree snapshots. Git objects were read
  directly; no checkout text or CRLF working bytes were used for blob decisions.
- Magic/type classification found only the five existing ELF libraries, two
  existing extensionless Mach-O libraries, and PNG resources as non-text content.
  No new generated/cache/output directory, symlink, gitlink, installer, archive,
  credential file, or other forbidden output was found.
- No high-confidence private key, provider token, bearer/JWT, live credential,
  or secret assignment was found. Credential-shaped strings are existing test or
  policy fixtures and are not observed credentials.
- The known historical device identifier was derived in memory only. It occurs
  in the unchanged baseline blobs carried by the first unpublished commit, then
  is absent after the approved current-file redaction: **zero hits in the final
  candidate and zero hits in all newly added text**. The published-history
  privacy limitation remains; this is not a history-rewrite or privacy-clean
  certification.
- No private-original profile component or private API email appears in the
  candidate or newly added text. Heuristic profile hits resolve to explicit
  redactions/placeholders, generic hosted-runner paths, or public GitHub API
  provenance. The four new commit messages contain no attribution trailers
  (`Co-Authored-By`, `Signed-off-by`, `Generated with/by`, or similar).
- Public preservation payload verification has **140 entries / 233,793 bytes**
  with no manifest mismatch. Archival source/config/patch/test payloads retain
  inert `.txt` suffixes; private device originals are not in the candidate.
- The committed manifest SHA-256 is
  `842030752297f81b293e815a26fa58e6035c6ac2fa75cd48df57d87d0aaed981`.
  The preservation receipt's `bc4eb8cd...` digest describes its CRLF working
  copy; CRLF-to-LF conversion in memory equals the committed manifest exactly.
  This checkout-byte distinction does not change the verified payload digests.

Unpublished commits, in order: `cf662d1`, `8c96f8f`, `5893c07`, `570833f`.
No build, test, analyzer, install, restore, download, CI dispatch, Git mutation,
gate request, target/WSL operation, or executable product validation was run.

## Approved retained baseline exceptions

The following committed blobs are byte-exact baseline objects and match the
schema-2/API-3 lock or pinned CA; all are unchanged from baseline:

| Path group | Bytes | Git blob / SHA-256 |
|---|---:|---|
| Android arm64 `.so` | 1,819,248 | `c9da4c8810af526118d9f9d3e4d6a517077f43cc` / `5bd07ec1379fbb6b7243aaba706055a96c0069c147a35bb7a529787cde94d332` |
| Android armeabi-v7a `.so` | 1,333,740 | `c093009d789bb471c6c878cda3e54a81a734d043` / `90a47f12c14753cb82c63be8722267ef062608cf77562212c3ea5ee390620d0b` |
| Android x86_64 `.so` | 1,906,112 | `e1d88e58faa26847c388c42b9cddd85b7fe58e43` / `b745270b1c44555cad7a3c5349884a4883ea13379baa1d246878f5bbfb048bea` |
| OHOS arm64 / x86_64 `.so` | 2,166,616 / 1,944,568 | `59de3bef8e6d751160f632a4d78c5ae5ebe7c1e8` / `59779edca3f721eb397f62f13c681a6f6bb9edf19d3f5addc8b3f07ff19c93d2`; `20b8f7550d01afbdbc8bdb778103739b04e194bb` / `e70e3c72aab2f317da84bfbff4b5fabfed332391a4121225ecfe7c7dc338f6ba` |
| iOS device/simulator Mach-O | 1,587,768 / 3,271,144 | `f0f16bdf42d5a5e863e247df5bc5ce2b8ef3299e` / `d702e53b166d357f93009e33add37a99b0d0569b085f167a64fa5ca73addc9b8`; `d8e90a66b442e24f513f2fdf38404deac9fa90f5` / `117a71810600054aa41ba21fadda7d8af4ffa20ee4056c0666d294fa60db4b3b` |
| Three XCFramework plists | 1,190 / 715 / 715 | `b9ae575cd0eb8cee0d689870b6887262530ed65b` / `1ab0cc3f51d692287535eb8af984016cd05e36b0701b703cad887289a3ec0e33`; `acad0726e372c8bc5a91263f08c58d79b0c90b11` / `21885d61a5e496c26991275ae8b18d835e0ae457797420bee3c6dc76ad0678a8` (both framework plists reuse this blob) |
| `native_libs.lock.json` / `assets/cacert.pem` | 11,314 / 200,116 | `1a7428add5902ce7d4ae48106bdf24a732aae48c` / `0aaa998ab74802473ad0186b0a17f8b6d9e8302a44de6d072af6bf3d3de31a66`; `4a38c72a9e1a35c4c24459989b18fd455be1b78e` / `427c064216761a1e72a8b30f0d954d08cb6e4435a82091fb865afd20c8497285` |

## Eight exact existing-main icon soft allows

All eight were independently matched to existing baseline resource blob IDs.
They total 24,551 bytes; no new binary content is introduced. Exact paths and
SHA-256 values are in `preservation-receipt.md`, "Small template-icon gate soft
allows". The external eight-path allow receipt matches that set exactly:
`_orchestra/status/qflistudio-git.gate-allows.json`. Paths below are task-relative:

- `research/preservation/files/spike/spike_plugin/example/android/app/src/main/res/mipmap-{hdpi,mdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png`
- `research/preservation/files/spike/spike_plugin/example/ohos/AppScope/resources/base/media/app_icon.png`
- `research/preservation/files/spike/spike_plugin/example/ohos/entry/src/main/resources/base/media/icon.png`
- `research/preservation/files/spike/spike_plugin/example/ohos/entry/src/ohosTest/resources/base/media/icon.png`

## Limits and gate use

This is a read-only committed-object scan, not binary provenance/signature,
remote/GitHub state, unreachable-history, complete private-backup, target-parity,
author-consent, image-steganography, or product-behavior validation. Ordinary Git
author/committer identities remain; no identity-consent certification is made. Use the approved no-rewrite historical privacy
exception and the eight exact icon allows; otherwise no new scan blocker was
found. Any commit after this SHA, including a commit containing this receipt,
requires a fresh exact-SHA/tree attestation before publication.
