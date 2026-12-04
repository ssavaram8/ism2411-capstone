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

