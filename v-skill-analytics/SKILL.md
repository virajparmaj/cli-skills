---
name: v-skill-analytics
description: "Which Codex skills do I use, what overlaps, and what is missing? Count local skill reads and explicit mentions across lifetime or a time window."
---

# Measure local usage

Use only for an authorized history analysis. From this directory run

    python3 scripts/usage.py
    python3 scripts/usage.py --days 30 --period week
    python3 scripts/usage.py --project /absolute/project --period month

The helper opens local Codex SQLite files read-only and emits aggregates only. If versions differ, inspect column metadata first. Never modify databases. Filter projects before reading content. Exclude skill maintenance checkouts when estimating everyday usage via --exclude. Compare distinct local days and conversations, not raw tool call counts. Successful commands referencing a skill file are read candidates. Explicit $names may be discussions. Neither establishes workflow completion or automatic selection. Report missing command periods and coverage separately. Check actual task outcomes on a scoped sample only when authorized.

For personal skills use the installer preview to find available names and check git history for introduction dates. Distinguish retired aliases from current names. Compare like periods after introduction and note incomplete weeks or months. Use co-reads to inspect shared decisions before recommending a merge. Compare descriptions and representative user requests for unmet needs. Estimate instruction overhead with file bytes or a named tokenizer and label it an estimate. Check duplicate installations by declared name and resolved path, grouping symlinks to one source. Avoid exporting messages, project identifiers or paths.
