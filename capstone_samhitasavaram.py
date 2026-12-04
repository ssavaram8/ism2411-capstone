"""
ISM2411 Capstone — Accounts Payable Ledger Analysis
Author: Samhita Savaram
Date: 12/02/2026

Business Questions:
  1. [Your question 1]
  2. [Your question 2]
  3. [Your question 3]

AI Disclosure: ChatGPT was used to assist in reviewing code and generating the pyplots.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────

DATA_FILE = "data/capstone_accounting.csv"   # ← your dataset's file
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

# Initial Data Quality Assessment:
# - Missing values in Days to Pay
# - Duplicated rows within the dataset
# - Days to Pay has impossible values of 9999
# - Missing values in the department column
# - Expense Category column has inconsistent capitalization, formating, and spelling
# - Amount has negative values present, which indicates refunds or returns
# - Missing values in Invoice Date column

# ── 2. CLEAN ──────────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Drop rows missing essential identifiers
# Reason: Using the wrong invoice date can lead to inaccurate payment
# analysis and reporting
df = df.dropna(subset=["invoice_date"])

# Parse invoice_date — coerce bad dates to NaT
# Reason: Inaccurate invoice dates cannot be used for date-based
# and time-based analysis
df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce", format = "mixed")

# Fix amount: strip "$" and ",", convert to float
# Reason: Cannot have strings (str) in a numeric column (float)
# for analysis and calculations
df["amount"] = df["amount"].str.replace("$", "", regex=False)
df["amount"] = df["amount"].str.replace(",", "", regex=False).astype(float)

# Keeping negative values in amount column
# Reason: Negative values indicate refunds or returns,
# which are valid transactions for accounts payable analysis

# Remove impossible values from days_to_pay
# Reason: 9999 is not a realistic invoice payment duration.
df["days_to_pay"] = df["days_to_pay"].replace(9999, float("nan"))

# Fill missing days_to_pay with median
# Reason: Median provides a reasonable estimate for missing 
# payment durations without being affected by outliers
df["days_to_pay"] = df["days_to_pay"].fillna(df["days_to_pay"].median())

# Fill missing department values
# Reason: Missing department values mess up the analysis department-wise
# so we need to have placeholders
df["department"] = df["department"].fillna("Unknown")

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
# Reason: Inconsistent capitalization, formating, and spelling is important 
# to fix because it can lead to inaccurate analysis and reporting
df["expense_category"] = (df["expense_category"].str.strip().str.title())

print(df["expense_category"].value_counts())

df["expense_category"] = df["expense_category"].replace({"Office Suplies":
   "Office Supplies", "Sofware": "Software"})

# Remove duplicates
df = df.drop_duplicates()

print("Clean shape:", df.shape)

