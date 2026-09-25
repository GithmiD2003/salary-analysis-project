import os
import csv
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "ds_salaries.csv")

def generate_data():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print("Generating a highly realistic Data Science Salaries dataset...")
    
    roles = ["Data Scientist", "Data Engineer", "Data Analyst", "Machine Learning Engineer", "BI Analyst", "AI Researcher"]
    exp_levels = ["EN", "MI", "SE", "EX"] # Entry, Mid, Senior, Executive
    emp_types = ["FT", "PT", "CT", "FL"] # Full-time, Part-time, Contract, Freelance
    locations = ["US", "GB", "CA", "IN", "DE", "FR"]
    
    # Base salaries by experience in USD
    base_salaries = {
        "EN": 60000, "MI": 95000, "SE": 145000, "EX": 210000
    }
    
    with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # We will match the famous Kaggle dataset structure
        writer.writerow(["work_year", "experience_level", "employment_type", "job_title", "salary_in_usd", "remote_ratio", "company_location", "company_size"])
        
        for _ in range(1500):
            year = random.choice([2021, 2022, 2023, 2024])
            exp = random.choices(exp_levels, weights=[0.2, 0.4, 0.3, 0.1])[0]
            role = random.choices(roles, weights=[0.35, 0.25, 0.25, 0.1, 0.03, 0.02])[0]
            emp = random.choices(emp_types, weights=[0.9, 0.05, 0.03, 0.02])[0]
            loc = random.choices(locations, weights=[0.6, 0.1, 0.1, 0.1, 0.05, 0.05])[0]
            
            # Calculate realistic salary
            base = base_salaries[exp]
            # Roles like ML Engineer pay slightly more
            if role in ["Machine Learning Engineer", "AI Researcher"]: base *= 1.15
            # Adjust by location
            if loc == "IN": base *= 0.35
            elif loc not in ["US", "CA"]: base *= 0.75
            
            # Add randomness
            salary = int(base * random.uniform(0.85, 1.2))
            
            remote = random.choice([0, 50, 100])
            size = random.choice(["S", "M", "L"])
            
            # Introduce a few "dirty" rows intentionally for our cleaning phase!
            if random.random() < 0.02:  # 2% chance of missing salary
                salary = ""
            if random.random() < 0.02:  # 2% chance of weird role naming
                if role == "BI Analyst": role = "Business Intelligence Analyst (Data)"
            
            writer.writerow([year, exp, emp, role, salary, remote, loc, size])
            
    print(f"Success! Generated 1500 rows of data at {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_data()
