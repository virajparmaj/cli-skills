# Commit Message Rules

## Personal project push policy

Follow the [shared push policy](push-policy.md). Use the command examples only for drafts and substitute the verified target.

Review this repository's current git changes (staged + unstaged + untracked) and write a short GitHub commit message.

Rules:

- Output one fenced `bash` code block with this structure: `git add -- <explicit intended paths>` (blank line), then `git commit -m "<type> : <short summary 4-5 words max>" \` followed by a single `-m` containing all change groups as `- ` prefixed bullet lines in one multiline string (closing `"` on the last bullet line), then a blank line, then `git push <verified-push-remote> main` for personal projects (or the verified contribution branch/remote for an exception).
- All change groups go in ONE `-m` argument — do not use separate `-m` per bullet. Each bullet starts with `- ` (≤6 words, rough grammar OK).
- All content lives inside the code block — no bullets or text outside.
- Focus on meaningful change groups, not file-by-file noise.
- Do not add any other text outside the code block.

Allowed types:

- `chore`
- `feat`
- `fix`
- `docs`
- `refactor`
- `test`
- `style`
