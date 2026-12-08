"""Checks whether all tools produced the same result for n months.

Usage: python compare.py <1|3|12>
Exit code 1 means the tools disagree.
"""
import sys

import pandas as pd

n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
reference = reference_tool = None
mismatch = False
for tool in ["pandas", "polars", "duckdb", "spark"]:
    try:
        df = pd.read_csv(f"results/{tool}_{n}.csv", keep_default_na=False)
    except FileNotFoundError:
        print(f"{tool:7} no result")
        continue
    df = df.astype({"hour": int}).sort_values(["Borough", "hour"], ignore_index=True)
    if reference is None:
        reference, reference_tool = df, tool
        print(f"{tool:7} reference (result rows: {len(df)}, trips: {df['trips'].sum():,})")
        continue
    matches = (
        len(df) == len(reference)
        and (df["Borough"] == reference["Borough"]).all()
        and (df["hour"] == reference["hour"]).all()
        and (df["trips"] == reference["trips"]).all()
        and ((df["avg_fare"] - reference["avg_fare"]).abs() < 1e-6).all()
    )
    mismatch |= not matches
    print(f"{tool:7} {'matches ' + reference_tool if matches else 'DIFFERS from ' + reference_tool}")
sys.exit(1 if mismatch else 0)
