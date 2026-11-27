# Branch disposition records

Each local and remote branch is retained; no branch or worktree is deleted.

- `main` — fast-forwarded from the old source baseline, then published reviewed migration work; the exact checkpoint is in `publication-checkpoint.md`.
- `dv/pi-a` — private sensitive history excluded; sanitized finding preserved in `dv-pi-a-sanitized.md`.
- `fx/pi-a` — ancestor of `origin/main`; no replay.
- `fx/pi-b` — ancestor of `origin/main`; no replay.
- `fx/pi-c` — ancestor of `origin/main`; no replay.
- `fx/pi-d` — ancestor of `origin/main`; no replay.
- `integration/git-ci` — ancestor of `origin/main`; no replay.
- `wt/pi-a` — ancestor of `origin/main`; no replay.
- `wt/pi-b` — ancestor of `origin/main`; no replay.
- `wt/pi-c` — ancestor of `origin/main`; keep local CA placeholder and lockfile untracked.
- `wt/pi-d` — ancestor of `origin/main`; no replay.
- `xc/pi-a` — canonical report already present; retain branch, no duplicate root file.
- `xc/pi-b` — canonical report already present; retain branch, no duplicate root file.
- `xc/pi-c` — canonical report already present; retain branch, no duplicate root file.
- `xc/pi-d` — canonical report already present; retain branch, no duplicate root file.
- `release/studio-git-ui-20261120` — equal to pre-migration main `697291a`; now an ancestor of published migration main. Retain historical branch.
- `origin/main` — canonical GitHub main.
- `origin/release/studio-git-ui-20261120` — equal to pre-migration main `697291a`; now an ancestor. No unique content.
- `origin/integration/clone-progress-native-20261121` — ancestor of main; no replay.
- `origin/integration/git-ci` — ancestor of main; no replay.
