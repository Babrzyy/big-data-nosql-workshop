"""Measures time and peak memory (RSS of the whole process tree, including Spark's JVM) for each tool.

Usage: python bench.py [tools...]   e.g. python bench.py pandas duckdb
The BDA_MONTHS variable limits the scales, e.g. BDA_MONTHS=1,3 python bench.py
Run it from the directory with your l1_pandas.py, l1_polars.py, l1_duckdb.py and l1_spark.py
(see run.py); logs/ and results/ are written there too.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import psutil

TOOLS = ["pandas", "polars", "duckdb", "spark"]
MONTHS = [int(m) for m in os.environ.get("BDA_MONTHS", "1,3,12").split(",")]
RUN = str(Path(__file__).with_name("run.py"))


def measure(tool, n, interval=0.05):
    Path("logs").mkdir(exist_ok=True)
    stdout_file = Path(f"logs/{tool}_{n}.out")
    stderr_file = Path(f"logs/{tool}_{n}.err")  # Spark logs go to a file so they do not block the pipe
    t0 = time.perf_counter()
    with open(stdout_file, "w") as out, open(stderr_file, "w") as err:
        proc = subprocess.Popen([sys.executable, RUN, tool, str(n)], stdout=out, stderr=err)
        parent, peak = psutil.Process(proc.pid), 0
        while proc.poll() is None:
            try:
                tree = [parent, *parent.children(recursive=True)]
                peak = max(peak, sum(p.memory_info().rss for p in tree))
            except psutil.Error:
                pass
            time.sleep(interval)
    total = time.perf_counter() - t0
    row = {"tool": tool, "months": n}
    if proc.returncode != 0:
        last_line = (stderr_file.read_text().strip().splitlines() or [f"exit code {proc.returncode}"])[-1]
        row["error"] = last_line[:120]
    else:
        row.update(json.loads(stdout_file.read_text().strip().splitlines()[-1]))
    row.update(total_time_s=round(total, 2), peak_memory_gb=round(peak / 1e9, 2))
    return row


if __name__ == "__main__":
    selected = sys.argv[1:] or TOOLS
    measurements = []
    for n in MONTHS:
        for tool in selected:
            row = measure(tool, n)
            print(row, flush=True)
            measurements.append(row)
    Path("results").mkdir(exist_ok=True)
    Path("results/measurements.json").write_text(json.dumps(measurements, indent=2))
