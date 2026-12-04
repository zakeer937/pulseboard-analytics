
import sqlite3
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

db_path = project_dir / "life_expectancy.db"
sql_path = project_dir / "sql" / "week1_queries.sql"

conn = sqlite3.connect(db_path)

# Read all SQL queries
sql_content = sql_path.read_text(encoding="utf-8")

# Separate queries using semicolons
queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]

# Execute each query separately
for i, query in enumerate(queries, start=1):
    print(f"\n{'=' * 45}")
    print(f"QUERY {i} RESULTS")
    print("=" * 45)

    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()
