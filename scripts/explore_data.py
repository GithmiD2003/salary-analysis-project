from pathlib import Path
import pandas as pd

# Get project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Dataset location
DATA_FILE = BASE_DIR / "data" / "raw" / "ds_salaries.csv"

# Load dataset
df = pd.read_csv(DATA_FILE)

# Display first 5 records
print(df.head())

# Display dataset dimensions
print(df.shape)

# Display column names
print(df.columns.tolist())

# Display dataset information
df.info()

# Check missing values
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())


# Get statistical information
print("\nSalary statistics:")
print(df["salary_in_usd"].describe())


# Count records by year
print("\nRecords by year:")
print(df["work_year"].value_counts().sort_index())


# Count employees by experience level
print("\nExperience level distribution:")
print(df["experience_level"].value_counts())