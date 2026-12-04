"""
ISM2411 Capstone — Accounts Payable Ledger Analysis
Author: Samhita Savaram
Date: 12/04/2026

Business Questions:
  1. Which deparments have the highest amount of spending?
  2. How does the average number of days to pay invoices compare across different payment terms?
  3. Is there a seasonal pattern in company spending? Which months have the highest expenses?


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

# Parse invoice_date — coerce bad dates to NaT
# Reason: Inaccurate invoice dates cannot be used for date-based
# and time-based analysis
df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce", format = "mixed")

# Drop rows missing essential identifiers
# Reason: Using the wrong invoice date can lead to inaccurate payment
# analysis and reporting
df = df.dropna(subset = ["invoice_date"])

# Fix amount: strip "$" and ",", convert to float
# Reason: Cannot have strings (str) in a numeric column (float)
# for analysis and calculations
df["amount"] = df["amount"].str.replace("$", "", regex = False)
df["amount"] = df["amount"].str.replace(",", "", regex = False).astype(float)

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

# ── 3. DERIVED COLUMNS ────────────────────────────────────────

df["month"] = df["invoice_date"].dt.month
df["quarter"] = df["invoice_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────

print("\nDescriptive Summary:")
print(df.describe())

print("\nExpense Category Summary:")
print(df["expense_category"].value_counts())

print("\nDepartment Summary:")
print(df["department"].value_counts())

print("\nTotal Spending by Department:")
print(df.groupby("department")["amount"].sum().sort_values(ascending = False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which departments have the highest total spending?

department_spending = df.groupby("department")["amount"].sum().sort_values(ascending = False)

print("\nTotal Spending by Department:")
print(department_spending)

plt.figure(figsize = (10, 6))
department_spending.plot(kind = "bar", color = "#ff0998")

plt.title("Total Spending by Department")
plt.xlabel("Department")
plt.ylabel("Total Spending ($)")
plt.xticks(rotation = 45)
plt.tight_layout()

plt.savefig("charts/department_spending.png")
plt.show()

# Finding: Information Technology department had the highest total amount of spending.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# How does the average number of days to pay invoices compare across different payment terms?

payment_analysis = df.groupby("payment_terms")["days_to_pay"].mean().sort_values(ascending = False)

print("\nAverage Days to Pay by Payment Terms:")
print(payment_analysis)

plt.figure(figsize = (10, 6))
payment_analysis.plot(kind = "bar", color = "#0963ff")

plt.title("Average Days to Pay by Payment Terms")
plt.xlabel("Payment Terms")
plt.ylabel("Average Days to Pay")
plt.xticks(rotation = 45)
plt.tight_layout()

plt.savefig("charts/payment_terms.png")
plt.show()

# Finding: Invoices with "Net 60" payment terms have the highest average days to pay,
# while "Net 15" has the lowest average days to pay.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Is there a seasonal pattern in company spending? Which months have the highest expenses?

monthly_spending = df.groupby("month")["amount"].sum().sort_values(ascending = False)

print("\nTotal Spending by Month:")
print(monthly_spending)

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Is there a seasonal pattern in company spending? Which months have the highest expenses?

monthly_spending = df.groupby("month")["amount"].sum().sort_values(ascending = False)

print("\nTotal Spending by Month:")
print(monthly_spending)

plt.figure(figsize = (10, 6))
monthly_spending.plot(kind = "bar", color = "#ffb300")

plt.title("Total Spending by Month")
plt.xlabel("Month")
plt.ylabel("Total Spending ($)")
plt.xticks(rotation = 0)
plt.tight_layout()

plt.savefig("charts/monthly_spending.png")
plt.show()

# Finding: Seasonal patterns heavily affect company spending, 
# December and January have the highest amounts spent.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────

df.to_csv("data/clean_data.csv", index = False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")