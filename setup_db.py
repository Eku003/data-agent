
import sqlite3
import pandas as pd

# Step 1: Read the CSV file
df = pd.read_csv("city_day.csv")

# Step 2: Create a SQLite database
conn = sqlite3.connect("air_quality.db")

# Step 3: Transfer DataFrame into SQLite
df.to_sql(
    "city_day",
    conn,
    if_exists="replace",
    index=False
)

# Step 4: Close connection
conn.close()

print("Database created successfully!")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
