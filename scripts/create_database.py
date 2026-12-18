
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# File paths
CLEAN_FILE = BASE_DIR / "data" / "clean" / "ds_salaries_clean.csv"
DB_FILE = BASE_DIR / "data" / "salary_analysis.db"

# Load cleaned data
df = pd.read_csv(CLEAN_FILE)

# Create SQLite database connection
engine = create_engine(f"sqlite:///{DB_FILE.as_posix()}")

# Store data in database
df.to_sql("salaries", con=engine, if_exists="replace", index=False)

print("Database created successfully!")

# Check total records using SQL
with engine.connect() as connection:

    result = connection.execute(
        text("SELECT COUNT(*) FROM salaries")
    ).scalar_one()

    print("Total records in database:", result)

    # First SQL analysis
    query = text("""
        SELECT
            experience_level,
            COUNT(*) AS employee_count,
            ROUND(AVG(salary_in_usd), 2) AS average_salary
        FROM salaries
        GROUP BY experience_level
        ORDER BY average_salary DESC
    """)

    results = connection.execute(query).fetchall()

    print("\nAverage salary by experience level:")

    for row in results:
        print(row)

engine.dispose()
