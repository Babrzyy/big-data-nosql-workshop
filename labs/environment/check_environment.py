"""Quick check of the course image (about 30 s): versions, Spark with Delta Lake, and the same table read in DuckDB.

Usage: python labs/environment/check_environment.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def java_version():
    result = subprocess.run(["java", "-version"], capture_output=True, text=True)
    return (result.stderr or result.stdout).splitlines()[0]


def main():
    import delta  # noqa: F401  (checks that delta-spark is importable)
    import duckdb
    import pandas
    import polars
    import pyarrow
    import pyspark
    from importlib.metadata import version

    print(f"Python      {sys.version.split()[0]}")
    print(f"Java        {java_version()}")
    print(f"PySpark     {pyspark.__version__}")
    print(f"delta-spark {version('delta-spark')}")
    print(f"DuckDB      {duckdb.__version__}")
    print(f"Polars      {polars.__version__}")
    print(f"pandas      {pandas.__version__}")
    print(f"pyarrow     {pyarrow.__version__}")

    from delta import configure_spark_with_delta_pip
    from pyspark.sql import SparkSession

    workdir = Path(tempfile.mkdtemp(prefix="bda-check-"))
    try:
        builder = (SparkSession.builder.master("local[*]").appName("environment-check")
                   .config("spark.sql.session.timeZone", "UTC")
                   .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
                   .config("spark.sql.catalog.spark_catalog",
                           "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
        spark = configure_spark_with_delta_pip(builder).getOrCreate()
        print(f"Spark: {spark.sparkContext.defaultParallelism} cores, UI: {spark.sparkContext.uiWebUrl}")

        table = str(workdir / "test_delta")
        spark.range(1000).withColumnRenamed("id", "x").write.format("delta").save(table)
        spark.range(1000, 1500).withColumnRenamed("id", "x").write.format("delta").mode("append").save(table)
        n_spark = spark.read.format("delta").load(table).count()
        n_versions = spark.sql(f"DESCRIBE HISTORY delta.`{table}`").count()
        spark.stop()

        con = duckdb.connect()
        con.execute("LOAD delta")
        n_duckdb = con.execute(f"SELECT count(*) FROM delta_scan('{table}')").fetchone()[0]

        print(f"Delta: Spark sees {n_spark} rows in {n_versions} versions, DuckDB sees {n_duckdb}")
        assert n_spark == n_duckdb == 1500, "Spark and DuckDB see different row counts"
        print("OK: environment ready for the labs")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
