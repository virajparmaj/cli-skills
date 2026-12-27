---
name: v-resume-project
description: "Where did we leave off, what's pending, or continue this project after a break. Recover verified working context for the current repository."
---

# Resume a project

Identify the checkout, branch, worktree and the last requested milestone. Read applicable project instructions. Start with a small local snapshot, skipping Git commands for unversioned work.

    git status --short --branch
    git log -6 --format='%h %ad %s' --date=short
    git diff --stat
    git diff --cached --stat

Check the latest relevant handoff, issue or phase file and the last known test result. Use only available conversation context tied to this project. Treat prior claims and old checklists as leads. Verify each consequential item against current code, accepted criteria or a recent run on the same state. Distinguish uncommitted work, committed work, pushed work and live deployments.

For a status request, give a short read-only handoff with evidence for completed work, current edits, pending work, blockers and the best next action. Mark missing evidence unknown. Protect unrelated edits. For “continue”, carry the last clearly authorized task forward through its checks. Resolve competing goals with the user only when evidence cannot identify the target. Do not infer permission to publish from a handoff.
