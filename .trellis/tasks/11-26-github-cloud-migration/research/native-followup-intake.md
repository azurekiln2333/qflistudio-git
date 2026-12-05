# Native follow-up intake - run 47559209427

## Verdict and evidence boundary

**Run `47559209427` completed successfully at exact source SHA
`33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`: eight producer/plugin/example
check jobs succeeded; `Publish release artifacts` was skipped.** This adds
current mobile-native and Linux-host/plugin/example evidence. It does not
publish an immutable API-3 release, demonstrate read-only hydration, validate
downstream core/app consumers, or establish six-platform app delivery.

GitHub metadata was read at **2026-12-05T20:02:46Z**. The workflow event is
`push`, attempt `1`, status/conclusion `completed` / `success`, createdAt
`2026-12-05T19:22:18Z`, updatedAt `2026-12-05T19:51:11Z`.

Local source/text and Git metadata were inspected at
`c9a1123978a9289071df9d5b8d0ba49ee28ce7e0`. There are no Git differences from
the run SHA in the inspected workflow, collector, importer, native lock or ten
protected native/plist paths. There are also no Git differences in the lock or
ten protected paths from baseline `697291a27818612ae9dc53d83d4f99fa5887908e`.
These are source/Git observations, not locally executed product validation.

No local build, test, analysis/lint, install/restore, packaging, emulator,
compilation, artifact download or hydration was performed. No subagent was
created. Only this intake file was written; no commit or push was performed.
The follow-up remains planning-only and its PRD is unchanged.

## Hosted job receipt

| Job | Job ID | Status | Conclusion |
| --- | --- | --- | --- |
| Host smoke test | `145796304737` | completed | success |
| Contract, bindings and native lock | `145796305182` | completed | success |
| iOS (device and simulator) | `145796692824` | completed | success |
| Android (3 ABIs) | `145796692826` | completed | success |
| Dart analyze and tests | `145796692836` | completed | success |
| OpenHarmony (2 ABIs) | `145796692883` | completed | success |
| Example Android APK | `145797701738` | completed | success |
| Example iOS simulator build and test | `145798579751` | completed | success |
| Publish release artifacts | `145798581762` | completed | skipped |

The hosted job-step metadata additionally reports success for contract/header/
bindings validation, the imported native-lock check, Android/OHOS/iOS artifact
collection, same-run Android and iOS imports, example APK and simulator builds,
and the iOS simulator integration test. No downstream core/app job exists in
this run. The release guard is tag-only (`refs/tags/native-v`), while this event
is a main-branch push. Skipped release publication supplies no publication
receipt, immutable release/tag or durable release asset identity.

## Artifact inventory (metadata only, not downloaded)

The requested GitHub artifacts GET returned **`total_count: 4`**. These are
**four artifact-table data rows**, not four individual native files. Every
record reports run `47559209427`, head SHA
`33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`, and `expired: false`.
Sizes below are API `size_in_bytes` values for the complete Actions artifact,
not any individual library's byte count.

| Artifact name | ID | Size (bytes) | Expiry UTC |
| --- | --- | ---: | --- |
| `qfli-git-android-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `15950055094` | 5226940 | `2026-12-19T19:26:44Z` |
| `qfli-git-host-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `15949386520` | 1952086 | `2026-12-19T19:23:27Z` |
| `qfli-git-ohos-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `15949217426` | 4270234 | `2026-12-19T19:26:44Z` |
| `qfli-git-ios-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb` | `15948887983` | 5007185 | `2026-12-19T19:29:44Z` |

| Artifact ID | GitHub-reported archive digest (not locally verified) |
| --- | --- |
| `15950055094` | `sha256:74e3c52009174f806370585cbce1e46866aa9c1a207f6ce8e99794db704943fa` |
| `15949386520` | `sha256:30a2713f66f25af65775fe507a274fe705e6ca6a514a71fb0e3d6cda2ac4d722` |
| `15949217426` | `sha256:ad27cef095c1acd26014c7cd6bcc43d4b23c464d5618d2e9f03f70db1bd1eb18` |
| `15948887983` | `sha256:5f2ee2280434270e8f1479f61bd95cf66f92e6eefd452909f4593239e7ee1f06` |

## Seven native payloads and three locked plists: artifact mapping

Two meanings of "backed" must remain distinct:

1. **Workflow/path coverage:** a producer artifact exists for the platform,
   and the collector/importer source maps its candidate file to the tracked
   path. On that definition all **10/10** protected paths have a corresponding
   artifact; **the unbacked-by-platform/path list is empty**.
2. **Exact locked-byte/provenance backing:** a new artifact's individual file
   is proven to match the existing lock's per-file SHA-256 and size, with the
   required candidate provenance binding. This artifacts API does not expose
   archive entries, manifest contents or per-file digests. No archive was
   downloaded. Therefore **0/10 exact locked-byte bindings are established by
   this intake**, and all ten paths below remain unproven on that definition.
   This does not assert that the new file bytes differ; it states the missing
   identity evidence.

The current schema-2/API-3 lock still records source commit
`194a6c9dd70873a472e441b67875766541572372`, provenance run `44863517943`,
`release: null`, 29 required exports and ten exact file records. New artifact
metadata at `33170bb` does not repoint or replace that historical provenance.
The successful native-lock job checks the committed baseline files; the separate
same-run producer jobs build new candidate files. Those successes alone are not
a comparison between the new archives and the old lock.

The candidate archive paths below are derived from the source packaging
contract and successful hosted producer/collection jobs; they are **not an
archive-content listing**. Each row's exact locked-byte match is unverified.

| Kind | Tracked repository path | Corresponding producer artifact ID | Candidate path inside artifact | Exact locked-byte match |
| --- | --- | --- | --- | --- |
| Native 1 | `android/src/main/jniLibs/arm64-v8a/libqfli_git.so` | Android `15950055094` | `arm64-v8a/libqfli_git.so` | Not established |
| Native 2 | `android/src/main/jniLibs/armeabi-v7a/libqfli_git.so` | Android `15950055094` | `armeabi-v7a/libqfli_git.so` | Not established |
| Native 3 | `android/src/main/jniLibs/x86_64/libqfli_git.so` | Android `15950055094` | `x86_64/libqfli_git.so` | Not established |
| Native 4 | `ohos/libs/arm64-v8a/libqfli_git.so` | OHOS `15949217426` | `arm64-v8a/libqfli_git.so` | Not established |
| Native 5 | `ohos/libs/x86_64/libqfli_git.so` | OHOS `15949217426` | `x86_64/libqfli_git.so` | Not established |
| Native 6 | `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | iOS `15948887983` | `qfli_git.xcframework/ios-arm64/qfli_git.framework/qfli_git` | Not established |
| Native 7 | `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | iOS `15948887983` | `qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/qfli_git` | Not established |
| Plist 1 | `ios/Frameworks/qfli_git.xcframework/Info.plist` | iOS `15948887983` | `qfli_git.xcframework/Info.plist` | Not established |
| Plist 2 | `ios/Frameworks/qfli_git.xcframework/ios-arm64/qfli_git.framework/Info.plist` | iOS `15948887983` | `qfli_git.xcframework/ios-arm64/qfli_git.framework/Info.plist` | Not established |
| Plist 3 | `ios/Frameworks/qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/Info.plist` | iOS `15948887983` | `qfli_git.xcframework/ios-arm64_x86_64-simulator/qfli_git.framework/Info.plist` | Not established |

The host artifact `15949386520` corresponds to the workflow's
`native/build/ci/host/libqfli_git.so`, consumed by same-run Linux FFI tests. It
backs **none of the seven tracked mobile payloads or three plists**; matching
`.so` basenames do not make a Linux host build an Android/OHOS library.
No Windows or macOS native producer artifact, APK/AAB, IPA/example app archive,
or HAP installer appears in the four-record inventory.

Mapping source references (unchanged between the run SHA and inspected HEAD):

- `.github/workflows/native.yml:64-71,140-160,187-206,247-265`: uploaded source paths, platform names and 14-day retention.
- `tool/ci/collect_artifacts.py:408,417,463`: ABI-relative libraries, recursive XCFramework paths and per-file manifest records.
- `tool/import_artifacts.py:167-177`: Android/OHOS/iOS destination mappings.
- `native_libs.lock.json:38-40,364-432`: protected provenance and the ten locked records.
- `.github/workflows/native.yml:310-324,345-358,385-396,492-500`: old-lock checking versus same-run candidate imports, unsigned/debug example builds and tag-only publication.

## Platform and signing/runtime disposition

This table refreshes the evidence portion of the PRD gap table, not an
owner-approved expansion of its platform scope.

| Platform | Evidence now available from this run | Still open / not established by this run |
| --- | --- | --- |
| Windows | No producer/job/artifact | Native producer, desktop adapter/default DLL loader, bundle/installer, signing and installed runtime |
| Linux | Ubuntu host build/smoke and same-run FFI/Dart checks; artifact `15949386520` | Linux adapter/default distribution loader, packaged application/distribution and installed desktop runtime |
| macOS | A macOS runner built/tested iOS only | macOS native producer/dylib, adapter/podspec/default loader, app/DMG, signing/notarization and runtime |
| iOS | Device/simulator native producer, artifact `15948887983`, same-run import, unsigned simulator build and simulator integration job all success | Immutable publication, signed device IPA/provisioning, installed-device acceptance, authenticated HTTPS/concurrent-TLS proof, downstream core/app evidence |
| Android | Three native ABIs, artifact `15950055094`, same-run import and example debug APK build success | Uploaded APK/AAB, production signing, emulator/installed-device acceptance and downstream core/app evidence |
| OHOS | Two native ABIs and artifact `15949217426`; producer collection success | Compatible full Flutter app SDK/toolchain, cloud HAP build, signing, installed-device runtime and downstream core/app evidence |

Unsigned simulator and debug example results are not signed device installers.
App/core pins and signing/installer ownership are not transferred by this run.
The new December 19 archive expiries do not extend the distinct historical
December 5 artifacts or authorize fallback-payload removal.

## PRD clause accounting

Source: `../../11-27-native-api3-immutable-hydration/prd.md`, read in this
assignment. Clause IDs below are this intake's labels for its six Requirements
bullets (R1-R6) and six Acceptance criteria checkboxes (AC1-AC6); they are not
new requirements or changes to the PRD.

**Acceptance-criterion accounting for this run and intake: 1 satisfied (AC5,
evidence evaluation/labelling only) / 5 open.** The six Requirements remain
continuing/open as complete follow-up obligations: **0 fully delivered / 6
open**. Across both sets, **1 satisfied / 11 open whole bullets**. This does
not equate AC5's documentation criterion with delivering its missing platforms.
Other evidence portions are now satisfied; those partial results are distinguished
below from closing the containing whole clause. Preserving a constraint is not
claiming that this one producer run completes its owner/lifecycle obligations.

### Newly satisfied evidence portions, not whole-clause acceptance

- **R1 identity portion**, quoted: "fixed producer source SHA, run ID/attempt".
  The run and four artifact records supply exact SHA `33170bb...`, run
  `47559209427`, attempt `1`, archive IDs/digests/expiry. Immutable release/tag
  and exact per-file binding remain open.
- **AC4 producer portion**, quoted: "Required producer checks". The current
  repository's native producer/plugin/example workflow has eight successful
  checks at the exact run SHA, with same-run Android/iOS imports and host FFI.
  This is the existing producer-side evidence, not proof that owners have
  approved every future required check or that downstream core/app checks pass.
- **R3 gap-scoping portion**, quoted: "Scope Windows/Linux/macOS adapter/producer
  gaps and mobile packaging/runtime gaps explicitly". The platform table above
  records those gaps. Owner review remains outstanding.
- **R5 labelling portion**, quoted: "Keep signing, installer packaging,
  simulator/unsigned results and installed-device/runtime acceptance distinct."
  The platform table and verdict label the evidence independently; no app-owner
  coordination or signed-installer/device acceptance is supplied by the run.

### Requirements: verbatim clauses and disposition

**R1 - Open as a whole; identity and existing producer-check evidence added.**

> Identify each candidate by fixed producer source SHA, run ID/attempt, immutable release/tag and manifest/CLI contract. Preserve source/API/ABI/minimum-OS/toolchain identity, dependency closure, licenses, required exports, archive and per-file SHA-256, and packaged-path verification.

Run/attempt/source and archive identities are available. Collector/importer
source and hosted success describe API/export/manifest checks, but metadata
alone does not expose the actual candidate manifests or per-file hashes and
licenses. There is no published immutable release/tag or new checked-in exact
candidate contract. Same archive sizes do not establish the missing binding.

**R2 - Open; this workflow's imports are not read-only hydration.**

> Support deterministic clean-checkout hydration on GitHub-hosted runners. Hydration must not rewrite a checked-in lock, install an SDK locally, or silently accept a missing/expired/wrong-source/API/ABI asset. Fail closed with explicit diagnostics.

The existing importer copies candidate files and rewrites the cloud checkout's
lock. Successful Android/iOS cloud import is not the specified no-lock-rewrite
hydration contract, nor negative-case proof for each rejected input.

**R3 - Open as a whole; known gaps scoped above, owner review not supplied.**

> Review the required producer/plugin and downstream core/app validation matrix with owners. Scope Windows/Linux/macOS adapter/producer gaps and mobile packaging/runtime gaps explicitly; neither a host override nor an OS-labelled runner is packaged platform support.

This run provides no owner-reviewed downstream matrix or agreed platform scope.
The platform labels and explicit absent evidence above preserve the boundary.

**R4 - Open; tracked baseline is preserved, but downstream receipts are absent.**

> Keep production pins and tracked payloads intact throughout candidate validation. Require producer **and** downstream consumer cloud receipts bound to the exact candidate lock/assets and source/consumer SHAs before reviewing a separate promotion/removal change.

Git metadata shows the committed lock and ten files unchanged from the protected
baseline; no payload or pin is changed by this intake. The successful locked-file
check is separate from new candidate production. This run contains no downstream
core/app consumer SHA/run or candidate-lock-bound consumer receipt. External
production pins were not re-inspected for this intake.

**R5 - Continuing/open as a whole; evidence labelling is fulfilled here.**

> Keep signing, installer packaging, simulator/unsigned results and installed-device/runtime acceptance distinct. App installer/signing workflows remain app-owner work coordinated through Herdr.

The evidence labels above satisfy the documentation boundary. This run provides
no app-owner coordination receipt or installer/signing/device-runtime delivery;
those continuing owner obligations are not closed by the producer result.

**R6 - Open; only temporary retention is evidenced.**

> Record durable retention, immutable publication, required-success gating and rollback requirements. The API 3 Actions artifacts below are temporary evidence, not a durable consumer dependency; `native-v0.1.1` predates API 3 and is not a substitute.

The four expiries are recorded. Release publication was skipped; no durable
consumer asset set, immutable publication contract, required-success publication
gate or reviewed rollback mechanism is delivered by this run. No old release is
substituted and no dependency on the expiring artifacts is approved.

### Acceptance criteria: verbatim clauses and disposition

**AC1 - Open.**

> The migration dependency has a verified final SHA/tree and target handoff receipt; follow-up requirements/design/execution plan are reviewed before activation.

The run proves its source SHA, not final migration parity/ownership handoff or
approval of this follow-up's design/execution plan. No activation occurs here.

**AC2 - Open.**

> Candidate assets and checked-in lock/manifest bind exact source/API/ABI, run/attempt, immutable release/archive/file identities, required exports, licenses and dependencies. Missing/expired/mismatched inputs fail closed.

The checked-in lock still binds the historical `194a6c9`/`44863517943` files,
not these `33170bb` assets. No immutable release identity, candidate per-file
comparison or complete failure-case receipt is supplied by the metadata.

**AC3 - Open.**

> Read-only hydration works from a clean source checkout on GitHub-hosted runners without rewriting the lock or relying on locally downloaded/generated outputs.

Same-run cloud imports mutate their checkout and lock; no read-only hydration
workflow is demonstrated. No local hydration was attempted.

**AC4 - Open as a whole; producer-side evidence is now successful.**

> Required producer checks **and downstream core/app consumer checks** pass for the exact candidate contract and respective source SHAs, with explicit job/run/artifact evidence. Old same-SHA green runs, skipped jobs or publication alone are insufficient.

The current producer/plugin/example jobs pass at `33170bb` and are enumerated
above. No downstream core/app jobs or consumer SHA/lock receipts are present;
plugin examples are not downstream core/app acceptance.

**AC5 - Satisfied as evidence evaluation/labelling for this intake, not platform delivery.**

> Each agreed platform is evaluated against the gap table; signing, installer, simulator/unsigned and device/runtime evidence are labelled independently. Unavailable evidence remains an explicit unmet platform criterion, not a blanket six-platform success.

The six-platform table above evaluates every platform already named in the PRD
gap table and labels the run's producer/example results separately from signing,
installers and device/runtime acceptance. Every unavailable delivery remains
explicitly unmet. That satisfies this evidence-accounting criterion without
closing any missing platform delivery criterion, approving an owner matrix
under R3, or claiming six-platform success.

**AC6 - Open.**

> Only after both producer and consumer evidence is green is a separate exact pin-promotion/payload-removal change reviewed with app/core owners and rollback/revalidation requirements. This planning task does not itself authorize promotion.

Downstream exact-candidate acceptance, owner review and a separate reversible
promotion/removal proposal are absent. This intake changes no production pins,
tracked payloads or lock and grants no promotion/removal authorization.

## Read-only evidence commands

```powershell
gh api repos/azurekiln2333/qflistudio-git/actions/runs/47559209427/artifacts
gh run view 47559209427 --repo azurekiln2333/qflistudio-git --json databaseId,name,attempt,headSha,status,conclusion,event,createdAt,updatedAt,jobs
```

Source-only supporting reads: `native_libs.lock.json`,
`.github/workflows/native.yml`, `tool/ci/collect_artifacts.py`,
`tool/import_artifacts.py` and the follow-up PRD. Git metadata reads were
`git ls-files`, scoped `git diff --name-status`, `git rev-parse HEAD` and status.
No artifact entry or content was inferred from ZIP size or archive digest.
