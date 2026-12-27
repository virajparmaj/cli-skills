"""Local aggregate estimates. No raw prompts or commands are returned."""
import argparse
import collections
import datetime as dt
import itertools
import json
import os
from pathlib import Path
import re
import sqlite3

READ = re.compile(r"\b(cat|head|tail|sed|awk|less|bat|read_text|readFileSync)\b")
PATH = re.compile(r"(?:^|[/\s'\"~])([a-z0-9][a-z0-9-]*)/SKILL\.md\b")
MENTION = re.compile(r"(?<![\w$])\$([a-z][a-z0-9]*(?:-[a-z0-9]+)*)\b")


def connect(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def inside(folder, root):
    return folder == root or root in folder.parents


def measure(state, history, since=0, period="month", project=None, exclude=(), installed=()):
    reads = collections.defaultdict(set)
    mentions = collections.defaultdict(set)
    periods = collections.defaultdict(lambda: collections.defaultdict(set))
    pairs = collections.Counter()
    skipped = 0
    threads = state.execute("SELECT id,cwd FROM threads WHERE source IN ('vscode','cli','exec')")
    for thread, cwd in threads:
        folder = Path(cwd)
        if (project and not inside(folder, project)) or any(inside(folder, x) for x in exclude):
            continue
        seen = set()
        rows = history.execute("""
          SELECT item_type,created_at_ms,item_json FROM thread_items
          WHERE thread_id=? AND created_at_ms>=?
          AND item_type IN ('userMessage','commandExecution')
        """, (thread, since))
        for kind, timestamp, raw in rows:
            day = dt.date.fromtimestamp(timestamp / 1000).isoformat()
            group = day[:7] if period == "month" else dt.date.fromisoformat(day).strftime("%G-W%V")
            bucket = periods[group]
            try:
                item = json.loads(raw)
            except json.JSONDecodeError:
                skipped += 1
                continue
            if kind == "userMessage":
                bucket["prompt_days"].add(day)
                for part in item.get("content", []):
                    for name in MENTION.findall(part.get("text", "")):
                        mentions[name].add((thread, day))
            elif item.get("exitCode") == 0:
                bucket["command_days"].add(day)
                command = item.get("command", "")
                if READ.search(command):
                    for name in PATH.findall(command):
                        reads[name].add((thread, day))
                        seen.add(name)
                        bucket[name].add(day)
        pairs.update(itertools.combinations(sorted(seen), 2))

    def totals(records):
        return {"threads": len({x for x, _ in records}), "days": len({d for _, d in records}),
                "first": min(d for _, d in records), "last": max(d for _, d in records)}

    return {"reads": {k: totals(v) for k, v in reads.items()},
            "mentions": {k: totals(v) for k, v in mentions.items()
                         if "-" in k or k in installed or k in reads},
            "period_days": {p: {k: len(v) for k, v in bucket.items()} for p, bucket in periods.items()},
            "co_read_threads": [[a, b, n] for (a, b), n in pairs.most_common(20)],
            "invalid_json": skipped}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path(os.getenv("CODEX_HOME", "~/.codex")).expanduser())
    parser.add_argument("--days", type=int, default=0)
    parser.add_argument("--period", choices=["week", "month"], default="month")
    parser.add_argument("--project", type=Path)
    parser.add_argument("--exclude", type=Path, action="append", default=[])
    args = parser.parse_args()
    if args.days < 0:
        parser.error("days must be nonnegative")
    start = dt.date.today() - dt.timedelta(days=max(0, args.days - 1))
    since = int(dt.datetime.combine(start, dt.time()).timestamp()*1000) if args.days else 0
    installed = {p.parent.name for root in (args.home / "skills", Path.home() / ".agents/skills")
                 for p in root.glob("*/SKILL.md")}
    try:
        result = measure(connect(args.home / "state_5.sqlite"),
                         connect(args.home / "thread_history_1.sqlite"), since, args.period,
                         args.project.resolve() if args.project else None,
                         [x.resolve() for x in args.exclude], installed)
    except sqlite3.Error as error:
        parser.error(f"Local history unavailable or schema incompatible: {error}")
    print(json.dumps(result, sort_keys=True, indent=2))
