
from pathlib import Path
import sqlite3
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

DB_FILE = BASE_DIR / "data" / "salary_analysis.db"
OUTPUT_DIR = BASE_DIR / "reports" / "sql"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect(DB_FILE)

# Query 1: Average salary by experience
query1 = """
SELECT
    experience_level,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary_in_usd), 2) AS average_salary
FROM salaries
GROUP BY experience_level
ORDER BY average_salary DESC;
"""

# Query 2: Average salary by country
query2 = """
SELECT
    company_location,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary_in_usd), 2) AS average_salary
FROM salaries
GROUP BY company_location
HAVING COUNT(*) >= 20
ORDER BY average_salary DESC
LIMIT 10;
"""

# Query 3: Average salary by employment type
query3 = """
SELECT
    employment_type,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary_in_usd), 2) AS average_salary
FROM salaries
GROUP BY employment_type
ORDER BY average_salary DESC;
"""

# Query 4: Salary by work year
query4 = """
SELECT
    work_year,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary_in_usd), 2) AS average_salary
FROM salaries
GROUP BY work_year
ORDER BY work_year;
"""

queries = {
    "salary_by_experience": query1,
    "salary_by_country": query2,
    "salary_by_employment": query3,
    "salary_by_year": query4
}

# Execute queries and export results
for name, query in queries.items():

    result = pd.read_sql_query(query, connection)

    print(f"\n--- {name.upper()} ---")
    print(result)

    result.to_csv(
        OUTPUT_DIR / f"{name}.csv",
        index=False
    )

connection.close()

print("\nSQL analysis completed successfully!")
