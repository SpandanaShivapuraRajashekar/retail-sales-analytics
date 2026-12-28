import pandas as pd
from pathlib import Path

# Load original dataset
file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

print("STARTING DATA CLEANING")
print("=" * 50)

original_rows = len(df)
print("Original rows:", original_rows)

# 1. Remove exact duplicates
df = df.drop_duplicates().copy()
print("After removing duplicates:", len(df))

# 2. Identify cancelled invoices
cancelled = df["InvoiceNo"].astype(str).str.startswith("C")
print("Cancelled invoice rows:", cancelled.sum())

# 3. Identify invalid quantities
invalid_quantity = df["Quantity"] <= 0
print("Zero/negative quantity rows:", invalid_quantity.sum())

# 4. Identify invalid prices
invalid_price = df["UnitPrice"] <= 0
print("Zero/negative price rows:", invalid_price.sum())

# 5. Keep completed positive sales
clean_df = df[
    (~cancelled) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# 6. Calculate revenue
clean_df["Revenue"] = clean_df["Quantity"] * clean_df["UnitPrice"]

# 7. Save cleaned dataset
output_path = Path("data/processed/cleaned_retail.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
clean_df.to_csv(output_path, index=False)

# 8. Cleaning summary
print("\nCLEANING SUMMARY")
print("=" * 50)
print("Original rows:", original_rows)
print("Cleaned rows:", len(clean_df))
print("Rows removed:", original_rows - len(clean_df))
print("Rows retained:", round(len(clean_df) / original_rows * 100, 2), "%")
print("Missing CustomerID retained:", clean_df["CustomerID"].isna().sum())
print("Missing Description retained:", clean_df["Description"].isna().sum())
print("Total revenue:", round(clean_df["Revenue"].sum(), 2))

print("\nCleaned dataset shape:", clean_df.shape)
print("Saved to:", output_path)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
