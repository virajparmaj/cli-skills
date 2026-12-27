"""Aggregate comparison of two local, in-memory snapshots."""
import argparse
import csv
import json
from pathlib import Path

import pandas as pd


def read(path):
    if not path.is_file():
        raise ValueError("Expected a local file")
    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    if path.suffix.lower() != ".csv":
        raise ValueError("Expected CSV or Parquet")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        header = next(csv.reader(handle), [])
        if not header or len(set(header)) != len(header) or not all(header):
            raise ValueError("CSV needs distinct nonempty headers")
        for row in csv.reader(handle):
            if row and len(row) != len(header):
                raise ValueError("CSV row width differs from header")
    return pd.read_csv(path, dtype="string", keep_default_na=False, na_values=[""])


def compare(old, new, keys):
    if len(keys) != len(set(keys)):
        raise ValueError("Repeat --key only for distinct columns")
    result = {}
    for label, frame in (("old", old), ("new", new)):
        if not frame.columns.is_unique or not set(keys).issubset(frame):
            raise ValueError(f"Check column names and keys in {label}")
        result[label] = {
            "rows": len(frame),
            "schema": {col: str(dtype) for col, dtype in frame.dtypes.items()},
            "null_rate": frame.isna().mean().to_dict() if len(frame) else None,
        }
        if keys:
            result[label].update(
                missing_key_rows=int(frame[keys].isna().any(axis=1).sum()),
                duplicate_key_rows=int(frame.duplicated(keys, keep=False).sum()),
            )
    result["added_columns"] = sorted(set(new) - set(old))
    result["removed_columns"] = sorted(set(old) - set(new))
    common = sorted(set(old) & set(new))
    result["type_changes"] = [c for c in common if old[c].dtype != new[c].dtype]
    if not keys:
        result["status"] = "profile only"
        return result
    if any(result[k][field] for k in ("old", "new")
           for field in ("missing_key_rows", "duplicate_key_rows")):
        result["status"] = "blocked by ambiguous keys"
        return result
    if set(keys).intersection(result["type_changes"]):
        result["status"] = "blocked by key type mismatch"
        return result
    a, b = old.set_index(keys), new.set_index(keys)
    shared = a.index.intersection(b.index, sort=False)
    changed = pd.Series(False, index=shared)
    counts = {}
    for col in sorted(set(common) - set(keys)):
        left, right = a.loc[shared, col], b.loc[shared, col]
        different = left.isna() ^ right.isna()
        present = left.notna() & right.notna()
        different.loc[present] = left[present].astype(object).ne(right[present].astype(object))
        counts[col] = int(different.sum())
        changed |= different
    result.update(status="compared", added=len(b)-len(shared), removed=len(a)-len(shared),
                  changed=int(changed.sum()), unchanged=len(shared)-int(changed.sum()),
                  changed_by_column=counts)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    parser.add_argument("--key", action="append", default=[])
    args = parser.parse_args()
    try:
        result = compare(read(args.old), read(args.new), args.key)
    except (ImportError, ValueError, OSError, TypeError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))
    return int(result["status"].startswith("blocked"))


if __name__ == "__main__":
    raise SystemExit(main())
