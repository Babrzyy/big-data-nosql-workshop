"""Runs at image build time: downloads the Delta Lake jars into the Ivy cache and the DuckDB delta extension."""
import duckdb
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession

builder = (SparkSession.builder.master("local[1]").appName("warm-cache")
           .config("spark.ui.enabled", "false")
           .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
           .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
spark = configure_spark_with_delta_pip(builder).getOrCreate()
print("Spark", spark.version, "with Delta Lake ready")
spark.stop()

con = duckdb.connect()
for extension in ("delta", "icu"):
    con.execute(f"INSTALL {extension}")
print("DuckDB", duckdb.__version__, "with the delta extension ready")
