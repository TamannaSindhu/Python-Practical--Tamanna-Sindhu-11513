# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 4
# Question No: 3

import pandas as pd
import numpy as np

# Step 1: Create sales dataset with missing values
data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115
    ],

    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", np.nan, "West", "East", "North",
        "South", "East", "West", "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", np.nan,
        "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Table", "Mobile",
        "Jeans", "Chair", "Tablet", "Shoes",
        "Sofa", "Desk", "Headphones", "Jacket",
        "Bed", "Camera", "T-shirt"
    ],

    "Units_Sold": [
        5, 10, 4, np.nan, 8, 6, 3, 12,
        2, 5, 7, 9, np.nan, 4, 11
    ],

    "Unit_Price": [
        50000, 800, 12000, 25000, np.nan,
        5000, 15000, 2000, 30000, 7000,
        1500, 2500, 20000, 18000, np.nan
    ]
}

df = pd.DataFrame(data)

# Step 2: Add two intentional duplicate rows
df = pd.concat(
    [df, df.iloc[[0, 4]]],
    ignore_index=True
)

print("ORIGINAL DATAFRAME")
print(df)

print("\nOriginal number of records:", len(df))

# Step 3: Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter removing duplicates:")
print("Number of records:", len(df))

# Step 4: Handle missing values
df["Date"] = pd.to_datetime(df["Date"])

# Fill numerical missing values with median
numeric_columns = ["Units_Sold", "Unit_Price"]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Fill categorical missing values with mode
categorical_columns = ["Region", "Category", "Product"]

for column in categorical_columns:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

# Fill missing dates using mode
df["Date"] = df["Date"].fillna(df["Date"].mode()[0])

print("\nDATA AFTER HANDLING MISSING VALUES")
print(df)

# Step 5: Calculate Total Sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nTOTAL SALES")
print(df[["Order_ID", "Units_Sold",
          "Unit_Price", "Total_Sales"]])

# Step 6: Demonstrate Series data alignment
units = df.set_index("Order_ID")["Units_Sold"]
prices = df.set_index("Order_ID")["Unit_Price"]

sales = units * prices

print("\nSALES USING SERIES ALIGNMENT")
print(sales)

# Step 7: Filter using loc
print("\nFILTER USING LOC")
print(df.loc[df["Region"] == "North",
             ["Order_ID", "Product", "Total_Sales"]])

# Step 8: Filter using iloc
print("\nFILTER USING ILOC")
print(df.iloc[0:5, 0:5])

# Step 9: Group by Region
print("\nREGION-WISE SALES SUMMARY")

region_summary = df.groupby("Region").agg(
    Total_Sales_Sum=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(region_summary)

# Step 10: Group by Category
print("\nCATEGORY-WISE SALES SUMMARY")

category_summary = df.groupby("Category").agg(
    Total_Sales_Sum=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(category_summary)

# Step 11: Statistical description
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

print("\nProgram executed successfully!")
