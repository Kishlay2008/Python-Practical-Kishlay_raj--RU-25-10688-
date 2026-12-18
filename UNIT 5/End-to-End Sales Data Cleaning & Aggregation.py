# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 5, Q : 5.1

import pandas as pd
import numpy as np

n = int(input("Enter number of sales records (minimum 15): "))

data = []

for i in range(n):
    print("\nEnter details for Order", i + 1)

    order_id = int(input("Order ID: "))
    date = input("Date (YYYY-MM-DD): ")
    region = input("Region: ")
    category = input("Category: ")
    product = input("Product: ")

    units = input("Units Sold (Enter NA if missing): ")
    price = input("Unit Price (Enter NA if missing): ")

    data.append([
        order_id, date, region, category, product,
        np.nan if units.upper() == "NA" else float(units),
        np.nan if price.upper() == "NA" else float(price)
    ])

df = pd.DataFrame(data, columns=[
    "Order_ID", "Date", "Region", "Category",
    "Product", "Units_Sold", "Unit_Price"
])

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("\nOriginal Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Product"] = df["Product"].fillna(df["Product"].mode()[0])

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# LOC and ILOC
print("\nUsing LOC:")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\nUsing ILOC:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion-wise Analysis:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

# Group by Category
print("\nCategory-wise Analysis:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

# Group by Region and Category
print("\nRegion and Category Analysis:")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())