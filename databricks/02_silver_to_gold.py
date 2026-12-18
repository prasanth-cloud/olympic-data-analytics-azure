# Databricks notebook source
# Olympic Data Analytics — Silver to Gold: curated analytics tables (Delta Lake)

from pyspark.sql import functions as F

SILVER = "/mnt/olympics/silver"
GOLD = "/mnt/olympics/gold"

medals = spark.read.format("delta").load(f"{SILVER}/medals")
athletes = spark.read.format("delta").load(f"{SILVER}/athletes")
entries = spark.read.format("delta").load(f"{SILVER}/entriesgender")

# Medal tally by country
medal_tally = medals.orderBy(F.desc("Total"))
medal_tally.write.format("delta").mode("overwrite").save(f"{GOLD}/medal_tally_by_country")

# Athletes by country and discipline
athletes_by_country = (
    athletes.groupBy("Country", "Discipline").count()
    .withColumnRenamed("count", "athlete_count")
    .orderBy(F.desc("athlete_count"))
)
athletes_by_country.write.format("delta").mode("overwrite").save(f"{GOLD}/athletes_by_country_discipline")

# Gender participation by discipline
gender = entries.select("Discipline", "Female", "Male", "Total").orderBy(F.desc("Total"))
gender.write.format("delta").mode("overwrite").save(f"{GOLD}/gender_participation_by_discipline")

print("Gold tables written:", medal_tally.count(), athletes_by_country.count(), gender.count())
