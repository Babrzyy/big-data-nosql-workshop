"""Shared settings for L1: months, paths and the date range."""
import os
from datetime import datetime
from pathlib import Path

# The data is shared by all labs: labs/data (override with the BDA_DATA environment variable).
DATA = Path(os.environ.get("BDA_DATA", Path(__file__).resolve().parents[2] / "data"))
ZONES = DATA / "taxi_zone_lookup.csv"
MONTHS = [
    "2024-04", "2024-05", "2024-06", "2024-07", "2024-08", "2024-09",
    "2024-10", "2024-11", "2024-12", "2025-01", "2025-02", "2025-03",
]
COLUMNS = ["tpep_pickup_datetime", "PULocationID", "fare_amount", "trip_distance"]


def files(n):
    """Paths to the first n months of the course window (n = 1, 3 or 12)."""
    return [str(DATA / f"yellow_tripdata_{m}.parquet") for m in MONTHS[:n]]


def date_range(n):
    """Start of the first month and start of the month after the last one (interval [start, end))."""
    start = datetime.strptime(MONTHS[0], "%Y-%m")
    last = datetime.strptime(MONTHS[n - 1], "%Y-%m")
    end = last.replace(year=last.year + last.month // 12, month=last.month % 12 + 1)
    return start, end
