"""Runs one tool for n months and prints a JSON line with the query time.

Usage: python run.py <pandas|polars|duckdb|spark> <1|3|12>
The module l1_<tool>.py is taken from the current directory: it must define query(n), which returns
a pandas DataFrame with the columns Borough, hour, trips, avg_fare, and may define prepare(),
which runs before the timed query (e.g. starting the Spark session).
"""
import importlib
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.getcwd())  # the l1_<tool>.py modules live in the directory we run from
tool, n = sys.argv[1], int(sys.argv[2])
module = importlib.import_module(f"l1_{tool}")
if hasattr(module, "prepare"):
    module.prepare()

t0 = time.perf_counter()
result = module.query(n)
elapsed = time.perf_counter() - t0

Path("results").mkdir(exist_ok=True)
result.to_csv(f"results/{tool}_{n}.csv", index=False)
print(json.dumps({
    "tool": tool,
    "months": n,
    "query_time_s": round(elapsed, 2),
    "trips": int(result["trips"].sum()),
}))
