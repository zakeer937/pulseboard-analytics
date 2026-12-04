-- Query 1: Top 10 countries by average life expectancy
SELECT
    country,
    ROUND(AVG(life_expectancy), 2) AS avg_life_expectancy
FROM "Life Expectancy Data"
WHERE life_expectancy IS NOT NULL
GROUP BY country
ORDER BY avg_life_expectancy DESC
LIMIT 10;

-- Query 2: Bottom 10 countries by average life expectancy
SELECT
    country,
    ROUND(AVG(life_expectancy), 2) AS avg_life_expectancy
FROM "Life Expectancy Data"
WHERE life_expectancy IS NOT NULL
GROUP BY country
ORDER BY avg_life_expectancy ASC
LIMIT 10;

-- Query 3: Average global life expectancy by year
SELECT
    year,
    ROUND(AVG(life_expectancy), 2) AS avg_life_expectancy
FROM "Life Expectancy Data"
GROUP BY year
ORDER BY year ASC;

-- Query 4: Year-over-year trend for 3 countries
SELECT country, year, life_expectancy
FROM "Life Expectancy Data"
WHERE country IN ('Armenia', 'Cyprus', 'Oman') 
AND life_expectancy IS NOT NULL
ORDER BY country, year ASC;

--Query 4: Average Life Expectancy grouped by Status (Developed vs Developing)
SELECT
    status,
    ROUND (AVG(life_expectancy), 2) AS avg_life_expectancy
FROM "Life Expectancy Data"
WHERE life_expectancy IS NOT NULL
GROUP BY status;

--Query 5: Countries with the highest and lowest average years of schooling
--Highest schooling rate:
SELECT
    country, ROUND(AVG(schooling), 2) AS highest_avg_schooling
FROM "Life Expectancy Data"
WHERE schooling IS NOT NULL
GROUP BY country
ORDER BY highest_avg_schooling DESC
LIMIT 10;

--Lowest Schooling rate:
SELECT
    country, ROUND(AVG(schooling), 2) AS lowest_avg_schooling
FROM "Life Expectancy Data"
WHERE schooling IS NOT NULL
GROUP BY country
ORDER BY lowest_avg_schooling ASC
LIMIT 10;

--Query 7: Average schooling vs. average life expectancy, grouped by country
SELECT
    country, 
    ROUND(AVG(schooling), 2) AS avg_schooling,
    ROUND(AVG(life_expectancy), 2) AS avg_life_expectancy
FROM "Life Expectancy Data"
WHERE schooling IS NOT NULL
    AND life_expectancy IS NOT NULL
GROUP BY country
ORDER BY avg_life_expectancy DESC;

--Query8: Top 5 Countries by GDP, alongside their life Expectancy
SELECT
    country, life_expectancy, GDP
FROM "Life Expectancy Data"
GROUP BY country
ORDER BY GDP DESC
LIMIT 5;

--Query9: THe year with the biggest jump in global life expectancy
WITH yearly_avg AS (
    SELECT year, AVG(life_expectancy) as global_avg
    FROM "Life Expectancy Data" 
    GROUP BY year
)

SELECT year, global_avg,
    global_avg - LAG(global_avg) OVER (ORDER BY year) AS jump_from_previous_year
FROM yearly_avg
ORDER BY jump_from_previous_year DESC
LIMIT 1;

--QUERY10:  Countries with immunization (polio) coverage below 50%, with their life expectancy
-- Low immunization (Polio) and life expectancy
SELECT Country, Year, Polio AS immunization_polio, life_expectancy 
FROM "Life Expectancy Data"
WHERE Polio < 50
  AND life_expectancy IS NOT NULL
ORDER BY Polio ASC;

-- Query 11: Group-level averages using the 'Status' column
SELECT 
    Status,
    COUNT(DISTINCT Country) AS number_of_countries,
    ROUND(AVG(life_expectancy), 2) AS avg_life_expectancy,
    ROUND(AVG(GDP), 2) AS avg_gdp,
    ROUND(AVG(Schooling), 2) AS avg_schooling
FROM "Life Expectancy Data"
WHERE life_expectancy IS NOT NULL
GROUP BY Status;

-- Query12: Does Higher alcohol comsumption lead to lower life expectancy? 
SELECT
    country, 
    year,
    alcohol,
    life_expectancy
FROM "Life Expectancy Data"
WHERE alcohol IS NOT NULL 
ORDER BY alcohol DESC
LIMIT 15;