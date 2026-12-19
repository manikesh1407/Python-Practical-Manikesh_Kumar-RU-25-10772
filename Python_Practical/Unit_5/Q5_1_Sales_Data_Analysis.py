
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Step 1: Create Sales Dataset
data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        101, 102
    ],

    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15",
        "2026-01-01", "2026-01-02"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
        "Shirt", "Rice", "Mobile", "Jeans", "Wheat",
        "Laptop", "Shirt"
    ],

    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6, 12,
        2, np.nan, 9, 4, 5, 7, 2, 5
    ],

    "Unit_Price": [
        50000, 800, 50, 30000, np.nan,
        60, 25000, 1500, 45, 50000,
        800, 50, 30000, 1200, 60,
        50000, 800
    ]
}

df = pd.DataFrame(data)

print("===== ORIGINAL DATA =====")
print(df)

# Step 2: Remove Duplicate Rows
df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# Step 3: Handle Missing Values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Step 4: Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Step 5: Series Arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED DATA =====")
print(df)

# Step 6: LOC Indexing
print("\n===== LOC EXAMPLE =====")
print(df.loc[df["Region"] == "North"])

# Step 7: ILOC Indexing
print("\n===== ILOC EXAMPLE =====")
print(df.iloc[0:5, 0:5])

# Step 8: Data Alignment
sales_series = df["Total_Sales"]
discount_series = pd.Series(
    [100, 200, 300],
    index=df.index[:3]
)

aligned_sales = sales_series.add(
    discount_series, fill_value=0
)

print("\n===== DATA ALIGNMENT =====")
print(aligned_sales)

# Step 9: Group By Region
print("\n===== REGION WISE SUMMARY =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)

# Step 10: Group By Category
print("\n===== CATEGORY WISE SUMMARY =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)

# Step 11: Statistical Description
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# Step 12: Save Cleaned Dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
