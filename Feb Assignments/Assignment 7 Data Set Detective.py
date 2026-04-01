import pandas as pd

# Load dataset (upload CSV in Colab first)
df = pd.read_csv("student_data.csv")

# Display top 5 rows
print("===== Top 5 Rows =====")
print(df.head())

# Display basic info
print("\n===== Dataset Info =====")
print(df.info())

# Find column with highest average value (numeric columns only)
numeric_cols = df.select_dtypes(include='number')

highest_avg_column = numeric_cols.mean().idxmax()
print("\nColumn with Highest Average Value:", highest_avg_column)

# Count missing values
print("\n===== Missing Values Count =====")
print(df.isnull().sum())

# Basic statistics
print("\n===== Statistical Summary =====")
print(df.describe())