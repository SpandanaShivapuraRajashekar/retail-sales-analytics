import sqlite3
from pathlib import Path
import pandas as pd

connection = sqlite3.connect("sql/retail_analytics.db")

queries = {
    "total_revenue": """
        SELECT ROUND(SUM(Revenue), 2) AS total_revenue
        FROM retail_sales
    """,

    "monthly_revenue_sql": """
        SELECT strftime('%Y-%m', InvoiceDate) AS month,
               ROUND(SUM(Revenue), 2) AS monthly_revenue
        FROM retail_sales
        GROUP BY month
        ORDER BY month
    """,

    "top_products_sql": """
        SELECT Description,
               ROUND(SUM(Revenue), 2) AS total_revenue,
               SUM(Quantity) AS quantity_sold
        FROM retail_sales
        WHERE Description NOT IN
              ('DOTCOM POSTAGE', 'POSTAGE', 'Manual')
        GROUP BY Description
        ORDER BY total_revenue DESC
        LIMIT 10
    """,

    "top_countries_sql": """
        SELECT Country,
               ROUND(SUM(Revenue), 2) AS total_revenue,
               COUNT(DISTINCT InvoiceNo) AS total_orders
        FROM retail_sales
        GROUP BY Country
        ORDER BY total_revenue DESC
        LIMIT 10
    """,

    "top_customers_sql": """
        SELECT CustomerID,
               ROUND(SUM(Revenue), 2) AS total_revenue,
               COUNT(DISTINCT InvoiceNo) AS total_orders
        FROM retail_sales
        WHERE CustomerID IS NOT NULL
        GROUP BY CustomerID
        ORDER BY total_revenue DESC
        LIMIT 10
    """
}

Path("reports").mkdir(exist_ok=True)

for name, query in queries.items():
    result = pd.read_sql_query(query, connection)
    result.to_csv(f"reports/{name}.csv", index=False)

    print("\n" + "=" * 50)
    print(name.upper())
    print("=" * 50)
    print(result.to_string(index=False))

connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
