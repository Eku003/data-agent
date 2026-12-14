
import sqlite3

conn = sqlite3.connect("air_quality.db")
cursor = conn.cursor()

queries = {
    1: "SELECT COUNT(*) FROM city_day",

    2: "SELECT COUNT(DISTINCT City) FROM city_day",

    3: "SELECT MAX(AQI) FROM city_day",

    4: "SELECT AVG(AQI) FROM city_day",

    5: """
        SELECT COUNT(*) FROM city_day
        WHERE City = 'Delhi'
    """,

    6: """
        SELECT AVG(AQI) FROM city_day
        WHERE City = 'Delhi'
    """,

    7: """
        SELECT MAX(AQI) FROM city_day
        WHERE City = 'Ahmedabad'
    """,

    8: """
        SELECT COUNT(*) FROM city_day
        WHERE AQI > 300
    """,

    9: """
        SELECT City, AVG(AQI) AS avg_aqi
        FROM city_day
        WHERE AQI IS NOT NULL
        GROUP BY City
        ORDER BY avg_aqi DESC
        LIMIT 5
    """,

    10: """
        SELECT City, AVG(AQI) AS avg_aqi
        FROM city_day
        WHERE AQI IS NOT NULL
        GROUP BY City
        ORDER BY avg_aqi ASC
        LIMIT 5
    """,

    11: """
        SELECT City, AVG("PM2.5") AS avg_pm25
        FROM city_day
        WHERE "PM2.5" IS NOT NULL
        GROUP BY City
        ORDER BY avg_pm25 DESC
        LIMIT 1
    """,

    12: """
        SELECT City, AVG(AQI)
        FROM city_day
        WHERE AQI IS NOT NULL
        GROUP BY City
        ORDER BY City
    """,

    13: """
        SELECT COUNT(*) FROM city_day
        WHERE AQI IS NULL
    """,

    14: """
        SELECT COUNT(*) FROM city_day
        WHERE "PM2.5" IS NULL
    """,

    15: """
        SELECT
            SUM(CASE WHEN City IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN Date IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN "PM2.5" IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN PM10 IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN NO IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN NO2 IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN NOx IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN NH3 IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN CO IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN SO2 IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN O3 IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN Benzene IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN Toluene IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN Xylene IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN AQI IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN AQI_Bucket IS NULL THEN 1 ELSE 0 END)
        FROM city_day
    """,

    17: """
        SELECT City, AVG(AQI)
        FROM city_day
        WHERE AQI IS NOT NULL
        GROUP BY City
        ORDER BY AVG(AQI) DESC
        LIMIT 1
    """,

    18: """
        SELECT City, AVG(AQI)
        FROM city_day
        WHERE City IN ('Delhi', 'Mumbai')
          AND AQI IS NOT NULL
        GROUP BY City
    """,

    19: """
        SELECT City, COUNT(*) AS observations
        FROM city_day
        GROUP BY City
        HAVING COUNT(*) = (
            SELECT MAX(record_count)
            FROM (
                SELECT COUNT(*) AS record_count
                FROM city_day
                GROUP BY City
            )
        )
        ORDER BY City
    """

    20: """
        SELECT AQI_Bucket, AVG(AQI)
        FROM city_day
        WHERE AQI_Bucket IS NOT NULL
          AND AQI IS NOT NULL
        GROUP BY AQI_Bucket
        ORDER BY AQI_Bucket
    """
}

for question_id, query in queries.items():

    cursor.execute(query)
    answer = cursor.fetchall()

    print(f"\nQuestion {question_id}:")
    print(answer)

# Question 16: Check whether temperature exists
cursor.execute("PRAGMA table_info(city_day)")
columns = [column[1] for column in cursor.fetchall()]

temperature_columns = [
    column for column in columns
    if "temperature" in column.lower()
    or column.lower() in ("temp", "temperature")
]

print("\nQuestion 16:")
print(
    "Temperature data available"
    if temperature_columns
    else "Temperature data is not available"
)

conn.close()
