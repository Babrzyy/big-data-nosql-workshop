#!/usr/bin/env bash
# Runs once after the codespace is created (postCreateCommand).
set -euo pipefail
cd "$(dirname "$0")/../.."

mkdir -p labs/data labs/tables
python labs/environment/check_environment.py

cat <<'TXT'

The Big Data Analytics course environment is ready.
  1. Data (about 700 MB, once for the whole course):  python labs/environment/download_data.py
  2. Lab instructions:                                 labs/README.md
  3. The Spark UI shows up in the PORTS tab as port 4040 once a Spark session starts.
TXT
