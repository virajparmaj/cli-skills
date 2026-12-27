---
name: v-git-multi
description: "Group intended Git changes into coherent commits in Veer's format. Draft commands when requested; execute only requested commit/push operations. Use v-git for one commit."
---

# Multi-Commit Splitter

Read the [Personal project push policy](../v-git/references/push-policy.md) for staging, destination, checks and remote verification. Resolve from the real skill directory. If unavailable, use the active project policy and verify scope, identity and destination before any write.

Split independent changes in Veer's format. Use the paste-ready block only for drafts.

This skill extends [v-git](../v-git/SKILL.md) from one commit to N. The per-commit title/body format is identical — reuse it, do not fork it.

## Evidence and execution

Read the relevant diffs before grouping. Keep a feature with the tests, styles, configuration, or types it needs to be valid; split independent concerns rather than splitting by file extension.

Resolve bundled `scripts/` and `references/` from the directory containing this `SKILL.md`, and pass the target repository explicitly. If a helper cannot run, inspect the relevant source directly and state the remaining verification gap. Stop after the requested deliverable and applicable checks are complete.

## Quick flow

1. Run `scripts/cluster-git-changes.sh <repo-path>` (default `.`) to gather the full manifest: every staged, unstaged, and untracked file with its stage, status, extension class (`src`/`test`/`docs`/`config`/`style`/`asset`/`other`), top-level directory, rename pairs, and diffstat. The model does the grouping; the script does all the fact-gathering.
2. Split only independent concerns, usually into 2-5 commits. Keep changes needed for one behavior together: source with its tests/styles, a migration with generated types, a manifest with its lockfile, and both sides of a rename. Do not split by file extension or force a minimum count. Preserve unrelated changes outside the selected task.
3. For each bucket pick one type (`chore`, `feat`, `fix`, `docs`, `refactor`, `test`, `style`) and write a `<type> : <4-5 word summary>` title plus `- ` bullets, following [references/multi-commit-rules.md](references/multi-commit-rules.md).
4. Order the commits so dependencies come first (config/deps before code that uses them; source with its regression tests; feature before independent docs).
5. For draft commands, use the Output contract below. For an explicit commit/push request, execute the operation under the Personal project push policy and report the result.

## Reconcile the split

Compare staged and working hunks separately for shared paths. Keep generated output with its source and dependencies with their first consumer. When a split would leave a broken intermediate state, combine those changes. Before each commit check the proposed tree against its parent. Afterwards compare the original intended hunks with the actual cumulative diff, inspect remaining changes and verify no unrelated edits entered the sequence before pushing.

## Execution versus draft output

Before committing, verify both effective author and committer are `virajparmaj <viraj.parmaj89@gmail.com>`. Use the existing GitHub authentication and omit AI attribution. Preserve unrelated staged changes; stage only intended paths/hunks and review `git diff --cached` before each commit. Quote shell paths and message text safely, including literal `$`, backticks, and quotes.

When the user requests a commit/push operation, execute it under the policy above and briefly report the actual commit and push result. The fenced-block contract below applies only when the user asks for a draft or paste-ready commands. Before committing, prepare or verify the selected branch. With a clean working tree, skip the commit and push any intended existing commits; do not manufacture an empty commit. Examples below assume a personal project already on `main` with `origin` verified as its push remote; substitute the actual configured push remote, and use the contribution branch/remote for exceptions.

## Output contract (drafts)

- Output exactly ONE fenced `bash` code block. Nothing before or after it — no prose, no headings.
- For each commit bucket, in dependency order:
  1. `git add <explicit space-separated file list>` — every path from the manifest, quoted if it contains spaces. Never `git add .`, never `git add -A`, never a bare directory unless every file under it belongs to this one commit.
  2. a blank line, then `git commit -m "<type> : <short summary 4-5 words max>" \` followed by a single `-m` holding all change groups as `- ` prefixed lines in one multiline string (closing `"` on the last bullet line).
  3. a blank line separating this commit from the next `git add`.
- After the last commit, a blank line, then one push: `git push <verified-push-remote> main` for personal projects, or the verified contribution branch/remote for an exception.
- Every intended file or hunk is assigned once. Unrelated changes remain untouched; record shared-file hunks explicitly when paths alone cannot separate concerns.
- Each bullet = one change group (<=6 words, rough grammar OK). All bullets for a commit go in ONE `-m`.

Example structure (two commits):
```bash
git add src/lib/api.ts src/services/scoring.ts

git commit -m "feat : add scoring endpoint client" \
  -m "- typed api wrapper
- scoring service call
- error handling"

git add README.md notes/06_api_contracts.md

git commit -m "docs : document scoring api" \
  -m "- usage example
- request response shapes"

git push origin main
```

## Single-commit fallback

For one coherent change use a single commit without rerouting. For drafts only, use one block as below.

```bash
git add src/lib/api.ts src/services/scoring.ts

git commit -m "feat : add scoring endpoint client" \
  -m "- typed api wrapper
- scoring service call
- error handling"

git push origin main
```

Even in the fallback, list files explicitly rather than `git add .`, since the manifest gives you the exact set.

## Empty repo changes

For a draft-only request with no changes, say `No changes to commit.` Do not create or propose an empty commit. For a requested push, inspect intended existing commits and push them under the policy above.

## Edge cases

- **Renames:** put the OLD -> NEW pair in one commit; `git add` the new path (and the old path if `git status` still lists it) so the rename is recorded atomically.
- **Untracked binaries/assets:** group under an `asset`/`chore` commit unless they are integral to a feature bucket.
- **Deleted files:** stage them in the commit that removes the related feature; `git add <path>` also stages deletions.
- **Lockfiles:** keep `package-lock.json` / `pnpm-lock.yaml` / `poetry.lock` in the same commit as the manifest change that caused them, or a lone `chore : update lockfile`.

## Boundary with other skills

- For a **single** commit message, use `v-git`.
- This skill is the only one that assigns files to multiple commits and sequences them. It reuses v-git's title/body format verbatim via [references/multi-commit-rules.md](references/multi-commit-rules.md).

See [references/multi-commit-rules.md](references/multi-commit-rules.md) for the exact per-commit format and grouping rubric this skill follows.
