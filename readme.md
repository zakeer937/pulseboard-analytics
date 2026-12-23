# PulseBoard Analytics — Global Life Expectancy Dashboard

An end-to-end data analytics project built during the PulseBoard Virtual Internship (CodGen). It covers SQL ETL, Python data cleaning, exploratory analysis, statistical correlation, insight reporting, and a live interactive Streamlit dashboard.

## 🚀 Live Dashboard
👉 **[View the Live Dashboard on Streamlit](https://pulseboard-analytics-34mmgr2afeuckzv3rtlbsz.streamlit.app/)**

## 📸 Screenshots

### Dashboard Overview
![Dashboard Top](docs/dashboard_top.png)

### Interactive Charts & Correlation Heatmap
![Dashboard Charts](docs/dashboard_charts.png)

## 📊 Project Summary

Over four weeks, raw WHO life expectancy data (15+ years across 180+ countries) was transformed into a clean, analysis-ready dataset and deployed as an interactive dashboard.

Key findings:
- **Education is the strongest positive driver**: Average years of schooling correlates strongly with life expectancy (r ≈ 0.71).
- **Major health threats**: Adult mortality (r ≈ -0.70) and HIV/AIDS prevalence (r ≈ -0.55) are the strongest negative correlates.
- **Global progress, uneven gaps**: Global average life expectancy improved steadily between 2000 and 2015, but Developed countries still lead Developing countries by over a decade on average.
- **Diminishing returns of wealth**: GDP is positively associated with life expectancy, though outliers exist where healthcare quality and disease burden override raw wealth.

## 🛠️ Tech Stack
- **Python** — pandas, numpy, scipy, plotly, matplotlib, seaborn
- **Streamlit** — interactive dashboard and deployment
- **SQLite** — Week 1 database ETL
- **Jupyter Notebook** — cleaning, EDA, and statistical analysis

## 📂 Folder Structure
```text
pulseboard-analytics/
├── data/
│   ├── life_expectancy_raw.csv
│   └── processed/
│       ├── cleaned_life_expectancy.csv
│       └── correlation_heatmap.png
├── notebooks/
│   ├── week2_eda.ipynb
│   └── week3_analysis.ipynb
├── docs/
│   ├── insights_report.md
│   ├── dashboard_top.png
│   └── dashboard_charts.png
├── sql/
│   └── week1_queries.sql
├── scripts/
│   └── load_data.py
├── app.py
├── requirements.txt
├── life_expectancy.db
├── findings.md
├── cleaning_log.md
└── README.md