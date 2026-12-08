"""Downloads 12 months of yellow taxi trips (Apr 2024 – Mar 2025) and the TLC zone table into labs/data.

Usage (from the repository root): python labs/environment/download_data.py
The BDA_DATA environment variable sets another target directory.
"""
import os
import shutil
import urllib.request
from pathlib import Path

DATA = Path(os.environ.get("BDA_DATA", Path(__file__).resolve().parents[1] / "data"))   # labs/data
ZONES = DATA / "taxi_zone_lookup.csv"
MONTHS = [
    "2024-04", "2024-05", "2024-06", "2024-07", "2024-08", "2024-09",
    "2024-10", "2024-11", "2024-12", "2025-01", "2025-02", "2025-03",
]
BASE_URL = "https://d37ci6vzurychx.cloudfront.net"


def download(url, target):
    if target.exists() and target.stat().st_size > 0:
        return
    print("downloading", target.name, flush=True)
    partial = target.with_suffix(target.suffix + ".part")
    # The User-Agent header keeps the server from rejecting plain requests.
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request) as response, open(partial, "wb") as f:
        shutil.copyfileobj(response, f)
    partial.rename(target)  # an interrupted download never leaves a broken file behind


if __name__ == "__main__":
    DATA.mkdir(parents=True, exist_ok=True)
    for m in MONTHS:
        name = f"yellow_tripdata_{m}.parquet"
        download(f"{BASE_URL}/trip-data/{name}", DATA / name)
    download(f"{BASE_URL}/misc/taxi_zone_lookup.csv", ZONES)
    print("data in", DATA)
