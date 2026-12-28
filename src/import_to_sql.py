import sqlite3
import pandas as pd

# Load cleaned retail dataset
df = pd.read_csv(
    "data/processed/cleaned_retail.csv",
    low_memory=False
)

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Connect to SQLite database
connection = sqlite3.connect("sql/retail_analytics.db")

# Import data into SQL table
df.to_sql(
    "retail_sales",
    connection,
    if_exists="replace",
    index=False
)

# Verify imported records
count = pd.read_sql_query(
    "SELECT COUNT(*) AS total_rows FROM retail_sales",
    connection
)

print("Data imported successfully!")
print("Rows imported:", count.iloc[0, 0])
print("Columns:", df.columns.tolist())

connection.close()
