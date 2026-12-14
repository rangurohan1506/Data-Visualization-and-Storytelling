import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Superstore_Sales_Data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

print("=== KPI SUMMARY ===")
print(f"Total Sales:  ${df['Sales'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}")
print(f"Margin (%):   {(df['Profit'].sum() / df['Sales'].sum()) * 100:.2f}%")

# Sub-category profit summary
sub_summary = df.groupby("Sub_Category")[["Sales", "Profit"]].sum().sort_values("Profit", ascending=False)
print("\n=== SUB-CATEGORY PROFITABILITY ===")
print(sub_summary)

# Regional summary
reg_summary = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values("Profit", ascending=False)
print("\n=== REGIONAL PERFORMANCE ===")
print(reg_summary)
