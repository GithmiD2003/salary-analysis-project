
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

CLEAN_FILE = BASE_DIR / "data" / "clean" / "ds_salaries_clean.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv(CLEAN_FILE)

sns.set_theme(style="whitegrid")

# 1. Average salary by experience level
experience_order = ["EN", "MI", "SE", "EX"]

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="experience_level",
    y="salary_in_usd",
    order=experience_order,
    estimator="mean",
    errorbar=None
)

plt.title("Average Salary by Experience Level")
plt.xlabel("Experience Level")
plt.ylabel("Average Salary (USD)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "salary_by_experience.png")
plt.close()


# 2. Average salary by company size
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="company_size",
    y="salary_in_usd",
    order=["S", "M", "L"],
    errorbar=None
)

plt.title("Average Salary by Company Size")
plt.xlabel("Company Size")
plt.ylabel("Average Salary (USD)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "salary_by_company_size.png")
plt.close()


# 3. Average salary by remote work ratio
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="remote_ratio",
    y="salary_in_usd",
    order=[0, 50, 100],
    errorbar=None
)

plt.title("Average Salary by Remote Work Ratio")
plt.xlabel("Remote Work Ratio (%)")
plt.ylabel("Average Salary (USD)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "salary_by_remote_ratio.png")
plt.close()


# 4. Top 10 highest-paying job titles
job_salary = df.groupby("job_title")["salary_in_usd"].agg(
    ["count", "mean"]
)

job_salary = job_salary[job_salary["count"] >= 20]

top_jobs = job_salary.sort_values(
    "mean", ascending=False
).head(10).sort_values("mean")

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_jobs["mean"],
    y=top_jobs.index
)

plt.title("Top 10 Highest-Paying Job Titles")
plt.xlabel("Average Salary (USD)")
plt.ylabel("Job Title")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_job_titles.png")
plt.close()

print("All visualizations created successfully!")
print("Saved to:", OUTPUT_DIR)

