---
name: v-data-diff
description: "Compare two CSV or Parquet snapshots, reconcile a merge, find added, changed or lost records and check schema drift using stable keys."
---

# Reconcile two snapshots

Confirm snapshot order, grain and stable key from the schema or user. Use a project interpreter with pandas and PyArrow for Parquet. From this skill directory run

    python3 scripts/compare.py OLD NEW --key id --key date

Repeat --key for composite keys. Omit keys for a profile only. The helper reads local data in memory, preserves CSV text including leading zeroes and treats empty fields as missing. It compares exact values in common columns, excluding keys. CSV storage types differ from typed Parquet. Establish compatible types, time zones, currency units and tolerances before interpreting differences. Do not silently coerce identifiers.

Null or duplicate keys block row reconciliation. Report the counts and identify a valid grain before retrying. For larger-than-memory inputs use a project-local DuckDB full outer join after the same key checks. For merge audits verify source cardinality and reconcile counts and required numeric totals independently. Compare relevant category shares or numeric quantiles when drift matters, using the same denominator and missing-value rule.

Report schema additions/removals, type changes, null rates, added/removed/changed/unchanged counts and whether old + added − removed = new. State unverified checks. Keep raw rows local. Export only requested differences in the originating project.
