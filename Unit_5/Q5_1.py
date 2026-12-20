# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(101, 116)),
    "Date": ["2026-12-%02d" % day for day in range(1, 16)],
    "Region": ["East", "West", "North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South", "East", "West", "North"],
    "Category": ["Food", "Tech", "Food", "Clothing", "Tech", "Food",
                 "Clothing", "Tech", "Food", "Clothing", "Tech", "Food",
                 "Clothing", "Tech", "Food"],
    "Product": ["Rice", "Mouse", "Wheat", "Shirt", "Keyboard", "Oil",
                "Jeans", "Phone", "Pulses", "Shoes", "Laptop", "Tea",
                "Jacket", "Tablet", "Sugar"],
    "Units_Sold": [5, 2, np.nan, 4, 3, 6, 2, 1, 8, np.nan, 2, 5, 3, 1, 7],
    "Unit_Price": [50, 500, 60, 700, 800, 120, 900, 12000, 90, 1500,
                   np.nan, 200, 1800, 9000, 55]
}

df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- CLEANED DATA ---")
print(df)
print("\nRows with sales above 1000:")
print(df.loc[df["Total_Sales"] > 1000])

print("\nFirst five rows using iloc:")
print(df.iloc[:5])

print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive statistics:")
print(df.describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
