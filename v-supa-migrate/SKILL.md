---
name: v-supa-migrate
description: "Draft one Supabase SQL migration from a requested schema change, using existing history, explicit RLS access rules, rollback notes, and a typed-client sync action. Does not apply migrations."
---

# Supabase Migration Draft

Generate one correctly named Supabase migration file — DDL + RLS stubs + optional trigger + rollback — plus a strict summary, from a plain-English schema change.

## Evidence and execution

Read relevant migrations in order, including later ALTER/DROP statements, before choosing names, ownership columns, or policy predicates. The inventory is a rough index, not the current schema. Draft only; remote application is a separate action.

Resolve bundled `scripts/` and `references/` from the directory containing this `SKILL.md`, and pass the target repository explicitly. If a helper cannot run, inspect the relevant source directly and state the remaining verification gap. Stop after the requested deliverable and applicable checks are complete.

## Quick flow

1. Run `scripts/next-migration.sh <repo-path>` FIRST to gather deterministic facts:
   - the migrations directory and existing history
   - the naming style in use (UTC timestamp `20260228000000_` vs sequential `001_`)
   - the proposed filename pattern and version prefix
   - a rough current **table inventory** (from `CREATE TABLE` across history)
   - whether `public.update_updated_at_column()` already exists (reuse vs recreate)
   - the typed-client types file to keep in sync (e.g. `src/integrations/supabase/types.ts` or `src/lib/supabase.ts`)
2. Parse the requested change into one of: **new table**, **add column(s)**, **add index**, **alter/backfill**, or **new policy**. Match against the table inventory so you reference real tables and do not recreate existing ones.
3. Draft the migration body following [references/migration-template.md](references/migration-template.md). Match the actual schema and access model. For an owner-scoped example use these conventions:
   - for owner access verify the actual owner key, SELECT scope, UPDATE old-row visibility and new-row checks. Keep tenant and shared access rules distinct.
   - policy naming `"<table>_<action>"` and `"<table>_<action>_own"`
   - reuse a verified timestamp trigger function when compatible. For a new function that only sets NEW.updated_at use invoker privileges.
   - every migration ends with a `-- ROLLBACK` comment block documenting reversal
4. For a file request substitute the descriptive slug, recheck version uniqueness against current history and create one new file without overwriting a migration. For a preview or SQL-only request return the proposed SQL without writing.
5. Decide the **types action** (regenerate / no change) and flag any **destructive** statement.
6. Emit the strict summary below.

## Output contract (strict)

After writing the migration file, output exactly two things and nothing else:

1. The full migration SQL in one fenced ```sql code block (the same content written to disk).
2. One fenced summary block in this exact shape:

```text
filename       : <migrations dir>/<exact filename>
tables touched : <comma-separated real table names>
RLS policies   : <count> added (<policy names, or "none — RLS unchanged">)
trigger        : <"updated_at trigger added" | "none">
types action   : <"regenerate — <types file path>" | "no change">
destructive    : <"⚠ <statement>" per line, or "none">
```

- `tables touched` must name existing tables verified from history or new tables explicitly introduced by the requested change. Do not require a new table to already exist in the inventory.
- Any `DROP`, `ALTER ... DROP`, `TRUNCATE`, `ALTER COLUMN ... NOT NULL` on an existing populated column, or type-narrowing change is **destructive** — list each with a one-line warning describing the data risk.
- `types action` is `regenerate` whenever a table or column changed shape; `no change` only for policy/index/comment-only migrations.
- Do not add prose, checklists, or next-step advice outside these two blocks.

## Idempotency and safety defaults

- Prefer `IF NOT EXISTS` on `CREATE TABLE`, `CREATE INDEX`, and `ADD COLUMN` so re-runs are safe.
- New columns on existing tables default to nullable (or supply a `DEFAULT`); never add a bare `NOT NULL` column to a populated table without a backfill + separate `SET NOT NULL` — flag it destructive if requested.
- Enable RLS on every new table. A new table with no policies is a silent lockout — always add at least a select policy or explicitly note "intentionally locked, no policies".

## No migrations directory / first migration

- If the script reports no `supabase/migrations/`, create the file at `supabase/migrations/` with a UTC-timestamp name and say so in the summary's `filename` line.
- If there is no history, this is the first migration: include the shared `update_updated_at_column()` function definition (not just the trigger) when an `updated_at` column is used.
- If no typed-client file is found and schema shape changes, set `types action` to `regenerate — destination not detected`. A missing types file does not make a schema change type-neutral; do not invent a path.

## Boundary

This skill only drafts and writes the migration file. It does not run `supabase db push`, does not audit existing RLS correctness (use v-auth or v-security for that), and does not review serving/ML backends (use v-ml).

See [references/migration-template.md](references/migration-template.md) for the exact SQL block templates and RLS patterns, and [references/type-sync.md](references/type-sync.md) for the typed-client regeneration steps.
