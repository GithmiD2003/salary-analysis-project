
from pathlib import Path
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
CLEAN_FILE = BASE_DIR / "data" / "clean" / "ds_salaries_clean.csv"

df = pd.read_csv(CLEAN_FILE)

# 1. Average salary by experience level
print("\n--- Salary by Experience Level ---")

experience_salary = df.groupby("experience_level")["salary_in_usd"].agg(
    ["count", "mean", "median"]
).round(2)

print(experience_salary)


# 2. Average salary by company size
print("\n--- Salary by Company Size ---")

company_salary = df.groupby("company_size")["salary_in_usd"].mean().round(2)

print(company_salary)


# 3. Average salary by remote work ratio
print("\n--- Salary by Remote Work Ratio ---")

remote_salary = df.groupby("remote_ratio")["salary_in_usd"].agg(
    ["count", "mean"]
).round(2)

print(remote_salary)


# 4. Top 10 highest-paying job titles
print("\n--- Top 10 Highest-Paying Job Titles ---")

job_salary = df.groupby("job_title")["salary_in_usd"].agg(
    ["count", "mean", "median"]
)

# Consider job titles with at least 20 records
job_salary = job_salary[job_salary["count"] >= 20]

job_salary = job_salary.sort_values(
    "mean", ascending=False
).head(10).round(2)

print(job_salary)
