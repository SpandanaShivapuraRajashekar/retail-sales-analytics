import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_retail.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Keep customers with an available CustomerID
customer_df = df.dropna(subset=["CustomerID"]).copy()
customer_df["CustomerID"] = customer_df["CustomerID"].astype(int)

# Reference date: one day after the last transaction
reference_date = customer_df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = customer_df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
).reset_index()

# Calculate RFM scores
# Lower recency is better; higher frequency and monetary are better
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

# Combine scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Assign customer segments using RFM scores
def segment_customer(row):
    r = row["R_Score"]
    f = row["F_Score"]
    m = row["M_Score"]

    if r >= 3 and f >= 3 and m >= 3:
        return "Champions"
    elif r >= 3 and f >= 2:
        return "Loyal Customers"
    elif r >= 3 and f == 1:
        return "Recent Customers"
    elif r <= 2 and f >= 3:
        return "At Risk"
    elif r == 1 and f == 1:
        return "Lost Customers"
    else:
        return "Potential Loyalists"

rfm["Segment"] = rfm.apply(segment_customer, axis=1)

# Save customer-level results
Path("reports").mkdir(exist_ok=True)
rfm.to_csv("reports/customer_rfm_segments.csv", index=False)

# Segment summary
summary = rfm.groupby("Segment").agg(
    Customers=("CustomerID", "count"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Total_Revenue=("Monetary", "sum")
).round(2).sort_values("Customers", ascending=False)

summary.to_csv("reports/segment_summary.csv")

print("=" * 60)
print("CUSTOMER SEGMENTATION - RFM ANALYSIS")
print("=" * 60)

print("\nTotal identified customers:", len(rfm))
print("\nCUSTOMER SEGMENT SUMMARY")
print(summary.to_string())

# Create customer segment chart
plt.figure(figsize=(11, 6))
summary["Customers"].plot(kind="bar")
plt.title("Customer Distribution by RFM Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("dashboards/customer_segments.png", dpi=300)
plt.close()

print("\nFiles saved:")
print("reports/customer_rfm_segments.csv")
print("reports/segment_summary.csv")
print("dashboards/customer_segments.png")

print("\nRFM CUSTOMER SEGMENTATION COMPLETED!")
