from pathlib import Path
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# File paths
RAW_FILE = BASE_DIR / "data" / "raw" / "ds_salaries.csv"
CLEAN_DIR = BASE_DIR / "data" / "clean"
CLEAN_FILE = CLEAN_DIR / "ds_salaries_clean.csv"

# Load original dataset
df = pd.read_csv(RAW_FILE)

print("Original records:", len(df))

# Check duplicate records
duplicates = df.duplicated().sum()
print("Duplicate records:", duplicates)

# Remove exact duplicate rows
df_clean = df.drop_duplicates().copy()

# Check remaining duplicates
print("Records after cleaning:", len(df_clean))
print("Remaining duplicates:", df_clean.duplicated().sum())

# Check missing values
print("\nMissing values:")
print(df_clean.isnull().sum())

# Create clean folder if necessary
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
df_clean.to_csv(CLEAN_FILE, index=False)

print("\nCleaned dataset saved successfully!")