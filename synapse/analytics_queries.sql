-- Olympic Data Analytics — Azure Synapse Analytics queries over curated Delta/Parquet data

-- Top 10 countries by total medals
SELECT TOP 10 TeamCountry, Gold, Silver, Bronze, Total
FROM dbo.MedalTally
ORDER BY Total DESC;

-- Athlete count by country and discipline
SELECT Country, Discipline, COUNT(*) AS athlete_count
FROM dbo.Athletes
GROUP BY Country, Discipline
ORDER BY athlete_count DESC;

-- Gender participation by discipline
SELECT Discipline, Female, Male, Total,
       CAST(Female AS FLOAT) / NULLIF(Total, 0) AS female_share
FROM dbo.EntriesGender
ORDER BY Total DESC;

-- Coaches by country
SELECT Country, Discipline, COUNT(*) AS coach_count
FROM dbo.Coaches
GROUP BY Country, Discipline
ORDER BY coach_count DESC;
