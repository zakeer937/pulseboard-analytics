import sqlite3
import pandas as pd
from pathlib import Path

# Locate project folder
project_dir = Path(__file__).resolve().parent.parent

# Connect to database
db_path = project_dir / "life_expectancy.db"
conn = sqlite3.connect(db_path)

# Read SQL file
sql_path = project_dir / "sql" / "week1_queries.sql"
sql_content = sql_path.read_text(encoding="utf-8")

# Separate SQL queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

try:
    for index, query in enumerate(queries, start=1):
        print(f"\nQUERY {index} RESULTS:")

        try:
            result = pd.read_sql_query(query, conn)
            print(result.to_string(index=False))

        except Exception as error:
            print(f"Error in query {index}: {error}")

finally:
    conn.close()
