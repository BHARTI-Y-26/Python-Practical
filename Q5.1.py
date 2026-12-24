# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

# Step 1: Create sales dataset
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115],

    "Date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05", "2026-01-06",
             "2026-01-07", "2026-01-08", "2026-01-09",
             "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15"],

    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],

    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],

    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Jacket", "Sugar", "Laptop",
                "Shirt", "Rice", "Mobile", "Jeans", "Wheat"],

    "Units_Sold": [2, 5, 10, 3, np.nan, 8, 4, 6, 12,
                   2, 7, 9, 3, 5, 10],

    "Unit_Price": [50000, 800, 60, 20000, 1200, 50,
                   15000, 2500, 45, 50000, 800,
                   np.nan, 20000, 1200, 50]
}

df = pd.DataFrame(data)

# Step 2: Add two duplicate records
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Step 3: Remove duplicate records
df = df.drop_duplicates()

# Step 4: Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

# Step 5: Calculate total sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Dataset:")
print(df)

# Step 6: Filter using loc
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# Step 7: Filter using iloc
print("\nFirst Five Records:")
print(df.iloc[0:5])

# Step 8: Group by Region
region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print("\nRegion-wise Summary:")
print(region_summary)

# Step 9: Group by Category
category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print("\nCategory-wise Summary:")
print(category_summary)

# Step 10: Statistical description
print("\nStatistical Description:")
print(df.describe())

# Step 11: Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully.")