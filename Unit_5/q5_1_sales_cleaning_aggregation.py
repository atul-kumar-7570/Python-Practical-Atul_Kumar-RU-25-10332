# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

nan = np.nan
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
    "Date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-07", "2026-03-21",
             "2026-04-02", "2026-04-15", "2026-05-09", "2026-05-23", "2026-06-11", "2026-06-25",
             "2026-07-04", "2026-07-19", "2026-08-08"],
    "Region": ["North", "South", "East", "West", nan, "North", "South", "East", "West", "North",
               "South", nan, "East", "West", "North"],
    "Category": ["Electronics", "Furniture", "Electronics", "Clothing", "Furniture", "Clothing",
                 "Electronics", nan, "Furniture", "Electronics", "Clothing", "Furniture",
                 "Electronics", "Clothing", "Furniture"],
    "Product": ["Laptop", "Chair", "Phone", "Jacket", "Desk", "Jeans", "Tablet", "Shirt", "Sofa",
                "Monitor", "Shoes", "Shelf", "Camera", "Dress", "Table"],
    "Units_Sold": [5, 12, 20, nan, 4, 25, 8, 30, 3, 10, 18, 7, nan, 22, 6],
    "Unit_Price": [55000, 3500, 22000, 4500, 12000, nan, 30000, 1200, 28000, 11000, 2500, 3200,
                   nan, 2800, 9500],
}
df = pd.DataFrame(data)
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2, 6]]], ignore_index=True)
print("RAW DATA (with NaN and 2 duplicates):\n", df, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")

# --- Cleaning ---
df = df.drop_duplicates().reset_index(drop=True)
print(f"After removing duplicates: {len(df)} rows")
for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())      # numeric -> median
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])     # categorical -> mode
df["Date"] = pd.to_datetime(df["Date"])

# --- Series arithmetic with data alignment (index = Order_ID) ---
df = df.set_index("Order_ID")
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
bonus_discount = pd.Series({1001: 0.10, 1003: 0.05, 1007: 0.08, 9999: 0.5})  # 9999 not in df
df["Discount"] = bonus_discount.reindex(df.index).fillna(0)  # aligned on index
df["Net_Sales"] = df["Total_Sales"] * (1 - df["Discount"])
print("\nCLEANED DATA:\n", df, "\n")

# --- loc / iloc ---
print("loc  - North region orders:\n", df.loc[df["Region"] == "North", ["Product", "Total_Sales"]], "\n")
print("loc  - order 1005:\n", df.loc[1005], "\n")
print("iloc - first 4 rows, first 4 columns:\n", df.iloc[:4, :4], "\n")

# --- Grouped summaries ---
for key in ("Region", "Category"):
    print(f"Sales by {key}:\n",
          df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Describe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"))
print("\nSaved: sales_cleaned.csv")
