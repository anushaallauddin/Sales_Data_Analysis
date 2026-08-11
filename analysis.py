import pandas as pd
import matplotlib.pyplot as plt
import os


# Load the sales dataset
df = pd.read_csv("sales_data.csv")


# Display first 5 rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())


# Display dataset information
print("\n===== DATASET INFORMATION =====")
print(df.info())


# Display number of rows and columns
print("\n===== DATASET SHAPE =====")
print(df.shape)


# Display column names
print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# Check for missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())


# Check for duplicate rows
print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())


# Check data types
print("\n===== DATA TYPES =====")
print(df.dtypes)


# Check basic statistics
print("\n===== BASIC STATISTICS =====")
print(df.describe())

 # Convert OrderDate to datetime
df["OrderDate"] = pd.to_datetime(df["OrderDate"])


# Create Month column
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)


# Check the updated data types
print("\n===== UPDATED DATA TYPES =====")
print(df.dtypes)


# Display cleaned dataset
print("\n===== CLEANED DATA =====")
print(df.head())

# ==============================
# KEY PERFORMANCE INDICATORS
# ==============================

total_sales = df["Sales"].sum()
total_orders = df["OrderID"].nunique()
total_quantity = df["Quantity"].sum()
average_order_value = total_sales / total_orders


print("\n===== KEY PERFORMANCE INDICATORS =====")
print(f"Total Sales       : ${total_sales:,.2f}")
print(f"Total Orders      : {total_orders}")
print(f"Total Quantity    : {total_quantity}")
print(f"Average Order Value: ${average_order_value:,.2f}")

# ==============================
# SALES BY CATEGORY
# ==============================

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY CATEGORY =====")
print(category_sales)

# ==============================
# SALES BY REGION
# ==============================

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY REGION =====")
print(region_sales)

# ==============================
# MONTHLY SALES TREND
# ==============================

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
    .sort_index()
)

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# ==============================
# MONTHLY SALES VISUALIZATION
# ==============================

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.grid(True)

plt.tight_layout()

os.makedirs("visualizations", exist_ok=True)

plt.show()

# ==============================
# SALES BY CATEGORY VISUALIZATION
# ==============================

plt.figure(figsize=(10, 6))

plt.bar(
    category_sales.index,
    category_sales.values
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales ($)")

plt.tight_layout()

plt.savefig("visualizations/sales_by_category.png")

plt.show()

# ==============================
# SALES BY REGION VISUALIZATION
# ==============================

plt.figure(figsize=(10, 6))

plt.bar(
    region_sales.index,
    region_sales.values
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales ($)")

plt.tight_layout()

plt.savefig("visualizations/sales_by_region.png")

plt.show()

# ==============================
# TOP PRODUCTS BY SALES
# ==============================

product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY PRODUCT =====")
print(product_sales)

# ==============================
# TOP PRODUCTS VISUALIZATION
# ==============================

plt.figure(figsize=(10, 6))

plt.bar(
    product_sales.index,
    product_sales.values
)

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales ($)")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("visualizations/sales_by_product.png")

plt.show()

# ==============================
# QUANTITY SOLD BY PRODUCT
# ==============================

product_quantity = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== QUANTITY SOLD BY PRODUCT =====")
print(product_quantity)

# ==============================
# BUSINESS INSIGHTS
# ==============================

highest_category = category_sales.idxmax()
highest_category_sales = category_sales.max()

highest_region = region_sales.idxmax()
highest_region_sales = region_sales.max()

highest_product = product_sales.idxmax()
highest_product_sales = product_sales.max()

best_month = monthly_sales.idxmax()
best_month_sales = monthly_sales.max()

most_sold_product = product_quantity.idxmax()
most_sold_quantity = product_quantity.max()

print("\n===== KEY BUSINESS INSIGHTS =====")

print(
    f"1. {highest_category} is the highest-performing category "
    f"with sales of ${highest_category_sales:,.2f}."
)

print(
    f"2. {highest_region} is the highest-performing region "
    f"with sales of ${highest_region_sales:,.2f}."
)

print(
    f"3. {highest_product} generated the highest product sales "
    f"of ${highest_product_sales:,.2f}."
)

print(
    f"4. {best_month} recorded the highest monthly sales "
    f"of ${best_month_sales:,.2f}."
)

print(
    f"5. {most_sold_product} had the highest quantity sold "
    f"with {most_sold_quantity} units."
)