# Olympic Data Analytics — Azure End-to-End Data Engineering Project

An end-to-end data engineering project on Microsoft Azure that ingests Olympic Games data, transforms it with Azure Databricks and Apache Spark, models it for analytics in Azure Synapse, and serves reporting through Power BI.

## Architecture

```
GitHub / Kaggle (raw Olympic datasets)
        |
        v
Azure Data Factory  ---- pipelines copy raw files
        |
        v
Azure Data Lake Storage Gen2  (raw / bronze zone)
        |
        v
Azure Databricks (PySpark)  ---- cleansing, transformation, Delta Lake tables
        |
        v
Azure Synapse Analytics  ---- curated SQL tables and views
        |
        v
Power BI  ---- dashboards and reporting
```

## Azure services used

- **Azure Data Factory (ADF)** — ingestion pipelines that copy the raw Olympic datasets (athletes, coaches, medals, entries by gender, teams) from the source into ADLS Gen2.
- **Azure Data Lake Storage Gen2 (ADLS Gen2)** — raw and curated storage zones.
- **Azure Databricks** — PySpark notebooks that cleanse, transform, and write Delta Lake tables; Spark SQL for analysis.
- **Delta Lake** — ACID tables with schema enforcement for the curated layer.
- **Azure Synapse Analytics** — serverless/dedicated SQL over the curated data for analytics queries.
- **Power BI** — reporting layer on top of Synapse.

## Datasets

Tokyo Olympics datasets (Kaggle): `athletes.csv`, `coaches.csv`, `medals.csv`, `entriesgender.csv`, `teams.csv` — roughly 11,000 athletes across 47 disciplines and 743 teams.

## Repository layout

- `adf/` — Azure Data Factory pipeline definitions (JSON) for ingestion into ADLS Gen2.
- `databricks/` — PySpark transformation notebooks (bronze → silver → gold, Delta Lake).
- `synapse/` — Synapse SQL scripts for curated tables, views, and analytics queries.
- `powerbi/` — notes on the Power BI reporting model.
- `data/` — dataset descriptions and source links.

## Key transformations

- Standardized country/team names and discipline labels across datasets.
- Medal tally by country, discipline, and gender.
- Athlete/coach counts by country and discipline.
- Gender participation analysis by discipline.
- Curated gold tables modeled for BI consumption.

## Author

Prasanth Bugga — Data Engineer focused on Azure Databricks, PySpark, Delta Lake, and Unity Catalog.
GitHub: https://github.com/prasanth-cloud
LinkedIn: https://www.linkedin.com/in/prasanth-bugga
