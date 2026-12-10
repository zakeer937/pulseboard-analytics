# Data Cleaning Log

This document outlines the step-by-step data cleaning decisions made for the WHO Life Expectancy dataset. The raw data was preserved untouched in `data/life_expectancy_raw.csv`, and the cleaned output was saved to `data/processed/cleaned_life_expectancy.csv`.

## 1. Column Name Standardization
**Action:** Converted all column names to lowercase and replaced spaces with underscores (e.g., `Life expectancy` became `life_expectancy`). 
**Reason:** Raw column names had inconsistent casing and trailing spaces, which causes `KeyError` issues when referencing columns in Python. Standardizing them makes the code cleaner and less prone to errors.

## 2. Handling Missing Values
Before cleaning, a missing value percentage check was performed. The following decisions were made:

*   **Life Expectancy (Target Variable):** 
    *   **Action:** Dropped rows with missing Life Expectancy values. 
    *   **Reason:** This is the core variable for all our visualizations. Imputing it would create fake data and skew our EDA results. The percentage of missing rows was extremely small (<1%), so dropping them does not impact the overall dataset.
*   **GDP & Schooling:**
    *   **Action:** Filled missing values using the **median** of the respective columns.
    *   **Reason:** These variables are crucial for our scatter plots. They were missing for a moderate number of rows. We used the median instead of the mean because GDP has massive outliers (very rich countries), and the median is robust against these extremes.
*   **Population:**
    *   **Action:** Dropped the entire column.
    *   **Reason:** The column had a high percentage of missing data (over 20%). Furthermore, Population was not required for any of the 6 required EDA visualizations, so imputing such a large amount of missing data would introduce unnecessary bias without adding value to the current analysis.
*   **Other Numeric Columns (e.g., Hepatitis B, Polio, BMI):**
    *   **Action:** Filled missing values with the median.
    *   **Reason:** To ensure the correlation heatmap is accurate and not broken by missing values (NaN).

## 3. Data Types and Duplicates
*   **Duplicates:** Checked for and removed exact duplicate rows using `drop_duplicates()`. 
*   **Data Types:** Ensured all numerical columns (like GDP and Schooling) were correctly stored as floats/integers rather than strings, using `pd.to_numeric()`.

## 4. Output
The final cleaned dataset was saved as `cleaned_life_expectancy.csv` inside the `data/processed/` folder. The raw data file was never overwritten.