import json
from pathlib import Path
import runpy
import sqlite3
import unittest

measure = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/usage.py"))["measure"]


class UsageTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE threads(id, cwd, source);
            CREATE TABLE thread_items(thread_id, item_type, created_at_ms, item_json);
            INSERT INTO threads VALUES (1,'/work/site','cli'),(2,'/work/site-old','exec'),
              (3,'/work/site','subagent');
        """)

    def add(self, item, thread=1):
        kind = "userMessage" if "content" in item else "commandExecution"
        self.db.execute("INSERT INTO thread_items VALUES (?,?,?,?)",
                        (thread, kind, 1800000000000, json.dumps(item)))

    def test_read_and_mention_are_distinct(self):
        self.add({"content": [{"text": "private prompt $treg $v-dev $unknown $graphify"}]})
        for i in (1, 1, 2, 3):
            self.add({"command": "cat /skills/v-dev/SKILL.md graphify/SKILL.md", "exitCode": 0}, i)
        self.add({"command": "cat /skills/v-ui/SKILL.md", "exitCode": 1})
        result = measure(self.db, self.db, project=Path("/work/site"), installed={"treg"})
        self.assertEqual(set(result["mentions"]), {"v-dev", "treg", "graphify"})
        self.assertEqual(result["co_read_threads"], [["graphify", "v-dev", 1]])
        self.assertEqual(set(result["reads"]), {"graphify", "v-dev"})
        self.assertNotIn("private prompt", json.dumps(result))

    def test_time_and_project_filters(self):
        self.add({"command": "head ~/.codex/skills/v-dev/SKILL.md", "exitCode": 0})
        self.assertFalse(measure(self.db, self.db, since=1800000000001)["reads"])
        self.assertFalse(measure(self.db, self.db, exclude=[Path("/work")])["reads"])
        self.assertIn("-W", next(iter(measure(self.db, self.db, period="week")["period_days"])))
