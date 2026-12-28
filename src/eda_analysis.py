import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_retail.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create output folders
Path("reports").mkdir(exist_ok=True)
Path("dashboards").mkdir(exist_ok=True)

print("=" * 60)
print("RETAIL SALES EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 1. Overall business metrics
total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
average_order_value = total_revenue / total_orders

print("\n1. OVERALL BUSINESS METRICS")
print("Total revenue:", round(total_revenue, 2))
print("Unique invoices:", total_orders)
print("Unique identified customers:", total_customers)
print("Average order value:", round(average_order_value, 2))

# 2. Monthly revenue
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("YearMonth")
    .agg(
        Revenue=("Revenue", "sum"),
        Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
)

monthly_sales.to_csv("reports/monthly_sales.csv", index=False)

print("\n2. MONTHLY REVENUE")
print(monthly_sales.to_string(index=False))

# 3. Top 10 products by revenue
top_products = (
    df.groupby("Description")
    .agg(
        Revenue=("Revenue", "sum"),
        Quantity_Sold=("Quantity", "sum")
    )
    .sort_values("Revenue", ascending=False)
    .head(10)
    .reset_index()
)

top_products.to_csv("reports/top_products.csv", index=False)

print("\n3. TOP 10 PRODUCTS BY REVENUE")
print(top_products.to_string(index=False))

# 4. Top 10 countries by revenue
top_countries = (
    df.groupby("Country")
    .agg(
        Revenue=("Revenue", "sum"),
        Orders=("InvoiceNo", "nunique")
    )
    .sort_values("Revenue", ascending=False)
    .head(10)
    .reset_index()
)

top_countries.to_csv("reports/top_countries.csv", index=False)

print("\n4. TOP 10 COUNTRIES BY REVENUE")
print(top_countries.to_string(index=False))

# 5. Monthly revenue chart
plt.figure(figsize=(12, 6))
plt.plot(
    monthly_sales["YearMonth"],
    monthly_sales["Revenue"],
    marker="o"
)
plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("dashboards/monthly_revenue.png", dpi=300)
plt.close()

# 6. Top products chart
plt.figure(figsize=(12, 7))
plt.barh(
    top_products["Description"].iloc[::-1],
    top_products["Revenue"].iloc[::-1]
)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("dashboards/top_products.png", dpi=300)
plt.close()

# 7. Country revenue chart
plt.figure(figsize=(12, 7))
plt.barh(
    top_countries["Country"].iloc[::-1],
    top_countries["Revenue"].iloc[::-1]
)
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("dashboards/top_countries.png", dpi=300)
plt.close()

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY!")
print("Reports saved in: reports/")
print("Charts saved in: dashboards/")
print("=" * 60)
