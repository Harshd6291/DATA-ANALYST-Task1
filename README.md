# Task 1: Data Cleaning and Preprocessing

## Objective
Clean and prepare a raw dataset with missing values, inconsistent formats, and potential duplicates using Python (Pandas).

## Dataset
**store_customers.csv** — 1000 rows × 5 columns  
Customer data including gender, age, annual income, and spending score.

| Column | Description |
|--------|-------------|
| CustomerID | Unique customer identifier |
| Gender | Customer gender (M/F) |
| Age | Customer age |
| Annual Income (k$) | Annual income in thousands |
| Spending Score (1-100) | Mall-assigned spending score |

---

## Cleaning Steps Performed

### 1. Column Renaming
- Renamed all columns to `snake_case` with no spaces or special characters
- `Annual Income (k$)` → `annual_income_k`, `Spending Score (1-100)` → `spending_score`, etc.

### 2. Gender Standardization
- Raw values were `M` and `F`
- Mapped to full labels: `M` → `Male`, `F` → `Female`

### 3. Missing Value Treatment

| Column | Missing Count | Strategy |
|--------|--------------|----------|
| gender | 3 | Filled with mode (`Female`) |
| age | 6 | Filled with median (`36`) |
| annual_income_k | 4 | Filled with median (`49.0`) |
| spending_score | 6 | Filled with median (`47`) |

**Why median?** Median is robust to outliers, making it a safer imputation choice than mean for numerical columns.

### 4. Data Type Fixes
- `age` → converted from `float64` to `int` (age cannot be fractional)
- `spending_score` → converted from `float64` to `int` (score is always whole number)
- `annual_income_k` → rounded to 2 decimal places

### 5. Duplicate Removal
- Checked for duplicate rows: **0 duplicates found**
- `drop_duplicates()` applied as a precaution

---

## Results

| Metric | Before | After |
|--------|--------|-------|
| Shape | (1000, 5) | (1000, 5) |
| Missing Values | 19 | 0 |
| Duplicates | 0 | 0 |
| Column names | Mixed case, symbols | snake_case, clean |
| Gender format | M / F | Male / Female |
| Age dtype | float64 | int64 |

---

## Files
- `store_customers.csv` — Original raw dataset
- `data_cleaning.py` — Python cleaning script
- `cleaned_store_customers.csv` — Final cleaned dataset
- `README.md` — This file

## How to Run
```bash
pip install pandas
python data_cleaning.py
```

## Tools Used
- Python 3.x
- Pandas