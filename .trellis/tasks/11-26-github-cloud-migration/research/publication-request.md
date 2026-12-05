# Publication-owner confirmation request (held, not sent)

Publication owner — GitHub metadata read back at **2026-12-05T19:50:45Z (UTC)**:

- Repository: `azurekiln2333/qflistudio-git`.
- Exact SHA: `33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`.
- Exact tree: `2e8bf26b1171369ddabd6e17ea9bf8510c3ea05c` (verified by GitHub commit metadata).
- Workflow/run: **Native libraries**, `47559209427`, attempt `1`, event `push`, branch `main`.
- Run status: `in_progress`; conclusion: empty. Created `2026-12-05T19:22:18Z`; updated `2026-12-05T19:40:28Z`. This is a snapshot of the named commit, not a receipt for later documentation commits.

| Job at request preparation | Job ID | Status | Conclusion |
| --- | --- | --- | --- |
| Host smoke test | `145796304737` | completed | success |
| Contract, bindings and native lock | `145796305182` | completed | success |
| iOS (device and simulator) | `145796692824` | completed | success |
| Android (3 ABIs) | `145796692826` | completed | success |
| Dart analyze and tests | `145796692836` | completed | success |
| OpenHarmony (2 ABIs) | `145796692883` | completed | success |
| Example Android APK | `145797701738` | completed | success |
| Example iOS simulator build and test | `145798579751` | in_progress | empty |
| Publish release artifacts | `145798581762` | completed | skipped |

Four CI artifacts are present, all reported unexpired. Names are
`qfli-git-<platform>-33170bb055cf9b2f9bcb88de2eeb856d7aaad0cb`:

| Platform | Artifact ID | Expiry (UTC) |
| --- | --- | --- |
| android | `15950055094` | `2026-12-19T19:26:44Z` |
| host | `15949386520` | `2026-12-19T19:23:27Z` |
| ohos | `15949217426` | `2026-12-19T19:26:44Z` |
| ios | `15948887983` | `2026-12-19T19:29:44Z` |

This is plugin/native + Linux host evidence, not six-platform app delivery.
Release publication was skipped: these expiring CI archives do not establish
release publication or the owner's intended published state. Metadata only;
no artifacts downloaded. This message is held for review, not sent.

**Is 33170bb the intended published state for qflistudio-git?**
