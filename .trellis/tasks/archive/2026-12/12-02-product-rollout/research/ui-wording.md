# UI wording audit — product-rollout §1.3

## Conclusion

No live UI coverage/status wording requires a change. No defensively phrased coverage reminder or equivalent (`可能未包含`, `部分数据`, `暂时无法`, `无法确认`, `仅供参考`, `或许`, `may not include`, `might not include`, and related wording) was found in the tracked live UI/localization sources inspected. Consequently there is no replacement copy to propose in either English or Chinese. No product source or localization file was changed.

## Scope and reproducibility

- Compared against sibling `qflistudio-next` product-rollout PRD §1.3 at sibling revision `b0cd70cc0a6a08c437032249c9b1980d25a6b089` (the PRD revision supplied for this assignment).
- Audited tracked UI/localization candidates in the Git plugin/example repository at audit snapshot `93ec9e5be0b65be25b9f54bc3c713a6b614275c6` (`HEAD^{tree}` `5b8e946904052c69c230c0ba98b5aa8ee0181efd`). Tracked files only; archival and migration records were excluded.
- Enumerated tracked `.dart`, `.arb`, `.ets`, and `string.json` candidates. There are 25 total: 13 live/product candidates and 12 test-only candidates. There are no tracked `.arb` files. Also inspected the app’s native display-name and launch-screen resources.
- Searched tracked live sources for the PRD’s Chinese/English examples and related uncertainty, partial-coverage, and availability terms; reviewed the actual UI literals and localized resource values to distinguish search hits from technical identifiers/status behavior. This was read-only source review, not a build, test, or analyzer run.

## Live UI and localization coverage

| Tracked path | UI/localization role | Finding |
|---|---|---|
| `example/lib/main.dart` | Flutter demo UI, labels, step status, messages | No partial-data or defensive coverage notice. See exact status/message review below. |
| `example/lib/flow.dart` | Demo flow and step-result text displayed by the UI | No coverage claim or defensive reminder. Step results report operation outcome, elapsed time, and returned detail/error. |
| `example/ohos/entry/src/main/ets/pages/Index.ets` | OHOS host page containing the Flutter view | No user-facing copy. |
| `example/ohos/entry/src/main/ets/entryability/EntryAbility.ets` | OHOS Flutter engine setup | No user-facing copy. |
| `example/ohos/AppScope/resources/base/element/string.json` | OHOS app label | `app_name` is `qfli_git_example`; no coverage/status copy. |
| `example/ohos/entry/src/main/resources/base/element/string.json` | OHOS base module/ability strings | Generic `module description`, `description`, and app label only. |
| `example/ohos/entry/src/main/resources/en_US/element/string.json` | OHOS English resources | Same generic module/ability strings and app label; no coverage/status copy. |
| `example/ohos/entry/src/main/resources/zh_CN/element/string.json` | OHOS Chinese resources | `模块描述`, `description`, and app label only; no coverage/status copy. |
| `example/android/app/src/main/AndroidManifest.xml` | Android app label and Flutter activity metadata | App label is `qfli_git_example`; remaining user-facing comments are generated Flutter template explanations, not coverage copy. |
| `example/ios/Runner/Info.plist` | iOS display name and app metadata | Display name is `Qfli Git Example`; no coverage/status copy. |
| `example/ios/Runner/Base.lproj/LaunchScreen.storyboard` | iOS launch screen | Image-only launch view; no text. |
| `example/ios/Runner/Base.lproj/Main.storyboard` | iOS Flutter host view | No user-facing text. |
| `example/ohos/index.ets` | OHOS plugin HAR module declaration | Exports a technical HAR version constant; not user-facing UI copy. |

The additional tracked Dart library files (`lib/qfli_git.dart`, `lib/src/bindings.dart`, `lib/src/library.dart`, `lib/src/repository.dart`) are API/implementation sources, not UI or localization catalogs. Their technical API/error facts were not treated as product copy. The 12 test-only Dart/ETS/string-resource candidates are under `example/test`, `example/integration_test`, `test`, or `example/ohos/entry/src/ohosTest`; they are not live UI resources. No archive/migration wording was used as a live-product finding.

## Exact UI findings and no-change rationale

- `example/lib/main.dart:46` initializes the displayed library version with the literal `unknown` until a version is loaded. `_loadVersion` reads `QfliGit.libgit2Version` synchronously (`:67–78`); on error the banner shows `Library error: $error` (`:230–240`). This is a concrete technical runtime status, not an assertion that usage data may be incomplete. Keep it unchanged; replacing it with a coverage statement would be factually unrelated.
- `example/lib/main.dart:83–90,127–131` reports missing remote URL input, URL cleanup, cancellation, and the thrown flow error directly. These are actionable input/operation statuses, not defensive data-coverage language.
- `example/lib/main.dart:203–223,266–293` shows successful-step counts, the literal `No step has run yet.`, success/cancel/failure icons, cancellation text `已取消`, operation detail/error, and elapsed milliseconds. They describe the example’s actual step state; none qualifies for a wording replacement.
- `example/lib/main.dart:163–179,230–239` includes form labels and `Token stays in memory only.` The latter states the demo’s credential-handling boundary; it is a technical fact, not a caveat about incomplete product data. Preserve it.
- `example/lib/flow.dart:6–26,45–56,94–97` documents URL sanitization and the success/cancellation/failure semantics of the flow. These are technical facts and correspond to the user-visible outcomes above; they are outside the PRD’s defensive coverage wording target.
- OHOS localized resources contain only module/app metadata strings. English and Chinese resources contain no coverage, uncertainty, or partial-data message to translate or replace.

## Replacement copy

None. There is no qualifying source string, so no English/Chinese replacement pair is warranted. The direct current status messages and the technical statements listed above are evidence that the audited UI already reports its actual state without a defensive coverage disclaimer.
