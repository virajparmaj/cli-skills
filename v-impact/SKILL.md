---
name: v-impact
description: "Will this break anything, what depends on this, or can we remove it? Trace the impact of a proposed change or actual diff before refactoring."
---

# Trace a change

Start from the named symbol, public behavior, schema field or changed hunks. For a diff include staged, unstaged and relevant new files. Establish the old and proposed contracts. Stay read-only for an assessment.

Use an existing Graphify graph when useful. Inspect its root, revision and source manifest if available. Compare recorded revision with HEAD and changed paths, including dirty and untracked source. If provenance is missing or inputs differ, label the graph uncertain and verify references directly. Never assume file age proves freshness. For requested graph refreshes use the installed graphify skill's incremental update where supported. Record revision and scoped dirty input hashes with the graph after a successful refresh when permitted. Avoid rebuilding for a simple lookup.

Search definitions and usages with literal project search and language tooling. Follow direct callers to reachable entry points. Check indirect routes such as registration tables, string keys, migrations, generated clients, configuration and downstream consumers only when implicated. Separate live callers from tests and examples. Check a representative call path against source even with a fresh graph.

Give the affected path from entry point to change with file locations, mandatory companion edits, compatibility risks, tests to rerun and unresolved external dependencies. If implementation is requested, use this map to scope edits and verify affected behavior. In reviews score verified bugs under the project policy.
