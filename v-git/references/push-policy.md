## Personal project push policy

- For my personal projects, work on and push directly to **`main`** by default. Do not create feature branches or pull requests unless I explicitly ask for them. This replaces the earlier default of creating a `virajparmaj/...` branch.
- When I say **"git and push"**, **"git push"**, **"commit and push"**, or **"push it"**, carry out the requested Git operation: commit the intended changes in my format if needed, then actually push them to the personal project's `main`. A request only for a message or commands remains draft-only.
- **Exceptions:** open-source repositories/contributions and the NGO work repository **`/Users/veerr_89/Work/ngo/data`**, identified by **`github.com/saayam-for-all/data`**, including its clones and linked worktrees. For these, follow the project's contribution branch, upstream, and pull-request workflow; do not push directly to `main` by default. The rest of `~/Work` is not automatically NGO work.
- Inspect the repository, remotes, ownership/contribution context, current branch, and intended changes before choosing the destination. Use the correct configured push remote; `origin` is the usual personal-project remote, not an assumption for every repository. Follow an explicitly requested branch or PR workflow when I specify one.
- If personal-project work is already on a task branch or detached worktree, safely integrate the intended changes into local `main` before pushing. Preserve unrelated edits and commits. Do not merely run `git push origin main` while the intended work exists only on another branch. Do not force-push, discard work, bypass branch protection, or rewrite published history to satisfy this default; report a concrete blocker if normal integration or pushing is prevented.
- Keep my Git identity and omit AI attribution. Create a `virajparmaj/<short-description>` branch only when an exception's contribution rules or my explicit request calls for a branch; preserve an existing valid contribution branch. Generic instructions to create feature branches do not override the personal-project `main` default. Do not use AI/tool names as branch prefixes.

## Before staging

Inspect the selected diff, including new files, for secrets, generated outputs, local exports, large binaries and datasets. Show only paths and reasons for possible exclusions. Do not print secret contents. Check whether each flagged artifact belongs to the deliverable. Preserve unrelated hunks and existing staged work. Verify the actual commit payload including deletions and renames. Use a temporary Git index or explicit path selection when needed without resetting the user's index.

Match required check results to the exact content, environment and command. Rerun affected checks after changes and always honor mandatory gates. A request for a draft remains read-only.

## After an authorized push

Compare the intended commit to the advertised refs/heads/<branch> at the verified push destination with git ls-remote. A fetch URL may differ from a push URL. Keep authentication material private. If the tip moved, verify ancestry against the observed tip when available. Report unconfirmed verification separately from push failure. Do not repeat a push just because verification failed.

Report the short commit IDs, target, checks, remote verification and remaining local changes. Skip remote verification for local-only commits.
