# Databricks notebook source
# Olympic Data Analytics — Bronze to Silver transformations (PySpark / Delta Lake)

from pyspark.sql import functions as F

RAW = "/mnt/olympics/raw"
SILVER = "/mnt/olympics/silver"

datasets = ["athletes", "coaches", "medals", "entriesgender", "teams"]

for name in datasets:
    df = (
        spark.read.option("header", True).option("inferSchema", True)
        .csv(f"{RAW}/{name}.csv")
    )
    # Trim string columns and drop fully-empty rows
    for col, dtype in df.dtypes:
        if dtype == "string":
            df = df.withColumn(col, F.trim(F.col(col)))
    df = df.dropna(how="all").dropDuplicates()
    (
        df.write.format("delta").mode("overwrite")
        .option("overwriteSchema", "true")
        .save(f"{SILVER}/{name}")
    )
    print(name, df.count())
