# Data Professional Salary & Trends Analyzer

An end-to-end data analysis project exploring global data professional salaries, employment trends, experience levels, company sizes, and remote-work patterns.

This project uses Python, Pandas, SQL, SQLite, and Power BI to clean, analyze, visualize, and present salary data.

## Project Overview

The project analyzes the **Data Science Salaries 2023** dataset obtained from Kaggle.

The workflow includes:

1. Dataset collection and exploration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. SQLite database creation
5. SQL-based analysis
6. Python data visualization
7. Power BI dashboard development

## Dataset

- **Dataset:** Data Science Salaries 2023
- **Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/arnabchaki/data-science-salaries-2023)
- **Original records:** 3,755
- **Cleaned records:** 2,584
- **Number of columns:** 11
- **Years covered:** 2020–2023

The dataset contains information about:
- Work year
- Experience level
- Employment type
- Job title
- Salary
- Salary currency
- Salary in USD
- Employee residence
- Remote work ratio
- Company location
- Company size

Download the dataset from Kaggle and place `ds_salaries.csv` inside the `data/raw/` directory.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL | Data querying |
| SQLite | Database management |
| SQLAlchemy | Database integration |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control |

## Project Structure

```text
salary-analysis-project/
│
├── data/
│   ├── raw/
│   ├── clean/
│   └── salary_analysis.db
│
├── scripts/
│   ├── explore_data.py
│   ├── clean_data.py
│   ├── analyze_data.py
│   ├── visualize_data.py
│   ├── create_database.py
│   └── sql_analysis.py
│
├── reports/
│   ├── figures/
│   └── sql/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Project Workflow

### 1. Data Exploration
- Loaded the Kaggle CSV dataset using Pandas.
- Examined dataset dimensions, columns, and data types.
- Generated statistical summaries.
- Identified duplicate records and checked missing values.

### 2. Data Cleaning
- Identified and removed exact duplicate records.
- Checked missing values.
- Saved the cleaned dataset separately.
- Preserved the original dataset.

### 3. Exploratory Data Analysis
Analyzed salary patterns based on:
- Experience level
- Company size
- Remote work ratio
- Job titles

### 4. Database Creation
- Created a local SQLite database.
- Loaded the cleaned dataset into a database table.
- Used SQLAlchemy for database integration.

### 5. SQL Analysis
Performed SQL queries to investigate:
- Average salary by experience level
- Average salary by company location
- Salary by employment type
- Average salary by work year

Query results were exported as CSV files into `reports/sql/`.

### 6. Python Visualizations

Created four visualizations using Matplotlib and Seaborn:

- Average Salary by Experience Level
- Average Salary by Company Size
- Average Salary by Remote Work Ratio
- Top 10 Highest-Paying Job Titles

Visualizations are saved in `reports/figures/`.

### 7. Power BI Dashboard

Developed a five-page dashboard containing:

- **Page 1:** Salary Overview with KPI Cards
- **Page 2:** Remote Work Analysis
- **Page 3:** Top 10 Highest-Paying Job Titles
- **Page 4:** Average Salary by Company Location
- **Page 5:** Average Salary Trend by Year

## Key Findings

Based on the cleaned dataset:

- Overall average salary: approximately **$133,409**.
- Median salary: approximately **$130,000**.
- Executive-level professionals have the highest average salary among the experience groups.
- Senior-level professionals earn more on average than mid-level and entry-level professionals.
- The United States has the highest average salary among the country groups displayed.
- Average salaries show an upward trend across the years covered by the dataset.

These findings describe patterns in the dataset and do not establish cause-and-effect relationships.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd salary-analysis-project
```

### 2. Create a Virtual Environment

```bash
py -m venv .venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Python Scripts

Run the scripts in the following order:

```bash
python scripts/explore_data.py
python scripts/clean_data.py
python scripts/analyze_data.py
python scripts/visualize_data.py
python scripts/create_database.py
python scripts/sql_analysis.py
```

**Note:** Download the Kaggle dataset and place it in `data/raw/` before running the scripts.

### 6. View the Power BI Dashboard

Open the saved Power BI `.pbix` report using Power BI Desktop.

## Limitations

- The analysis depends on the information available in the original Kaggle dataset.
- Exact duplicate records were removed during cleaning.
- Salary differences may be influenced by factors not examined in this project.
- The findings are descriptive and should not be treated as predictions of future salaries.

## Author

**Githmi Dasanayake**

Software Engineering Undergraduate

Interested in Data Analytics and Data Science.

---

*This project was developed as a practical application of data analysis, database management, SQL querying, and business intelligence visualization skills.*