import pandas as pd

file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

print("=" * 60)
print("RETAIL DATA QUALITY ANALYSIS")
print("=" * 60)

print("\n1. DATASET INFORMATION")
print("Rows and columns:", df.shape)
print("\nData types:")
print(df.dtypes)

print("\n2. MISSING VALUES")
missing = df.isnull().sum()
print(missing)
print("\nMissing value percentage:")
print((missing / len(df) * 100).round(2))

print("\n3. DUPLICATE RECORDS")
print("Duplicate rows:", df.duplicated().sum())

print("\n4. CANCELLED ORDERS")
cancelled = df["InvoiceNo"].astype(str).str.startswith("C")
print("Cancelled order rows:", cancelled.sum())

print("\n5. QUANTITY AND PRICE CHECKS")
print("Zero or negative quantities:", (df["Quantity"] <= 0).sum())
print("Zero or negative prices:", (df["UnitPrice"] <= 0).sum())

print("\n6. TRANSACTION DATE RANGE")
print("First transaction:", df["InvoiceDate"].min())
print("Last transaction:", df["InvoiceDate"].max())

print("\n7. COUNTRY ANALYSIS")
print("Number of countries:", df["Country"].nunique())
print("\nTop 10 countries by transaction rows:")
print(df["Country"].value_counts().head(10))

print("\n" + "=" * 60)
print("DATA QUALITY ANALYSIS COMPLETED")
print("=" * 60)
