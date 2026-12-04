
import pandas as pd
import matplotlib.pyplot as plt
import os

print("\n================================")
print(" SUPERMARKET SALES ANALYSIS")
print("================================")

# 1. Load Dataset
df = pd.read_excel(
    "supermarket_sales_practice_dataset.xlsx",
    sheet_name="raw_data"
)

print("\n1. Dataset Loaded Successfully")
print("Original Shape:", df.shape)

# 2. Data Cleaning
df = df.drop(columns=["Correct_Date", "Unnamed: 18"], errors="ignore")

df["Date"] = pd.to_datetime(df["Date"])

print("\n2. Data Cleaning Completed")
print("Cleaned Shape:", df.shape)

# 3. Missing Values
print("\n3. Missing Values:")
print(df.isnull().sum())

# 4. Duplicate Records
print("\n4. Duplicate Rows:", df.duplicated().sum())

# 5. Statistical Summary
print("\n5. Statistical Summary:")
print(df.describe())

# 6. Overall Sales Analysis
total_sales = df["Total"].sum()
total_bills = df["Invoice_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_sales = df["Total"].mean()
highest_sales = df["Total"].max()
lowest_sales = df["Total"].min()

print("\n6. OVERALL SALES ANALYSIS")
print("Total Sales:", round(total_sales, 2))
print("Total Bills:", total_bills)
print("Total Quantity:", total_quantity)
print("Average Sales:", round(average_sales, 2))
print("Highest Bill:", round(highest_sales, 2))
print("Lowest Bill:", round(lowest_sales, 2))

# 7. City-wise Sales
city_sales = df.groupby("City")["Total"].sum().sort_values(ascending=False)

print("\n7. CITY-WISE SALES:")
print(city_sales)

# 8. Product-wise Sales
product_sales = df.groupby("Product_Line")["Total"].sum().sort_values(ascending=False)

print("\n8. PRODUCT-WISE SALES:")
print(product_sales)

# 9. Monthly Sales
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Total"].sum()

print("\n9. MONTHLY SALES:")
print(monthly_sales)

# 10. Payment Analysis
payment_sales = df.groupby("Payment")["Total"].sum().sort_values(ascending=False)

print("\n10. PAYMENT ANALYSIS:")
print(payment_sales)

# 11. Gender Analysis
gender_sales = df.groupby("Gender")["Total"].sum()

print("\n11. GENDER ANALYSIS:")
print(gender_sales)

# 12. Customer Rating Analysis
rating_analysis = df.groupby("Rating").size().sort_index()

print("\n12. CUSTOMER RATING ANALYSIS:")
print(rating_analysis)

# 15. Display All Charts in One Dashboard

fig, axes = plt.subplots(2, 3, figsize=(18, 10))

# Chart 1: Monthly Sales
axes[0, 0].plot(monthly_sales.index, monthly_sales.values, marker="o")
axes[0, 0].set_title("Monthly Sales")

# Chart 2: City-wise Sales
city_sales.plot(kind="bar", ax=axes[0, 1])
axes[0, 1].set_title("City-wise Sales")
axes[0, 1].tick_params(axis="x", rotation=0)

# Chart 3: Product-wise Sales
product_sales.plot(kind="bar", ax=axes[0, 2])
axes[0, 2].set_title("Product-wise Sales")
axes[0, 2].tick_params(axis="x", rotation=45)

# Chart 4: Payment Analysis
payment_sales.plot(kind="pie", autopct="%1.1f%%", ax=axes[1, 0])
axes[1, 0].set_title("Payment Analysis")
axes[1, 0].set_ylabel("")

# Chart 5: Gender Analysis
gender_sales.plot(kind="pie", autopct="%1.1f%%", ax=axes[1, 1])
axes[1, 1].set_title("Gender Analysis")
axes[1, 1].set_ylabel("")

# Chart 6: Customer Rating
rating_analysis.plot(kind="bar", ax=axes[1, 2])
axes[1, 2].set_title("Customer Rating")
axes[1, 2].tick_params(axis="x", rotation=45)

plt.suptitle("SUPERMARKET SALES ANALYSIS DASHBOARD", fontsize=18)
plt.tight_layout()
plt.savefig("charts/supermarket_dashboard.png")
plt.show()

# 14. Save Cleaned Dataset
df.to_csv("cleaned_supermarket_sales.csv", index=False)

print("\n================================")
print(" PROJECT COMPLETED SUCCESSFULLY")
print("================================")
print("6 Charts Saved in charts Folder")
print("Cleaned Dataset Saved Successfully")
