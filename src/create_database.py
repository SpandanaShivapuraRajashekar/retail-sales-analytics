import sqlite3
from pathlib import Path

Path("sql").mkdir(exist_ok=True)

connection = sqlite3.connect("sql/retail_analytics.db")

print("Database created successfully!")
print("Location: sql/retail_analytics.db")

connection.close()
