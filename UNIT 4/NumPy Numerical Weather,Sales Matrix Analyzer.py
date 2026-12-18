# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 4, Q : 4.3

import numpy as np

# 1. Store Names
stores = []

for i in range(4):
    name = input(f"Enter Store {i+1} name: ")
    stores.append(name)

# 2. Generate 120 random values
data = np.random.randint(100, 1000, 120)

sales = data.reshape(30, 4)

print("\nSales Data:\n", sales)
print("Shape:", sales.shape)

# 3. Weekly View
weekly = sales.reshape(3, 10, 4)

print("\nWeekly Data:\n", weekly)

# 4. Row-wise Statistics
print("\nDaily Total:", np.sum(sales, axis=1))
print("Daily Mean:", np.mean(sales, axis=1))
print("Daily Std:", np.std(sales, axis=1))
print("Daily Max Index:", np.argmax(sales, axis=1))

# 5. Column-wise Statistics
print("\nStore Names:", stores)
print("Store Total:", np.sum(sales, axis=0))
print("Store Mean:", np.mean(sales, axis=0))
print("Store Std:", np.std(sales, axis=0))
print("Store Max Index:", np.argmax(sales, axis=0))

# 6. Slicing
week_no = int(input("\nEnter week (1-3): "))
print("Selected Week:\n", weekly[week_no-1])

store_no = int(input("Enter store (1-4): "))
print("Selected Store Sales:\n", sales[:, store_no-1])

# 7. Outliers
percentile = float(input("Enter percentile (e.g. 90): "))

limit = np.percentile(sales, percentile)
outliers = sales[sales > limit]

print("Outlier Limit:", limit)
print("Outliers:", outliers)

# 8. Broadcasting - Percentage Share
total = sales.sum(axis=1, keepdims=True)
percentage = (sales / total) * 100

print("\nPercentage Share:\n", percentage)

# 9. Tax Calculation
tax = float(input("\nEnter tax percentage: "))
tax_sales = sales * (1 + tax / 100)

print("Sales After Tax:\n", tax_sales)

# 10. Invalid Values and Median
sales_float = sales.astype(float)

count = int(input("\nHow many invalid values to add? "))

for i in range(count):
    r = int(input("Enter day index (1-30): ")) - 1
    c = int(input("Enter store index (1-4): ")) - 1
    sales_float[r, c] = np.nan

print("\nData with Invalid Values:\n", sales_float)

median = np.nanmedian(sales_float, axis=0)
mask = np.isnan(sales_float)

sales_float[mask] = np.take(median, np.where(mask)[1])

print("\nFinal Clean Data:\n", sales_float)
