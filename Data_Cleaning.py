# Task 1: Data Cleaning and Preprocessing
import pandas as pd

# Load dataset
df = pd.read_csv("store_customers.csv")

# Rename columns to snake_case
df.columns = ["customer_id", "gender", "age", "annual_income_k", "spending_score"]

# Standardize gender values: M → Male, F → Female
df["gender"] = df["gender"].map({"M": "Male", "F": "Female"})

# Fill missing values
df["gender"] = df["gender"].fillna(df["gender"].mode()[0])

for col in ["age", "annual_income_k", "spending_score"]:
    df[col] = df[col].fillna(df[col].median())

# Fix data types
df["age"] = df["age"].astype(int)
df["annual_income_k"] = df["annual_income_k"].round(2)
df["spending_score"] = df["spending_score"].astype(int)

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("cleaned_store_customers.csv", index=False)

print("Data cleaning completed successfully!")
print(f"Shape: {df.shape} | Missing values: {df.isnull().sum().sum()}")