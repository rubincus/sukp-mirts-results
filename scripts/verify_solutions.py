"""Checks the package: file sums, and the profit and weight of every solution.

  python scripts/verify_solutions.py [folder with the 132 published instances]

Python 3.9 or later and NumPy. The published instances are optional; their solutions are skipped when the folder is not given.
A published instance is recognized by the SHA-256 of its uncompressed file, whatever its name or folder.
"""
from collections import defaultdict
from pathlib import Path
import csv
import gzip
import hashlib
import json
import re
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent.parent


def read(data):
    """profits, weights, matrix (items x elements) and capacity of an instance file"""
    cut = re.search(rb"Relation\s+mat[a-z]*\s*:?", data)
    head = data[:cut.start()].decode("ascii")
    m, n, capacity = map(int, re.search(r"m\s*=\s*(\d+)\s+n\s*=\s*(\d+)\s+knapsack\s+size\s*=\s*(\d+)", head).groups())
    _, profits, weights = re.split(r"The\s+(?:profit|weight)\s+of\s+\d+\s+(?:items|elements)\s*:?", head)
    a = np.frombuffer(data, np.uint8, offset=cut.end())
    a = a[(a == 48) | (a == 49)] - 48
    p, w = np.array(profits.split(), np.int64), np.array(weights.split(), np.int64)
    assert len(p) == m and len(w) == n and len(a) == m * n
    return p, w, a.reshape(m, n).astype(bool), capacity


def main():
    listed = json.loads((ROOT / "PUBLIC_EXPORT_MANIFEST.json").read_text(encoding="utf-8"))["files"]
    for f in listed:
        assert hashlib.sha256((ROOT / f["path"]).read_bytes()).hexdigest() == f["sha256"], f["path"]
    print(len(listed), "files have the listed SHA-256")
    index = {(r["set"], r["instance"]): r for r in csv.DictReader(open(ROOT / "data/instances.csv", encoding="utf-8"))}
    runs = defaultdict(list)
    for f in sorted((ROOT / "solutions").glob("runs_*.jsonl.gz")):
        lines = [json.loads(line) for line in gzip.decompress(f.read_bytes()).decode("utf-8").splitlines()]
        rows = list(csv.DictReader(open(ROOT / "data" / (f.name[:-9] + ".csv"), encoding="utf-8")))
        same = [c for c in rows[0] if c in lines[0]]
        assert [[str(r[c]) for c in same] for r in lines] == [[r[c] for c in same] for r in rows], f.name
        for r in lines:
            runs[r["set"], r["instance"]].append(r)
    best = {(r["set"], r["instance"]): r for r in json.loads((ROOT / "solutions/best_known_solutions.json").read_text(encoding="utf-8"))}
    given = {}
    if len(sys.argv) > 1:
        for f in Path(sys.argv[1]).rglob("*.txt*"):
            data = gzip.decompress(f.read_bytes()) if f.suffix == ".gz" else f.read_bytes()
            given[hashlib.sha256(data).hexdigest()] = f
    checked = skipped = 0
    for key, row in index.items():
        path = ROOT / row["file"] if row["file"] else given.get(row["sha256"])
        todo = runs[key] + ([best[key]] if key in best else [])
        if path is None:
            skipped += len(todo)
            continue
        data = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"], key
        p, w, needs, capacity = read(data)
        assert capacity == int(row["capacity"])
        for r in todo:
            items = r["items"]
            value = r.get("solution_profit", r["profit"])
            assert len(set(items)) == len(items) and int(p[items].sum()) == value >= r["profit"], (key, r["profit"])
            assert int(w[needs[items].any(axis=0)].sum()) == r["weight"] <= capacity, (key, r["profit"])
            assert key not in best or value <= best[key]["profit"], key
        checked += len(todo)
    print(checked, "solutions have the stated profit and weight and fit in the capacity;", skipped, "skipped because their instance was not given")


if __name__ == "__main__":
    main()
