import sqlite3

connection = sqlite3.connect("sql/retail_analytics.db")

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM retail_sales")
print("Total records:", cursor.fetchone()[0])

cursor.execute("PRAGMA table_info(retail_sales)")
print("\nSQL table columns:")
for column in cursor.fetchall():
    print(column[1], "-", column[2])

connection.close()
