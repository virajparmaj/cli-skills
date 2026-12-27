import runpy
import tempfile
import unittest
from pathlib import Path

import pandas as pd

module = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/compare.py"))
read, compare = module["read"], module["compare"]


class SnapshotTests(unittest.TestCase):
    def test_order_and_null_transitions(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, new = Path(tmp)/"a.csv", Path(tmp)/"b.csv"
            old.write_text("id,value\n01,\n1,3\n2,\n3,NA\n")
            new.write_text("id,value\n1,\n01,6\n2,\n4,NA\n")
            for ext in ("csv", "parquet"):
                if ext == "parquet":
                    for path in (old, new):
                        read(path).to_parquet(path.with_suffix(".parquet"))
                    old, new = old.with_suffix(".parquet"), new.with_suffix(".parquet")
                result = compare(read(old), read(new), ["id"])
                self.assertEqual([result[k] for k in ("added", "removed", "changed", "unchanged")],
                                 [1, 1, 2, 1])
                self.assertEqual(result["old"]["null_rate"]["value"], 0.5)

    def test_composite_keys_and_schema(self):
        a = pd.DataFrame({"id": [1, 1], "year": [1, 2], "v": [3, 4]})
        b = a.iloc[::-1].assign(extra=True)
        self.assertTrue(compare(a, b, ["id"])["status"].startswith("blocked"))
        self.assertEqual(compare(a, b, ["id", "year"])["unchanged"], 2)
        self.assertEqual(compare(a, b, [])["added_columns"], ["extra"])
        self.assertEqual(compare(a, b, [])["status"], "profile only")

    def test_missing_and_incompatible_keys(self):
        a = pd.DataFrame({"id": [1]})
        for value in [None, "1"]:
            b = pd.DataFrame({"id": [value]})
            self.assertTrue(compare(a, b, ["id"])["status"].startswith("blocked"))
        with self.assertRaises(ValueError):
            compare(a, a, ["missing"])

    def test_invalid_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"input.csv"
            for content in ("id,id\n1,2", "id,val\n1,2,3"):
                path.write_text(content)
                with self.assertRaises(ValueError):
                    read(path)
