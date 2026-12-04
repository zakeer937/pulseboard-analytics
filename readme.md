# PulseBoard Analytics: Global Life Expectancy

## 📖 Project Overview
This repository contains the Week 1 deliverables for the PulseBoard Virtual Internship (Data Analytics). The project focuses on establishing data foundations using SQL and Python. It involves ingesting raw WHO health data, loading it into a SQLite database, and performing exploratory data analysis (EDA) to uncover insights regarding global life expectancy, economic status, and health indicators.

## 📂 Repository Structure
The project follows a clean separation of concerns as outlined below:

```text
pulseboard-analytics/
|-- data/
|   |-- Life Expectancy Data.csv   # Raw WHO dataset
|-- scripts/
|   |-- load_data.py               # Script to clean and load CSV into SQLite
|   |-- run_queries.py             # Script to execute SQL queries and print results
|-- sql/
|   |-- week1_queries.sql          # All 10+ analytical queries for Week 1
|-- life_expectancy.db             # Generated SQLite database
|-- findings.md                    # Interpreted insights from the analysis
|-- README.md                      # Project documentation

Key Findings – Week 1
1. Wealth and Life Expectancy: Countries with higher alcohol consumption also showed higher life expectancy, suggesting that factors like wealth, healthcare access, and living standards may influence the relationship.

2. Education and Longevity: Countries with higher average years of schooling generally showed higher life expectancy, highlighting a positive relationship between education and health outcomes.

3. Developed vs. Developing Countries: Developed countries had a higher average life expectancy (approximately 79 years) compared to developing countries (approximately 67 years).

4. Impact of Immunization: Countries with lower Polio vaccination coverage often appeared among those with lower life expectancy, highlighting the importance of vaccination programs.

5. Importance of Data Cleaning: Missing (NULL) values initially produced misleading results when identifying countries with the lowest life expectancy, demonstrating the importance of cleaning data before analysis.